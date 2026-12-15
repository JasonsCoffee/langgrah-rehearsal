"""Regression coverage for settled overruns, restart planning and provider receipts."""
import json
from hashlib import sha256

import pytest

from test_contracts import bundle
from test_workspaces import workspace
from test_local_executor import local, run
from test_antigravity import backend, events
from test_codex_backend import backend as codex
from unity_coder.core.ai_models import ModelError


def test_overrun_is_identified_and_charged_once(tmp_path, monkeypatch):
    stream = events()
    stream[-1]["result"]["usage"].update(output_tokens=6569, thinking_tokens=4720, total_tokens=17569)
    _, calls, ledger, seen = backend(tmp_path, monkeypatch, stream=stream)
    with pytest.raises(ModelError, match="exceeded dispatch allocation") as error:
        calls.generate("code", "A", "private", max_output_tokens=6000)
    assert error.value.diagnostics["failure_kind"] == "allocation_overrun"
    assert ledger.totals() == (11000, 6569)
    with pytest.raises(ModelError):
        calls.generate("code", "A", "private", max_output_tokens=6000)
    assert len([args for args, _ in seen if "--model" in args]) == 1


def test_replacement_policy_cannot_overwrite_codex_receipt(tmp_path):
    for limit in (2, 1):
        client, _, _, _ = codex(tmp_path, max_calls=limit)
        client.generate_operation("review", "approved", max_output_tokens=64)
    receipts = list((client.state / "codex-receipts").glob("*.json"))
    assert len({json.loads(p.read_bytes())["policy_sha256"] for p in receipts}) == 2


def save(path, value):
    path.write_text(json.dumps(value), encoding="utf8")


@pytest.fixture
def stopped(tmp_path):
    folder = tmp_path / ".agent/runs/example"
    (folder / "model-calls").mkdir(parents=True)
    identity = dict(run_id="example", contract_version=1, contract_sha256="a"*64)
    result = dict(**identity, outcome="operational", candidate_revision="b"*40)
    save(folder / "invocation.json", identity)
    save(folder / "result.json", result)
    save(folder / "executor-v1.json", dict(**identity, stage="ended", pending=None,
         steps=[dict(operation_id="v1-step3-code", stage="code", result=result)]))
    calls = {}
    for op, role, unit, output in [("v1-step1-prepare-review-T", "judge", "T", 100),
                                   ("v1-step3-code-A", "coder", "A", 2000),
                                   ("v1-step3-code-B", "coder", "B", 6569)]:
        calls[op] = dict(version=1, unit=unit, reserved=[30000, 6000], actual=[10000, output])
        wire = dict(identity=dict(call_id=op, unit_id=unit, role=role, output_limit=6000))
        if output > 6000:
            wire["failure"] = dict(input_tokens=10000, output_tokens=output, thinking_tokens=4720)
        else:
            wire["reply"] = dict(input_tokens=10000, output_tokens=output, text="DO NOT EXPORT")
        save(folder / "model-calls" / (sha256(op.encode()).hexdigest()+".json"), wire)
    save(folder / "budget.json", dict(limits=[500000, 100000, 3, 2], calls=calls,
         cycles={"1": dict(sha256=identity["contract_sha256"], lineages={u:[u] for u in "TAB"})}))
    return folder


def test_plan_is_read_only_and_uses_actual_charges(tmp_path, stopped):
    from unity_coder.recovery_plan import plan
    before = {p:p.read_bytes() for p in stopped.rglob("*") if p.is_file()}
    report = plan(tmp_path, "example", coder_limit=6, judge_limit=5, parallel_coders=2)
    assert report["remaining"] == dict(input=470000, output=91331, coder=4, judge=4)
    assert report["suggested_coder_output"] == 16384
    assert report["overruns"] == {"v1-step3-code-B": 6569}
    assert "DO NOT EXPORT" not in json.dumps(report)
    assert before == {p:p.read_bytes() for p in stopped.rglob("*") if p.is_file()}


