"""Disposable fresh CLI/Architect session connected to an existing worker over a pipe."""
from contextlib import redirect_stdout
from io import StringIO
import json
from multiprocessing import get_context
from types import SimpleNamespace


def cli(root, change, action, fields):
    from unity_coder.cli import main
    args = ["control", action, "--root", str(root), "--change", change]
    for key, value in fields.items():
        args += ["--" + key.replace("_", "-"), value]
    output = StringIO()
    with redirect_stdout(output):
        code = main(args)
    assert code in (0, 2)
    return json.loads(output.getvalue())


def child(pipe, root, change, action, fields, surface):
    from unity_coder import delegated_apply as api
    from unity_coder.production_controls import architect

    def bind(selected, name):
        assert selected.resolve() == root.resolve() and name == change

        def send(command):
            pipe.send(command)
            return pipe.recv()
        return send

    api.installed_host = lambda: SimpleNamespace(controls=bind)
    result = (cli(root, change, action, fields) if surface == "cli"
              else architect(root, change, action, **fields))
    pipe.send(result)


def reconnect(rig, surface, action, **kwargs):
    from control_fixture import CHANGE
    ctx = get_context("spawn")
    parent, peer = ctx.Pipe()
    proc = ctx.Process(target=child, args=(peer, rig.root, CHANGE, action, rig.ids | kwargs, surface))
    proc.start()
    peer.close()
    try:
        assert parent.poll(30)
        command = parent.recv()
        parent.send(rig.provider.controls(rig.root, CHANGE)(command))
        assert parent.poll(30)
        result = parent.recv()
        proc.join(30)
        assert proc.exitcode == 0
        return result
    finally:
        parent.close()
        if proc.is_alive():
            proc.terminate()
            proc.join()
