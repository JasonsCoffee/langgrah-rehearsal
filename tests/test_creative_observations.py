"""Independent pre-issuance and reuse controls. No engine or provider."""
from dataclasses import replace
from hashlib import sha256
from inspect import signature

import pytest

from unity_coder.adapters.unity.creative_tools import observe
from unity_coder.core import creative_tools as core
from unity_coder.core.tool_sessions import Session

FRAME = b"player-output"
SESSION = Session("framework", "project", "launch-1", "pid-1", "candidate")


def operation(mode="player"):
    return core.Operation("sample", mode, "project", "candidate", "launch-1",
                          "pinned-profile", "inputs", "frame", "direction", "tool", "local", 1)


def record(mode="player"):
    return core.Execution(operation(mode), SESSION.process, "v1", sha256(FRAME).hexdigest(), "ok")


def issue(mode="player", data=FRAME, version="v1", session=SESSION, expected=None):
    # Exercise the original API on the pre-fix tree with the same inputs.
    kwargs = {}
    if "records" in signature(observe).parameters:
        kwargs["records"] = (record(expected or mode),)
    return observe(operation(mode), SESSION, session, data, version, "frame", **kwargs)


@pytest.mark.parametrize("mode", ["offline", "batch", "live", "player"])
def test_matching(mode):
    assert core.verify(operation(mode), issue(mode), FRAME)


@pytest.mark.parametrize("changes", [
    {"mode": "live", "expected": "player"},
    {"data": b"batch report"},
    {"version": "other"},
], ids=["mode", "bytes", "version"])
def test_w1_before_issue(changes):
    with pytest.raises(ValueError):
        issue(**changes)


def test_foreign():
    with pytest.raises(ValueError):
        issue(session=replace(SESSION, identity="other"))


def test_legacy_issue_refused():
    with pytest.raises(ValueError):
        observe(operation(), SESSION, SESSION, FRAME, "v1", "frame")


def test_core_recheck_and_history():
    op = operation()
    receipt = core.Receipt(op, "v1", sha256(FRAME).hexdigest(), "ok", "frame", 1)
    assert core.verify(op, receipt, FRAME)
    assert not core.bound(op, receipt, FRAME, ())
    trusted = record()
    assert not core.bound(op, receipt, FRAME, (trusted,))
    receipt = replace(receipt, process=SESSION.process)
    assert not core.bound(op, receipt, FRAME, (replace(trusted, process="pid-2"),))
    assert core.bound(op, receipt, FRAME, (trusted,))
    assert not core.bound(op, receipt, FRAME, (trusted, trusted))
    for bad in (replace(trusted, diagnostics="failed"), replace(trusted, version="v2"),
                replace(trusted, process=""), replace(trusted, digest="changed")):
        assert not core.bound(op, receipt, FRAME, (bad,))
    for key in ("mode", "session", "project", "candidate", "environment", "inputs", "outputs"):
        other = replace(op, **{key: "other"})
        assert not core.bound(op, receipt, FRAME, (replace(trusted, actual=other),))
    assert not core.bound(op, replace(receipt, evidence="alternate"), FRAME, (trusted,))
    altered = b"changed"
    forged = replace(receipt, digest=sha256(altered).hexdigest())
    assert core.verify(op, forged, altered)
    assert not core.bound(op, forged, altered, (trusted,))
    assert receipt.actual == op and receipt.digest == sha256(FRAME).hexdigest()


def test_process_and_alternate_output():
    for changed in (replace(record(), process="pid-2"),
                    replace(record(), actual=replace(operation(), outputs="prior"))):
        with pytest.raises(ValueError):
            observe(operation(), SESSION, SESSION, FRAME, "v1", "frame", records=(changed,))


def test_consumer_rejects_rewritten_pair(tmp_path):
    import runpy
    from pathlib import Path
    import json
    from dataclasses import asdict
    script = Path(__file__).resolve().parents[1] / "scripts/verify_creative_tools.py"
    consume = runpy.run_path(str(script))["consume"]
    op = operation()
    path = tmp_path / "frame"
    path.write_bytes(FRAME)
    receipt = tmp_path / "frame.receipt"
    receipt.write_text(json.dumps(asdict(issue())))
    assert consume(tmp_path, op, (record(),)) == FRAME
    path.write_bytes(b"batch")
    receipt.write_text(json.dumps(asdict(replace(issue(), digest=sha256(b"batch").hexdigest()))))
    with pytest.raises(ValueError):
        consume(tmp_path, op, (record(),))
