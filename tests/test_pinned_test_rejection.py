"""Registered Apply and restart controls for frozen test review."""
import json
import subprocess
import sys
from types import SimpleNamespace

import pytest

from test_contracts import bundle
from test_scheduled_execution import provider
from test_test_review_coverage import begin, case, git, local, source, workspace
from unity_coder import delegated_apply as api
from unity_coder.core.ai_models import ModelError
from unity_coder.core.authority import Authority, Grant, Reviewer

REASON = "Missing automated cancellation assertion"


def registered(q, monkeypatch):
    root = q.host.root
    (root / "openspec/changes").mkdir(parents=True)
    raw = dict(root={"path": str(root)}, state="ready", schemaName="synthetic",
               changeName="demo", contextFiles={"tasks": ["tasks.md"]},
               tasks=[dict(id=str(i), description=name, done=False, sourcePath="tasks.md", line=i)
                      for i, name in enumerate(["Round", "Bonus"], 1)])
    monkeypatch.setattr(api, "instructions", lambda *args: raw)
    monkeypatch.setenv("FRAMEWORK_APPLY_HOST", "fixture")
    monkeypatch.setattr(api, "entry_points", lambda **kw: [SimpleNamespace(load=lambda: provider(q.ex))])
    scopes = [("engine", "*", "apply", "demo", "run1"),
              ("judge", "H", "review", "tests", "offline-reviewer")]
    grants = [Grant(str(i), "run1", q.contract.sha256, "human", role, role, uid, act, res,
                    dest, 100, 1, ()) for i, (role, uid, act, res, dest) in enumerate(scopes)]
    q.s.authority = Authority(
        q.ex.root, "run1", q.contract.sha256, grants, clock=lambda: 1,
        identify=lambda role, uid: role, authenticate=q.review.authenticate,
        dependencies={u.id: u.depends_on for u in q.contract.units},
        reviewer=Reviewer("judge", "readonly", "offline-reviewer", "independent",
                          ("coder",), ("work",), ("offline-implementer",)))
    q.s.authority.initialize()
    return lambda: api.dispatch(root, "demo")


@pytest.mark.parametrize("limit,outcome", [(3, "rework"), (1, "abandon")])
def test_registered_rejection(case, monkeypatch, limit, outcome):
    q = case
    q.s.budget.limits[2] = limit
    q.judge.reply = json.dumps(dict(valid=False, explanation=REASON))
    invoke = registered(q, monkeypatch)
    before = git(q.repo, "worktree", "list", "--porcelain")
    report = invoke()
    assert report["result"]["outcome"] == outcome
    assert len(q.judge.prompts) == 1 and not q.workers.calls and not q.verified
    assert q.s.tdd.state("H").preparation_attempts == 0
    assert not q.s.tdd.frozen
    assert (q.s.integration.path / "Tests/H.txt").read_bytes() == b"frozen behavior"
    assert git(q.repo, "worktree", "list", "--porcelain").count("worktree ") == before.count("worktree ")
    dossier = json.loads((q.ex.root / ".agent/runs/run1/dossier-v1.json").read_bytes())
    defect, = dossier["failed_units"]
    assert (defect["id"], defect["defect_class"], defect["attempts"]) == ("H", "contract", 0)
    assert REASON in defect["hypothesis"]
    evidence = json.loads((q.ex.root / defect["evidence_refs"][0]).read_bytes())
    assert evidence["reason"] == REASON and "H.A" in json.dumps(evidence)
    assert "demo:1" in json.dumps(evidence) and "demo:2" in json.dumps(evidence)


def test_missing_test_never_enters_authoring(case):
    q = case
    begin(q)
    root = q.s.integration.path
    git(root, "rm", "Tests/H.txt")
    git(root, "commit", "-m", "missing")
    q.workers.code = lambda *args: pytest.fail("unexpected authoring")
    with pytest.raises(ValueError):
        q.s.step("prepare", "lost")
    assert not q.workers.calls and not q.judge.prompts


@pytest.mark.parametrize("unknown", [True, False])
def test_operational(case, unknown):
    q = case
    begin(q)
    q.judge.reply = "malformed"
    if unknown:
        def lost(*args, **kwargs):
            q.s.budget.reserve("lost", "H", 10, 5)
            q.s.budget.uncertain("lost")
            raise ModelError("lost")
        q.judge.generate = lost
    result = q.s.step("prepare", "check")
    assert result.result["outcome"] == "operational"
    assert q.s.tdd.state("H").preparation_attempts == 0 and not q.workers.calls
    assert q.s.budget.totals() == ((10, 5) if unknown else (0, 0))


def test_editable_preparation(bundle, tmp_path):
    from test_workspaces import workspace as ordinary
    from unity_coder.core.coding_workers import TestReviewRejected

    ex, s, workers, *_ = local.__wrapped__(ordinary.__wrapped__(bundle, tmp_path), tmp_path)
    begin(SimpleNamespace(s=s, contract=ex.contract))

    def reject(*args):
        raise TestReviewRejected(REASON)

    workers.review_tests = reject
    assert s.step("prepare", "editable").next_stage == "prepare"
    author = next(u for u in ex.contract.units if u.role == "test")
    assert s.tdd.state(author.id).preparation_attempts == 1


def test_restart_after_settlement(case):
    q = case
    begin(q)
    q.judge.reply = json.dumps(dict(valid=False, explanation=REASON))
    q.s.budget.reserve("paid", "H", 10, 5)
    q.s.budget.reconcile("paid", 8, 3)
    assert q.s.step("prepare", "paid").result["outcome"] == "rework"
    effect = q.s.effects.read("review-paid-H")
    assert effect["identity"]["candidate"] == git(q.repo, "rev-parse", "HEAD")
    subprocess.run([sys.executable, "-B", "-c", """
import sys, json
from pathlib import Path
from unity_coder.core.effects import DurableEffects
from unity_coder.core.budget import BudgetLedger
root = Path(sys.argv[1])
effects = DurableEffects(root, sys.argv[2], None, None)
identity = json.loads(sys.argv[3])
def forbidden():
    raise AssertionError('replayed')
assert effects.call('review-paid-H', identity, forbidden)['rejected'] == sys.argv[4]
try:
    effects.call('review-paid-H', dict(identity, coverage='different'), forbidden)
except ValueError:
    pass
else:
    raise AssertionError('changed evidence')
assert BudgetLedger(root,'run1',input_limit=100000,output_limit=20000,max_cycles=3,max_added_units=2).totals() == (8,3)
""", str(q.ex.root), q.s.effects.prefix, json.dumps(effect["identity"]), REASON], check=True)
    q.grants.clear()
    with pytest.raises(ValueError):
        q.s.reconcile("prepare", "paid")
    assert len(q.judge.prompts) == 1 and q.s.budget.totals() == (8, 3)
