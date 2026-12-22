import json
import pytest
from test_contracts import bundle, load
from test_antigravity import backend, events, send
from worker_context_probe import F, RAW, EXPECTED, PATH, UnityAdapter, digest, edit, response, repair, workers


def apply(text, data=RAW, stage="green", frozen=(), owned=(PATH,)):
    from unity_coder.core.compact_edits import reconstruct
    return reconstruct(text, {PATH:data}, owned, stage, frozen, UnityAdapter(), {PATH:(0,len(data))})[0]


def encode(*edits):
    return json.dumps(dict(format="compact-v1", edits=edits, reason="fix"))


def test_reconstruction_exact():
    assert apply(response(True)) == {PATH:EXPECTED}
    data = b"\xef\xbb\xbf" + "吃".encode() + b"abc\r\n"
    a = dict(edit(), source=digest(data), start=6, end=7, expected=digest(b"a"), replacement="hello")
    b = dict(a, start=8, end=9, expected=digest(b"c"), replacement="!")
    assert apply(encode(a,b),data)[PATH] == data[:6] + b"hellob!\r\n"
    with pytest.raises(ValueError):
        apply(encode(dict(a, start=5, expected=digest(data[5:7]))),data)


def test_reconstruction_refuses_bad_batch():
    a = edit()
    alias = PATH.swapcase()
    for bad in [dict(a, path=alias), dict(a, path="../bad"), a, dict(a, start=True),
                dict(a, end=99999), dict(a, source="0"*64), dict(a, expected="a"*64),
                dict(a, start=a["start"]+1, expected=digest(b"issing")), dict(a, extra="bad")]:
        with pytest.raises(ValueError):
            apply(encode(a,bad))
    insertion = dict(a, end=a["start"], expected=digest(b""))
    for text in [encode(insertion,insertion), encode(a).replace('"start":', '"start":1,"start":'),
                 response(False), encode(dict(a, path=alias)), encode(dict(a, source="0"*64))]:
        with pytest.raises(ValueError):
            apply(text)
    for options in [dict(stage="test_authoring"),dict(frozen=(alias,)),dict(owned=()),dict(data=RAW+b"x")]:
        with pytest.raises(ValueError):
            apply(encode(a),**options)


def test_provider_schema_and_replay(tmp_path, monkeypatch):
    from unity_coder.core.antigravity import AntigravityCoder
    from unity_coder.core.model_calls import ModelCalls
    stream = events()
    stream[-1]["result"]["structured_output"] = json.loads(response(True))
    legacy, old, ledger, seen = backend(tmp_path, monkeypatch, stream=stream)
    client = AntigravityCoder(tmp_path/"state", "run", executable="agy", max_calls=2,
                              authorize=lambda _: True, compact=True)
    assert legacy.request_identity() != client.request_identity()
    calls = ModelCalls(client, ledger, "run")
    assert json.loads(send(calls).text) == json.loads(response(True))
    assert send(calls) == send(calls)
    assert len(seen) == 3 and "edits" in str(seen[1][0])
    with pytest.raises(ValueError):
        send(old)
    assert len(seen) == 3 and ledger.totals() == (11000,90)


def test_no_fallback_or_out_of_span(bundle):
    a = dict(edit(), start=0, end=6, expected=digest(b"public"))
    for reply in [response(False), encode(a), encode(dict(edit(), replacement=")"))]:
        w,u,c = workers(bundle,True,reply)
        with pytest.raises(ValueError):
            repair(w,u)
        assert len(c.prompts) == 1


def test_batch_preflight_and_interrupted_capture(bundle, tmp_path, monkeypatch):
    from unity_coder.core import execution_host as eh
    from unity_coder.core.workspaces import Workspace
    other = PATH.replace("DinerState","Other")
    bundle[0]["units"][1]["owns"].append(other)
    contract = load(bundle)
    root = tmp_path / "unit"
    host = eh.ExecutionHost(Workspace(root,"unit","unit","base",contract.units[1].id,{}),
                            contract, UnityAdapter())
    (root / PATH).parent.mkdir(parents=True, exist_ok=True)
    originals = {PATH:RAW, other:b"original"}
    for p,data in originals.items():
        (root / p).write_bytes(data)
    writes = {PATH:EXPECTED, other:b"changed"}
    with pytest.raises(ValueError):
        host.write_batch(writes, originals | {other:b"wrong"})
    assert (root/PATH).read_bytes() == RAW
    real = eh.atomic_write
    def interrupt(root, path, data):
        if path == other:
            raise OSError("interrupt")
        real(root,path,data)
    monkeypatch.setattr(eh,"atomic_write",interrupt)
    with pytest.raises(OSError):
        host.write_batch(writes, originals)
    assert (root/other).read_bytes() == originals[other]
    monkeypatch.setattr(eh,"atomic_write",real)
    host.write_batch(writes, originals)
    assert all((root/p).read_bytes()==v for p,v in writes.items())
