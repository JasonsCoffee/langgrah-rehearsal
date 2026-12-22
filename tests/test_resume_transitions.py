"""W1. A plausible successor alone must never enter services."""
from types import SimpleNamespace
import json

import pytest

from test_contracts import bundle
from test_executor_graph import executor, StepResult, RunLifecycle
from unity_coder.cli import resume_local
from unity_coder.core.resume import run_worker, inspect_checkpoint


def stopped(w, outcome="operational"):
    if outcome == "awaiting_human_review":
        assert run_worker(w, authorize=lambda _: True)["outcome"] == outcome
    else:
        step = w.services.step

        def stop(*args):
            result = RunLifecycle(w.root, w.run_id, contract_version=1,
                                  contract_sha256=w.contract.sha256).finish(
                outcome, candidate_revision="baseline", reason="interrupted")
            return StepResult("ended", {}, result)

        w.services.step = stop
        w.advance("prepare")
        w.services.step = step
    return w._read()


def snapshot(w):
    return {p.relative_to(w.root): p.read_bytes() for p in w.root.rglob("*") if p.is_file()}


def denied(w, entry="worker", grant=True):
    calls = []
    def forbidden(*args):
        calls.append(args)
        raise ValueError("Unexpected entry")

    w.services.step = w.services.reconcile = forbidden
    recover = w.budget.recover
    def observe(lease):
        calls.append("budget")
        return recover(lease)
    w.budget.recover = observe
    before = snapshot(w)
    if entry == "executor":
        with pytest.raises(ValueError):
            w.advance(w.stage())
    else:
        if entry == "cli":
            boundary = SimpleNamespace(run_id=w.run_id, contract=w.contract, state_root=w.root,
                                       observe=lambda: {"next_action": "resume"})
            result = resume_local(boundary, w, authorize=lambda _: grant, limit=1)
        else:
            result = run_worker(w, authorize=lambda _: grant, limit=1)
        assert not calls
        assert result["state"] == "waiting" and result["reason"] and result["actor"]
    assert not calls
    assert snapshot(w) == before


@pytest.mark.parametrize("stage", ["prepare", "repair", "rework", "finalize"])
@pytest.mark.parametrize("entry", ["worker", "executor", "cli"])
def test_stage_only(executor, stage, entry):
    w, services, _ = executor
    state = stopped(w, "operational" if stage == "prepare" else "awaiting_human_review")
    w._write(dict(state, stage=stage))
    denied(w, entry)
    assert inspect_checkpoint(w.root / w.path, w.run_id, w.contract) != "current"


@pytest.mark.parametrize("outcome", ["abandon", "rework", "cancelled"])
def test_final_outcome(executor, outcome):
    w, _, _ = executor
    state = stopped(w, outcome)
    w._write(dict(state, stage="prepare", retire_result=state["steps"][-1]["result"]))
    denied(w, "executor")


@pytest.mark.parametrize("fault", ["marker", "missing", "archive", "active", "revoked",
                                    "historical", "copied", "other-run", "other-contract"])
def test_contradictory_retirement(executor, fault):
    w, _, _ = executor
    state = stopped(w)
    last = state["steps"][-1]["result"]
    folder = w.root / w.prefix
    if fault == "marker":
        w._write(dict(state, stage="prepare", retire_result=last))
    else:
        w.resume_operational(reconcile=lambda: True)
        if fault == "missing":
            (folder / "result.json").unlink()
        elif fault == "archive":
            archive = folder / "resumed-results/step1.json"
            archive.parent.mkdir(exist_ok=True)
            archive.write_text("{}")
        elif fault == "active":
            (folder / "result.json").write_text("{}")
        elif fault == "historical":
            w.advance("prepare")
            changed = w._read()
            changed["steps"][0]["result"]["candidate_revision"] = "other"
            w._write(changed)
        elif fault in ("copied", "other-run", "other-contract"):
            field = {"copied":"candidate_revision", "other-run":"run_id",
                     "other-contract":"contract_sha256"}[fault]
            changed = w._read()
            changed["steps"][-1]["result"][field] = "other"
            changed["retire_result"][field] = "other"
            (folder / "result.json").write_text(json.dumps(changed["retire_result"]))
            w._write(changed)
    denied(w, grant=fault != "revoked")


def decision(w, value):
    record = dict(request=dict(run_id=w.run_id, contract_version=1,
                               contract_sha256=w.contract.sha256, candidate_revision="candidate"),
                  candidate_revision="candidate", reviewer="authenticated", decision=value,
                  evidence_refs=["evidence/test.json"], findings=[] if value == "accept" else ["issue"])
    (w.root / "evidence").mkdir(exist_ok=True)
    (w.root / "evidence/test.json").write_text("{}")
    path = w.root / w.prefix / "review.json"
    path.write_text(json.dumps(record))
    return path, record


@pytest.mark.parametrize("fault", ["absent", "decision", "successor", "candidate", "reviewer"])
def test_review_drift_after_authorization(executor, fault):
    w, _, _ = executor
    stopped(w, "awaiting_human_review")
    path, record = decision(w, "implementation")
    w.resume_review()
    if fault == "absent":
        path.unlink()
    elif fault == "successor":
        w._write(dict(w._read(), stage="finalize"))
    else:
        record[{"reviewer":"reviewer", "decision":"decision", "candidate":"candidate_revision"}[fault]] = "other"
        path.write_text(json.dumps(record))
    denied(w)
