"""Independent final review and target Verify with real graph, Git and pinned CLI."""
from contextlib import contextmanager
import json

import pytest

from test_contracts import bundle
from test_workspaces import workspace
from test_local_executor import local, run
from test_model_coding_workers import Calls
from test_delegated_apply import project, pytestmark as needs_cli
from unity_coder import delegated_apply as api
from unity_coder.core.architect_boundary import ArchitectBoundary, discover_context
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.local_executor import _verification


def result(task="queue-reorder:1.1", findings=None):
    return json.dumps({"summary": "Contract and quality checked", "tasks": {task: "Covered"},
                       "findings": findings or []})


def bind(services, reply):
    judge = Calls("judge", "independent", reply)
    reviewer = ModelCodingWorkers(services.contract, Calls("coder", "worker", ""), judge)
    services.workers.final_review = reviewer.final_review
    return judge


def test_final_review_after_full_suite_before_human(local):
    executor, services, workers, verified, repo, review = local
    judge = bind(services, result())
    assert run(executor)["outcome"] == "awaiting_human_review"
    assert len(judge.prompts) == 1
    prompt = judge.prompts[0][2]
    assert verified[-1].candidate_revision in prompt and "implemented" in prompt
    assert "Implement criterion" not in prompt and "No change needed" not in prompt
    assert review.state()["decision"] == "pending"
    assert any("final-review" in ref for ref in review.state()["evidence_refs"])


@pytest.mark.parametrize("reply", ["{}", "bad", result("wrong"),
    result(findings=[{"unit_id":"unknown","defect_class":"implementation","reason":"bug"}])])
def test_unusable_review_stops_before_human(local, reply):
    executor, services, workers, verified, repo, review = local
    bind(services, reply)
    assert run(executor)["outcome"] == "operational"
    assert not (executor.root / review.path).exists()


@pytest.mark.parametrize("kind", ["contract", "implementation"])
def test_final_findings_are_routed_before_review(local, kind):
    executor, services, workers, verified, repo, review = local
    judge = bind(services, result(findings=[
        {"unit_id":"U1-state","defect_class":kind,"reason":"Incorrect boundary"}]))
    original = judge.generate
    def generate(*args, **kwargs):
        reply = original(*args, **kwargs)
        judge.reply = result()
        return reply
    judge.generate = generate
    outcome = run(executor)["outcome"]
    if kind == "contract":
        assert outcome == "rework" and not (executor.root / review.path).exists()
    else:
        assert outcome == "awaiting_human_review"
        assert len(judge.prompts) == 2
        assert len(verified) == 5 and verified[-1].full_suite


@needs_cli
@pytest.mark.parametrize("schema", ["spec-driven", "superpowers"])
def test_verify_reuses_judgement_and_requires_exact_human_pass(project, local, schema, capsys):
    executor, services, workers, verified, repo, review = local
    (project / "openspec/config.yaml").write_text("schema: " + schema + "\n")
    api.configure(project)
    assert "delegated_apply verify" in (project / "AGENTS.md").read_text()
    judge = bind(services, result("queue-reorder:1"))

    @contextmanager
    def host(root, raw):
        context = discover_context(root, raw, sources={})
        yield ArchitectBoundary(root, executor.root, executor.run_id, executor.contract, context), executor

    change = "queue-reorder"
    folder = project / "openspec/changes" / change
    args = ["verify", "--root", str(project), "--change", change,
            "--state-root", str(executor.root), "--run-id", executor.run_id,
            "--candidate", str(services.integration.path)]
    waiting = api.dispatch(project, change, host)
    assert waiting["next_action"] == "wait"
    assert waiting["independent_review"]["summary"] == "Contract and quality checked"
    assert not waiting["eligible_tasks"]
    tasks = folder / "tasks.md"
    original = tasks.read_bytes()
    tasks.write_bytes(original.replace(b"[ ]", b"[x]"))
    assert api.main(args) != 0
    assert review.state()["decision"] == "pending"
    tasks.write_bytes(original)
    review.decide("credential", _verification(services.state["verification"]).request,
                  "accept", findings=())
    assert api.dispatch(project, change, host)["result"]["outcome"] == "pass"
    assert api.main(args) != 0
    tasks.write_bytes(original.replace(b"[ ]", b"[x]"))
    capsys.readouterr()
    assert api.main(args) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["tasks"] == {"queue-reorder:1":"Covered"}
    assert report["judge"] == "independent"
    assert len(judge.prompts) == 1
    source = services.integration.path / executor.contract.units[1].owns[0]
    original_source = source.read_bytes()
    source.write_bytes(b"unreviewed edit")
    assert api.main(args) != 0
    source.write_bytes(original_source)
    design = folder / "design.md"
    before = design.read_bytes()
    design.write_text("Different design")
    assert api.main(args) != 0
    design.write_bytes(before)
    ref = next(p for p in review.state()["evidence_refs"] if "final-review" in p)
    (executor.root / ref).write_text("{}")
    assert api.main(args) != 0
    assert review.state()["decision"] == "accept"


def test_altered_judge_evidence_blocks_review_offer(local):
    executor, services, workers, verified, repo, review = local
    for stage in ("prepare", "red", "code", "verify", "refactor", "final_verify"):
        executor.advance(stage)
    receipt = executor.root / services.state["final_review_ref"]
    data = json.loads(receipt.read_bytes())
    data["result"]["verdict"]["summary"] = "Different assessment"
    receipt.write_text(json.dumps(data))
    with pytest.raises(ValueError, match="review evidence"):
        executor.advance("review")
    assert not (executor.root / review.path).exists()


def test_same_model_receipt_never_reaches_human(local):
    executor, services, workers, verified, repo, review = local
    workers.final_review = lambda *args: {
        "coder": "same", "judge": "SAME", "verdict": json.loads(result())}
    assert run(executor)["outcome"] == "operational"
    assert not (executor.root / review.path).exists()
