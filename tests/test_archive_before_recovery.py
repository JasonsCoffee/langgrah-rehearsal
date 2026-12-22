"""W3. A stopped result can already have an archive before a decision."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from test_contracts import bundle
from test_executor_graph import executor
from test_operational_ledger_recovery import changes, reserve, setup_stop
from test_resume_transition_recovery import launch
from test_resume_transitions import decision, snapshot, stopped
from unity_coder.cli import resume_local
from unity_coder.core import execution_ledger as ledger
from unity_coder.core.resume import inspect_checkpoint, run_worker


def archive(w, **fields):
    state = json.loads((w.root / w.path).read_bytes())
    path = w.root / w.prefix / "resumed-results" / f"step{len(state['steps'])}.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(dict(state["steps"][-1]["result"], **fields), indent=2))
    return path


def boundary(w):
    return SimpleNamespace(run_id=w.run_id, state_root=w.root, contract=w.contract,
                           observe=lambda: {"next_action": "repair"})


@pytest.mark.parametrize("active", [True, False])
@pytest.mark.parametrize("match", [False, True])
def test_prior_archive(executor, match, active):
    w, services, b = executor
    consent = []
    proof = replace(setup_stop(w, b), authorize=lambda g: consent.append(g["operation"]) is None)
    if active:
        reserve(b)
    path = archive(w, candidate_revision="baseline" if match else "other")
    before = snapshot(w)
    report = run_worker(w, authorize=lambda _: True, recovery=proof, limit=1)
    assert path.read_bytes() == before[path.relative_to(w.root)]
    assert b.totals() == ((20, 5) if active else (0, 0))
    if not match:
        assert not changes(before, w)
        assert report["state"] == "waiting" and "archive" in report["reason"].lower()
        assert not consent and not services.calls
    elif active:
        assert changes(before, w) == {Path(b.path), Path(ledger.PATH)}
        assert b._read()["calls"]["inflight"]["unknown"] and not services.calls
        assert report["state"] == "waiting"
    else:
        assert report["stage"] == "red" and consent == [proof.operation]
        assert services.calls == [("prepare", "v1-step2-prepare")]


@pytest.mark.parametrize("fault", ["reason", "type", "malformed", "unreadable", "version"])
def test_bad_archive(executor, fault):
    w, services, b = executor
    proof = setup_stop(w, b)
    fields = {"reason": dict(reason="other"), "type": dict(contract_version=True),
              "version": dict(contract_version=2)}
    path = archive(w, **fields.get(fault, {}))
    if fault == "malformed":
        path.write_text("{")
    if fault == "unreadable":
        path.unlink()
        path.mkdir()
    before = snapshot(w)
    observed = inspect_checkpoint(w.root / w.path, w.run_id, w.contract)
    assert "archive" in observed.lower()
    report = run_worker(w, authorize=lambda _: True, recovery=proof, limit=1)
    assert report["state"] == "waiting" and "archive" in report["reason"].lower()
    assert snapshot(w) == before and not services.calls


def test_versioned_lookup(executor):
    w, _, _ = executor
    state = stopped(w)
    archive(w, reason="previous cycle")
    state["contract_version"] = 2
    step = state["steps"][0]
    step["result"]["contract_version"] = 2
    step["operation_id"] = "v2-step1-prepare"
    path = w.root / w.prefix / "executor-v2.json"
    path.write_text(json.dumps(state))
    contract = SimpleNamespace(contract_version=2, sha256=w.contract.sha256)
    assert inspect_checkpoint(path, w.run_id, contract) == "current"
    current = path.parent / "resumed-results/v2/step1.json"
    current.parent.mkdir()
    current.write_text("{}")
    assert "archive" in inspect_checkpoint(path, w.run_id, contract).lower()


def test_pending_ledger(executor, monkeypatch):
    w, services, b = executor
    proof = setup_stop(w, b)
    write = ledger.atomic_write

    def interrupt(root, path, data):
        if path == b.path:
            raise RuntimeError("power loss")
        write(root, path, data)

    with monkeypatch.context() as patch:
        patch.setattr(ledger, "atomic_write", interrupt)
        with pytest.raises(RuntimeError, match="power loss"):
            reserve(b)
    archive(w, reason="different")
    before = snapshot(w)
    report = run_worker(w, authorize=lambda _: True, recovery=proof)
    assert report["state"] == "waiting" and not services.calls
    assert snapshot(w) == before


@pytest.mark.parametrize("entry", ["direct", "review", "cli"])
@pytest.mark.parametrize("during", [False, True])
def test_entry(executor, entry, during):
    w, services, _ = executor
    if entry == "direct":
        stopped(w)
    else:
        stopped(w, "awaiting_human_review")
        decision(w, "implementation")
    prior = services.calls.copy()
    path = archive(w) if during else archive(w, reason="different")
    before = snapshot(w)
    callbacks = []

    def change(*args, **kwargs):
        callbacks.append(True)
        path.write_text("{}")
        return True

    if entry == "direct":
        with pytest.raises(ValueError):
            w.resume_operational(reconcile=change)
    elif entry == "review":
        services.review = SimpleNamespace(check_scope=change)
        with pytest.raises(ValueError):
            w.resume_review()
    else:
        report = resume_local(boundary(w), w, authorize=change, limit=1)
        assert report["state"] == "waiting" and "archive" in report["reason"].lower()
    assert callbacks == ([True] if during else [])
    assert services.calls == prior
    assert changes(before, w) == ({path.relative_to(w.root)} if during else set())
    if during:
        assert path.read_text() == "{}"


@pytest.mark.parametrize("point", ["authority", "owner", "accounting"])
def test_drift(executor, point):
    w, services, b = executor
    proof = setup_stop(w, b)
    identity = dict(operation="inflight")
    b.reserve("inflight", "U1-state", 20, 5, role="coder", binding=ledger.digest(identity))
    b.dispatch("inflight")
    folder = w.root / w.prefix / "model-calls"
    folder.mkdir(exist_ok=True)
    (folder / (sha256(b"inflight").hexdigest() + ".json")).write_text(json.dumps(
        dict(identity=identity, reply=dict(input_tokens=5, output_tokens=1))))
    path = archive(w)
    recover = b.recover
    expected = None

    def drift(event):
        nonlocal expected
        if point == event and expected is None:
            path.write_text("{}")
            expected = snapshot(w)
        return True

    def account(lease):
        assert point == "accounting"
        recover(lease)
        drift("accounting")

    b.recover = account
    proof = replace(proof, authorize=lambda _: drift("owner"))
    report = run_worker(w, authorize=lambda s: s != "prepare" or drift("authority"),
                        recovery=proof, limit=1)
    assert report["state"] == "waiting" and "archive" in report["reason"].lower()
    assert not services.calls and snapshot(w) == expected
    assert b.totals() == ((5, 1) if point == "accounting" else (20, 5))


@pytest.mark.parametrize("existing", [False, True])
def test_reconnect(executor, bundle, existing):
    w, _, b = executor
    setup_stop(w, b)
    path = archive(w) if existing else None
    original = path.read_bytes() if existing else None
    data, folder = bundle
    (folder / "input.json").write_text(json.dumps(data))
    w.lease.release()
    result = launch(folder)
    assert result[0]["outcome"] == "cancelled" and result[1] == [0, 0]
    assert (w.root / "permission").read_text() == "v1-step1-prepare"
    assert (w.root / "effect").read_text() == "v1-step2-prepare"
    if existing:
        assert path.read_bytes() == original
    final = snapshot(w)
    for _ in range(2):
        assert launch(folder) == result
        assert snapshot(w) == final
