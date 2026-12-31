"""Attribution must be specific without publishing untrusted Git or custody data."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

import pytest

from test_release_baseline import HANDOFF, M10, TOOL, Study, digest, git, state, write


@pytest.fixture
def tool():
    spec = importlib.util.spec_from_file_location("diagnostics", TOOL)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def args(s, pin=None):
    cmd = ["capture" if pin is None else "check", "--repo", str(s.repo),
           "--policy", str(s.policy), "--out", str(s.out)]
    return cmd if pin is None else cmd + ["--pin", pin]


def denied(tool, s, capsys):
    assert tool.main(args(s)) == 2
    out, err = capsys.readouterr()
    assert not err and not s.out.exists()
    result = json.loads(out)
    assert result == {"state": "blocked", "reason": result["reason"]}
    return result["reason"]


def ident(path):
    return digest(path.resolve().as_posix().encode())[:16]


@pytest.fixture(scope="module")
def sample(tmp_path_factory):
    return Study(tmp_path_factory.mktemp("observations"))


@pytest.mark.parametrize("role,key", [("main", "main"), ("default", "stable"),
                                      ("m10", M10), ("audit", HANDOFF)])
def test_ref_individual(tool, sample, capsys, monkeypatch, role, key):
    s = sample
    pins = dict(s.config, tips={**s.config["tips"], key: "1"*40})
    monkeypatch.setattr(tool, "parse", lambda raw: pins)
    assert denied(tool, s, capsys) == "remote-ref-drift-"+role


def test_ref_observation_order_and_privacy(tool, sample, capsys, monkeypatch):
    s = sample
    rows = git(s.repo, "ls-remote", "--symref", "origin", "HEAD", "refs/heads/*").splitlines()
    main = next(r for r in rows if r.endswith(b"/main"))
    default = next(r for r in rows if r.endswith(b"/stable"))
    reply = []
    original = tool.git

    def query(root, *cmd, **kw):
        if cmd[0] == "ls-remote":
            return b"\n".join(reply)+b"\n"
        return original(root, *cmd, **kw)

    monkeypatch.setattr(tool, "git", query)
    for reply, suffix in [
        ([r for r in rows if r != main], "-main"),
        (rows+[main], "-main"),
        (rows+[main, default], "-main"),
        (list(reversed(rows+[default, main])), "-main"),
        ([r.replace(b"ref: refs/heads/stable", b"ref: refs/heads/PRIVATE_SENTINEL")
          for r in rows], "-head"),
        ([r for r in rows if not r.endswith(b"\tHEAD")], "-head"),
        ([b"https://secret:token@PRIVATE_SENTINEL"], ""),
        (rows+[b"secret\trefs/heads/PRIVATE_SENTINEL"], ""),
    ]:
        assert denied(tool, s, capsys) == "remote-ref-drift"+suffix


def test_ref_shared_default_and_disconnected_history(tool, tmp_path, capsys):
    s = Study(tmp_path)
    remote = Path(s.config["origin"])
    git(remote, "symbolic-ref", "HEAD", "refs/heads/main")
    s.config["default"] = "main"
    del s.config["tips"]["stable"]
    s.config["tips"]["main"] = "1"*40
    s.save()
    assert denied(tool, s, capsys) == "remote-ref-drift-main"
    tree = git(s.repo, "rev-parse", "HEAD^{tree}").decode().strip()
    other = git(s.repo, "commit-tree", tree, "-m", "separate").decode().strip()
    git(s.repo, "push", "--force", "origin", other+":refs/heads/main")
    s.config["tips"]["main"] = other
    s.save()
    assert denied(tool, s, capsys) == "divergent-ref-main"


def test_ref_second_pass(tool, sample, capsys, monkeypatch):
    s = sample
    original = tool.git
    seen = []

    def query(root, *cmd, **kw):
        raw = original(root, *cmd, **kw)
        if cmd[0] == "ls-remote":
            seen.append(True)
            if len(seen) == 2:
                return b"\n".join(r for r in raw.splitlines() if not r.endswith(b"/main"))
        return raw

    monkeypatch.setattr(tool, "git", query)
    assert denied(tool, s, capsys) == "remote-ref-drift-main"
    assert len(seen) == 2


def test_checkout_unavailable(tool, sample, capsys, monkeypatch):
    s = sample
    raw = git(s.repo, "worktree", "list", "--porcelain", "-z")
    for name in ("absent-one", "absent-two"):
        absent = s.repo.parent/name
        missing = raw.replace(s.peer.as_posix().encode(), absent.as_posix().encode())
        assert missing != raw
        monkeypatch.setattr(tool, "git", lambda *a, **kw: missing)
        assert denied(tool, s, capsys) == "unavailable-checkout-"+ident(absent)


def test_checkout_owner_and_inspection(tool, sample, capsys, monkeypatch):
    s = sample
    original = tool.layer
    for target in (s.repo, s.peer):
        key = target.resolve().as_posix()
        with monkeypatch.context() as mp:
            pins = dict(s.config, owners={**s.config["owners"], key: ["PRIVATE_OWNER", ""]})
            mp.setattr(tool, "parse", lambda raw: pins)
            assert denied(tool, s, capsys) == "resolve-owner-"+ident(target)

        def fail(path):
            if path == target:
                raise OSError("PRIVATE_SENTINEL")
            return original(path)

        monkeypatch.setattr(tool, "layer", fail)
        assert denied(tool, s, capsys) == "inspect-checkout-"+ident(target)
        monkeypatch.setattr(tool, "layer", original)


def test_checkout_deterministic_drift(tool, sample, capsys, monkeypatch):
    s = sample
    original = tool.custody
    for targets in ([s.repo], [s.peer], [s.repo, s.peer], [s.peer, s.repo]):
        calls = []

        def observe(*a, **kw):
            rows = original(*a, **kw)
            calls.append(True)
            if len(calls) == 2:
                for row in rows:
                    if Path(row["path"]) in targets:
                        row["index"] = "PRIVATE_SENTINEL"
            return rows

        monkeypatch.setattr(tool, "custody", observe)
        assert denied(tool, s, capsys) == "checkout-drift-"+min(map(ident, targets))


def test_checkout_independent_readback(tmp_path):
    s = Study(tmp_path)
    pin = s.run()
    raw = s.out.read_bytes()
    write(s.peer/"mine", "PRIVATE_SENTINEL_changed")
    before = [state(p) for p in (s.repo, s.peer)]
    for supplied, reason in [("0"*64, "manifest-pin"), (pin, "manifest-drift-"+ident(s.peer))]:
        result = subprocess.run([sys.executable, "-B", str(TOOL), *args(s, supplied)],
                                capture_output=True, timeout=120)
        assert result.returncode == 2 and not result.stderr
        assert json.loads(result.stdout) == dict(state="blocked", reason=reason)
        assert raw == s.out.read_bytes()
    assert before == [state(p) for p in (s.repo, s.peer)]
    assert (s.peer/"mine").read_bytes() == b"PRIVATE_SENTINEL_changed"