@pytest.mark.parametrize("case", ["missing", "unsettled", "altered", "succeeded", "stale",
                                  "exhausted", "stopped", "mismatched", "extra", "unrelated"])
def test_invalid_or_uncertain_stop_blocks_advice(tmp_path, stopped, case):
    from unity_coder.recovery_plan import plan
    path = stopped / "budget.json"
    ledger = json.loads(path.read_bytes())
    call = ledger["calls"]["v1-step3-code-B"]
    if case == "missing":
        next((stopped / "model-calls").glob("*.json")).unlink()
    elif case == "unsettled":
        del call["actual"]
    elif case == "altered":
        call["actual"][1] -= 1
    elif case == "succeeded":
        result = json.loads((stopped / "result.json").read_bytes())
        save(stopped / "result.json", dict(result, outcome="pass"))
    elif case == "stale":
        call["version"] = 2
    elif case == "exhausted":
        ledger["limits"][1] = 12000
    elif case == "stopped":
        ledger["stopped"] = {"reason":"budget"}
    elif case == "mismatched":
        call["unit"] = "T"
    elif case == "extra":
        save(stopped / "model-calls/orphan.json", {})
    else:
        call["reserved"][1] = 8000
    save(path, ledger)
    with pytest.raises(ValueError):
        plan(tmp_path, "example", coder_limit=6, judge_limit=5, parallel_coders=2)

def test_stage_plan_preserves_judge_room_and_respects_role_caps():
    from unity_coder.core.coding_workers import StageTokenBudgets
    options = dict(implementers=2, test_units=1, coder_output=16000, judge_output=6000,
                   remaining=dict(input=400000, output=76000, coder=4, judge=2))
    stages = StageTokenBudgets.for_frozen_run(**options)
    assert stages.green == stages.refactor == 16000
    assert stages.final_review == stages.test_review == 6000
    for key, value in (("output", 75999), ("coder", 3), ("judge", 1)):
        with pytest.raises(ValueError):
            StageTokenBudgets.for_frozen_run(**(options | {"remaining": options["remaining"] | {key:value}}))
    with pytest.raises(ValueError):
        StageTokenBudgets.for_frozen_run(**options, coder_cap=15999)


def test_report_includes_stage_plan_and_protects_final_review(tmp_path, stopped):
    from unity_coder.recovery_plan import plan
    report = plan(tmp_path, "example", coder_limit=6, judge_limit=5, parallel_coders=2)
    assert report["stage_budgets"]["green"] == 16384
    assert report["stage_budgets"]["final_review"] == 6000
    with pytest.raises(ValueError):
        plan(tmp_path, "example", coder_limit=6, judge_limit=2, parallel_coders=2)


def test_unknown_failure_cannot_be_reclassified(tmp_path, stopped):
    from unity_coder.recovery_plan import plan
    path = stopped / "model-calls" / (sha256(b"v1-step3-code-B").hexdigest()+".json")
    receipt = json.loads(path.read_bytes())
    receipt["failure"]["failure_kind"] = "unrelated"
    save(path, receipt)
    with pytest.raises(ValueError):
        plan(tmp_path, "example", coder_limit=6, judge_limit=5, parallel_coders=2)


def test_graph_reports_overrun_without_exposing_private_error(local):
    executor, _, workers, _, _, review = local

    def reject(*args):
        raise ModelError("private output", diagnostics={"failure_kind": "allocation_overrun"})

    workers.code = reject
    result = run(executor)
    assert result["outcome"] == "operational"
    saved = json.loads((executor.root / executor.prefix / "result.json").read_bytes())
    assert saved["outcome"] == result["outcome"]
    assert "exceeded dispatch allocation" in saved["reason"]
    assert "private output" not in str(saved) + str(result)
    assert not (executor.root / review.path).exists()
