"""Scope, dependencies and human intervention survive reconstruction."""
import pytest
from test_production_authority import Denied, grant, policy, request
from test_executor_graph import executor
from test_contracts import bundle
from unity_coder.core.authority import Authority


def test_pause_dependency_and_resume(tmp_path):
    grants = tuple(grant(id=u, unit=u) for u in "ABC")
    gate = policy(tmp_path, *grants)
    path = tmp_path / gate.path
    before = path.read_bytes()
    assert gate.status("A") == "active" and path.read_bytes() == before
    with pytest.raises(Denied):
        gate.steer("worker", "pause", "A")
    gate.steer("human", "pause", "A")
    again = policy(tmp_path, *grants, start=False)
    for unit in "AB":
        with pytest.raises(Denied):
            again.require(request(unit=unit))
    again.require(request(unit="C"))
    again.steer("human", "resume", "A", reconcile=lambda: True)
    again.require(request(unit="B"))
    again.steer("human", "scope", "A")
    with pytest.raises(Denied):
        again.steer("human", "resume", "A", reconcile=lambda: True)
    again.require(request(unit="C"))


def test_cancellation_and_unreconciled_pause(tmp_path):
    gate = policy(tmp_path)
    gate.steer("human", "pause", "A")
    with pytest.raises(Denied):
        gate.steer("human", "resume", "A", reconcile=lambda: False)
    gate.steer("human", "cancel", "A")
    with pytest.raises(Denied):
        gate.steer("human", "resume", "A", reconcile=lambda: True)
    with pytest.raises(Denied):
        policy(tmp_path, start=False).require(request())


def test_executor_steering_never_advances_on_status(executor):
    worker, services, ledger = executor
    gate = Authority(worker.root, "run", worker.contract.sha256,
                     (grant(revision=worker.contract.sha256),), clock=lambda: 10,
                     identify=lambda *_: "writer", authenticate=lambda s: "owner" if s == "human" else None)
    gate.initialize()
    services.authority = gate
    assert worker.steer("human", "status", "A") == "active"
    assert services.calls == [] and worker.stage() == "prepare"
    worker.steer("human", "cancel", "*")
    assert gate.status("A") == "cancel"
    assert (worker.root / worker.prefix / "cancel.json").is_file()
    assert ledger.totals() == (0, 0)
