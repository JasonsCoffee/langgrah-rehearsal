import json
import pytest
from test_contracts import bundle
from test_workspaces import workspace
from test_executor_graph import executor
from resume_worker import prepare, launch
from unity_coder.core.progress import ProgressStore
from unity_coder.core.lifecycle import RunLease


def test_observation_never_publishes(tmp_path):
    p = ProgressStore(tmp_path, "run", contract_version=1, contract_sha256="rev")
    assert p.status() == {}
    assert not list(tmp_path.rglob("*"))
    first = p.publish("red", units={})
    p.heartbeat()
    path = tmp_path / ".agent/runs/run/status.json"
    path.write_text(json.dumps(first))
    before = path.read_bytes()
    assert p.status() == p.status() and p.status()["sequence"] == 2
    assert path.read_bytes() == before


def test_missing_host_and_steering(executor):
    from unity_coder.core.resume import run_worker
    worker, services, _ = executor
    assert run_worker(None, authorize=lambda _: True)["state"] == "waiting"
    assert run_worker(worker, authorize=lambda _: False)["state"] == "waiting"
    assert not services.calls
    worker.request_cancel()
    assert run_worker(worker, authorize=lambda _: True)["state"] == "waiting"
    assert not services.calls


def test_independent_worker_and_rival(bundle, workspace):
    root = prepare(bundle, workspace)
    lease = RunLease(root, "run1", "live")
    lease.acquire(owner_alive=lambda _: False)
    launch(root, "rival", expected=12)
    lease.release()
    assert launch(root, "tick")["stage"] == "red"
    assert launch(root, "revoked")["state"] == "waiting"
    assert not (root / "effect-red").exists()
    assert launch(root)["outcome"] == "awaiting_human_review"


def test_operational_stop_needs_bound_proof(executor):
    from hashlib import sha256
    from unity_coder.core.executor import StepResult
    from unity_coder.core.lifecycle import RunLifecycle
    from unity_coder.core.resume import run_worker, Recovery
    w, services, _ = executor
    original = services.step
    def stop(*args):
        result = RunLifecycle(w.root, w.run_id, contract_version=1,
            contract_sha256=w.contract.sha256).finish("operational",
            candidate_revision="baseline", reason="tool lost")
        return StepResult("ended", {}, result)
    services.step = stop
    w.advance("prepare")
    services.step = original
    assert run_worker(w, authorize=lambda _:True)["state"] == "waiting"
    evidence = w.root / "proof.json"
    evidence.write_bytes(b"local tool confirmed idle")
    resolution = Recovery("owner", "baseline", "v1-step1-prepare",
                          {"proof.json":sha256(evidence.read_bytes()).hexdigest()},
                          lambda grant: grant["contract"] == w.contract.sha256)
    evidence.write_bytes(b"changed")
    assert run_worker(w, authorize=lambda _:True, recovery=resolution)["state"] == "waiting"
    assert not services.calls
    evidence.write_bytes(b"local tool confirmed idle")
    assert run_worker(w, authorize=lambda _:True, recovery=resolution, limit=1)["stage"] == "red"
    assert len(services.calls) == 1


def test_deferred_heavy_stage(executor):
    from unity_coder.core.resume import run_worker, Resources
    w, services, _ = executor
    w.advance("prepare")
    report = run_worker(w, authorize=lambda _:True, resources=lambda: Resources(0,5,1,2,"idle"))
    assert report["state"] == "waiting" and len(services.calls) == 1
    assert w.stage() == "red"
    assert run_worker(w,authorize=lambda _:True,limit=1,
                      resources=lambda:Resources(5,5,1,2,"idle"))["stage"] == "code"
