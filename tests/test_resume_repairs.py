import pytest
from test_contracts import bundle
from test_workspaces import workspace
from test_local_executor import local
from test_production_effect_recovery import reopen
from unity_coder.core.loop_control import Observation


@pytest.mark.parametrize("kind,owner,frozen,expected", [
    ("test","author",False,"author"), ("test","author",True,"architect"),
    ("implementation","A",False,"A"), ("asset","art",False,"art"),
    ("asset",None,False,"architect"), ("contract","B",False,"architect"),
    ("ambiguous","A",False,"judge"), ("infrastructure",None,False,"operations")])
def test_responsibility(kind,owner,frozen,expected):
    from unity_coder.core.repair_evidence import repair_target
    assert repair_target(kind,owner,frozen=frozen) == expected


def test_retained_repair_after_restart(local):
    executor, services, *_ = local
    key = "U1-state"
    failure = Observation("tests", ("same",))
    services.retry.evaluate(key, failure)
    services._save()
    restored = reopen(executor, services)
    assert restored.retry.evaluate(key, failure).kind == "escalate"
    assert restored.retry.state(key).failed_attempts == 2


def test_disclosure_stays_bounded():
    from unity_coder.core.repair_evidence import repair_scope
    assert repair_scope("A", ("A","B"), ("own",), (), "") == ("own",)
    with pytest.raises(ValueError):
        repair_scope("A", ("A",), ("own",), ("evidence",), "")
    with pytest.raises(ValueError):
        repair_scope("other", ("A",), ("own",), (), "reason")
    assert repair_scope("A", ("A",), ("own",), ("trace",), "missing location") == ("own","trace")


def test_interrupted_human_repair(local, monkeypatch):
    from test_local_executor import run
    from test_production_effect_recovery import Crash
    import unity_coder.core.local_executor as module
    from unity_coder.core.resume import run_worker
    executor, services, _, _, _, review = local
    assert run(executor)["outcome"] == "awaiting_human_review"
    evidence = module._verification(services.state["verification"])
    review.decide("credential", evidence.request, "implementation", findings=("fix behavior",))
    executor.resume_review()
    original = module.atomic_write
    def crash(root, path, content):
        if "/receipts/" in path and path.endswith("-repair.json"):
            raise Crash()
        return original(root, path, content)
    monkeypatch.setattr(module, "atomic_write", crash)
    with pytest.raises(Crash):
        executor.advance("repair")
    monkeypatch.setattr(module, "atomic_write", original)
    recovered = reopen(executor, services)
    assert run_worker(executor, authorize=lambda _:True, limit=1)["stage"] == "code"
    assert recovered.retry.state("U1-state").failed_attempts == 1
