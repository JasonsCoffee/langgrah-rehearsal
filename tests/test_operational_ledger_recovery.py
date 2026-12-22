"""W2. Operational permission precedes any shared ledger recovery."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import pytest

from test_contracts import bundle
from test_executor_graph import executor
from test_resume_transitions import stopped, snapshot
from test_resume_transition_recovery import launch
from unity_coder.core import execution_ledger as ledger
from unity_coder.core.resume import Recovery, run_worker


def setup_stop(w, b):
    stopped(w)
    path = ["provider/sub", "project/demo", "milestone/m", "feature/f", "contract/c"]
    scopes = path + ["request"] + ["unit/" + u.id for u in w.contract.units]
    b.enroll(path, {k: dict(input=1000, output=500, calls=10) for k in scopes})
    (w.root / "proof").write_bytes(b"verified")
    return Recovery("owner", "baseline", "v1-step1-prepare",
                    {"proof": sha256(b"verified").hexdigest()}, lambda _: True)


def reserve(b):
    b.reserve("inflight", "U1-state", 20, 5, role="coder")


def changes(before, w):
    after = snapshot(w)
    return {p for p in before.keys() | after.keys() if before.get(p) != after.get(p)}


@pytest.mark.parametrize("mode,reason", [
    ("absent", "operational"), ("changed", "proof"),
    ("revoked", "authority"), ("eligible", "held")])
def test_order(executor, mode, reason):
    w, services, b = executor
    events = []
    proof = replace(setup_stop(w, b), authorize=lambda _: events.append("owner") is None)
    reserve(b)
    if mode == "changed":
        (w.root / "proof").write_bytes(b"changed")
    recover = b.recover

    def observe(lease):
        events.append("account")
        recover(lease)

    def allowed(stage):
        events.append(stage)
        return mode != "revoked" or stage != "prepare"

    b.recover = observe
    before = snapshot(w)
    report = run_worker(w, authorize=allowed, recovery=None if mode == "absent" else proof)
    assert report["state"] == "waiting" and report["actor"] == "owner"
    assert not services.calls and b.totals() == (20, 5)
    if mode == "eligible":
        assert events.count("account") == events.count("owner") == 1
        assert events.index("prepare") < events.index("owner") < events.index("account")
        assert changes(before, w) == {Path(b.path), Path(ledger.PATH)}
        assert b._read()["calls"]["inflight"]["unknown"]
    else:
        assert "account" not in events and "owner" not in events
        assert snapshot(w) == before
        assert not b._read()["calls"]["inflight"].get("unknown")
    assert reason in report["reason"].lower()


@pytest.mark.parametrize("mode", ["actor", "candidate", "operation", "denied", "conflict",
                                  "proof", "permission", "cancel", "missing"])
def test_refused_before_accounting(executor, mode):
    w, services, b = executor
    proof = setup_stop(w, b)
    reserve(b)
    if mode in ("actor", "candidate", "operation"):
        proof = replace(proof, **{mode: " " if mode == "actor" else "other"})
    if mode == "conflict":
        target = w.root / w.prefix / "reconciled" / (ledger.digest([w.contract.sha256, proof.operation]) + ".json")
        target.parent.mkdir(exist_ok=True)
        target.write_text("{}")
    if mode == "missing":
        (w.root / "proof").unlink()
    allowed = True
    before = snapshot(w)

    def consent(grant):
        nonlocal before, allowed
        if mode == "proof":
            (w.root / "proof").write_bytes(b"changed")
        if mode == "cancel":
            (w.root / w.prefix / "cancel.json").write_text("{}")
        if mode == "permission":
            allowed = False
        before = snapshot(w)
        return mode != "denied"

    b.recover = lambda _: pytest.fail("entered ledger recovery")
    report = run_worker(w, authorize=lambda stage: allowed, recovery=replace(proof, authorize=consent))
    assert report["state"] == "waiting" and report["reason"]
    assert snapshot(w) == before and not services.calls


@pytest.mark.parametrize("mode", ["proof", "permission", "cancel", "eligible"])
def test_receipt_boundary(executor, mode):
    w, services, b = executor
    proof = setup_stop(w, b)
    identity = {"operation": "inflight"}
    b.reserve("inflight", "U1-state", 20, 5, role="coder", binding=ledger.digest(identity))
    b.dispatch("inflight")
    folder = w.root / w.prefix / "model-calls"
    folder.mkdir(exist_ok=True)
    (folder / (sha256(b"inflight").hexdigest() + ".json")).write_text(json.dumps(
        dict(identity=identity, reply=dict(input_tokens=5, output_tokens=1))))
    recover = b.recover
    allowed = True
    after = None
    queries = []

    def consent(grant):
        queries.append(grant["operation"])
        grant["evidence"].clear()
        return True

    def account(lease):
        nonlocal allowed, after
        recover(lease)
        if mode == "proof":
            (w.root / "proof").write_bytes(b"changed")
        if mode == "permission":
            allowed = False
        if mode == "cancel":
            (w.root / w.prefix / "cancel.json").write_text("{}")
        after = snapshot(w)

    b.recover = account
    report = run_worker(w, authorize=lambda _: allowed, recovery=replace(proof, authorize=consent), limit=1)
    assert b.totals() == (5, 1) and queries == [proof.operation]
    if mode == "eligible":
        assert report["stage"] == "red" and len(services.calls) == 1
    else:
        assert report["state"] == "waiting" and not services.calls
        assert snapshot(w) == after and w.stage() == "ended"


def test_pending_publication(executor, monkeypatch):
    w, services, b = executor
    proof = setup_stop(w, b)
    write = ledger.atomic_write

    def cut(root, path, data):
        if path == b.path:
            raise RuntimeError("interrupted")
        write(root, path, data)

    with monkeypatch.context() as patch:
        patch.setattr(ledger, "atomic_write", cut)
        with pytest.raises(RuntimeError, match="interrupted"):
            reserve(b)
    before = snapshot(w)
    assert run_worker(w, authorize=lambda s: s != "prepare", recovery=proof)["state"] == "waiting"
    assert snapshot(w) == before
    assert run_worker(w, authorize=lambda _: True, recovery=proof)["state"] == "waiting"
    assert b.totals() == (20, 5) and b._read()["calls"]["inflight"]["unknown"]
    assert not services.calls and not (w.root / w.prefix / "reconciled").exists()


@pytest.mark.parametrize("reconnects", [0, 2])
def test_fresh_reconnects(executor, bundle, reconnects):
    w, _, b = executor
    proof = setup_stop(w, b)
    reserve(b)
    data, folder = bundle
    (folder / "input.json").write_text(json.dumps(data))
    w.lease.release()

    def reconnect(mode):
        child = Path(__file__).with_name("operational_ledger_worker.py")
        result = subprocess.run([sys.executable, str(child), str(folder), mode],
                                capture_output=True, text=True, timeout=60, check=True)
        report, totals, queries = json.loads(result.stdout.splitlines()[-1])
        assert report["state"] == "waiting" and totals == [20, 5]
        assert queries == [proof.operation]

    active = snapshot(w)
    for _ in range(reconnects):
        reconnect("deny")
        assert snapshot(w) == active
    reconnect("eligible")
    assert b._read()["calls"]["inflight"]["unknown"]
    assert changes(active, w) == {Path(b.path), Path(ledger.PATH)}
    held = snapshot(w)
    for _ in range(reconnects):
        reconnect("eligible")
        assert snapshot(w) == held
    for _ in range(2):
        b.settle("inflight", binding=b.request_binding("inflight"), proof="receipt",
                 actor="owner", outcome="accepted", input_tokens=5, output_tokens=1,
                 authorize=lambda g: g["actor"] == "owner")
    assert b.totals() == (5, 1)
    result, totals = launch(folder)
    assert result["outcome"] == "cancelled" and totals == [5, 1]
    assert (w.root / "permission").read_text() == proof.operation
    assert (w.root / "effect").read_text() == "v1-step2-prepare"
    final = snapshot(w)
    for _ in range(reconnects):
        assert launch(folder) == [result, totals]
        assert snapshot(w) == final
