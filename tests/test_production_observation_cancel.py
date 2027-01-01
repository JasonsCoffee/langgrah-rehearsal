"""In-flight production progress and cancellation; no network or editor."""
import time

from cancellation_readiness import Gate, isolated
from test_workspaces import git
from test_local_executor import run


@isolated
def test_progress_and_heartbeat_continue_during_blocking_verification(local):
    executor, services, _, _, _, _ = local
    gate = Gate({"verifier"}, "red")
    original = services.verifier

    def blocked(request, root, patches):
        gate.park("verifier", "red")
        return original(request, root, patches)

    def observe():
        deadline = time.monotonic() + 3
        seen = []
        while time.monotonic() < deadline:
            status = executor.progress.status()
            if status.get("active_verification"):
                seen.append(status)
                if len(seen) > 1 and seen[-1]["sequence"] > seen[0]["sequence"]:
                    break
            time.sleep(.05)
        assert len(seen) > 1
        assert seen[-1]["sequence"] > seen[0]["sequence"]
        assert seen[-1]["stage"] == "red"
        assert seen[-1]["active_verification"] == git(services.integration.path, "rev-parse", "HEAD")
        assert set(seen[-1]["attempts"]) == set(services.tdd.units)

    executor.advance("prepare")
    services.verifier = blocked
    gate.run(lambda: executor.advance("red"), observe)
    sequence = executor.progress.status()["sequence"]
    time.sleep(.7)
    assert executor.progress.status()["sequence"] == sequence


@isolated
def test_cancel_during_coding_joins_workers_and_prevents_integration(local):
    executor, services, workers, _, repo, _ = local
    expected = {unit.id for unit in executor.contract.units if unit.role == "impl"}
    assert len(expected) == 2
    gate = Gate(expected, "green")
    original = workers.code

    def blocked(unit, stage, *args):
        gate.park(unit.id, stage)
        return original(unit, stage, *args)

    workers.code = blocked
    result = gate.run(lambda: run(executor), executor.request_cancel)
    assert result["outcome"] == "cancelled"
    assert git(services.integration.path, "rev-parse", "HEAD") == git(repo, "rev-parse", "HEAD")
    assert all(stage == "green" for _, stage in workers.calls)
    assert sorted(uid for uid, _ in workers.calls) == sorted(expected)
    assert executor.outcome() == "cancelled"


@isolated
def test_cancel_during_verification_preserves_evidence_without_new_coding(local):
    executor, services, workers, _, _, _ = local
    gate = Gate({"verifier"}, "red")
    original = services.verifier

    def blocked(*args):
        gate.park("verifier", "red")
        return original(*args)

    services.verifier = blocked
    result = gate.run(lambda: run(executor), executor.request_cancel)
    assert result["outcome"] == "cancelled"
    assert workers.calls == []
    assert list((executor.root / services.prefix / "evidence").glob("*.json"))
