"""Installed Apply provider and a genuine disjoint sibling handoff."""
from types import SimpleNamespace
import pytest
from test_successor_writes import (case, project, local, workspace, bundle, source_bundle,
                                   FIRST, SECOND, git, green)
from test_scheduled_execution import provider
from unity_coder import delegated_apply as api
from unity_coder.core.authority import Denied


def test_registered_handoff(case, monkeypatch):
    q = case
    (q.project/"openspec/config.yaml").write_text("schema: superpowers\n")
    api.configure(q.project)
    monkeypatch.setenv("FRAMEWORK_APPLY_HOST","fixture")
    monkeypatch.setattr(api,"entry_points",lambda **kw:[SimpleNamespace(load=lambda:provider(q.ex))])
    report = api.dispatch(q.project,"queue-reorder")
    assert report["result"]["outcome"] == "awaiting_human_review"
    assert q.seen == [stage+k for k in (FIRST, SECOND) for stage in ("green","refactor")]
    assert q.s.budget.totals() == (20,8)
    assert q.checked[-1].full_suite and len(set(v.candidate_revision for v in q.checked)) == 5
    assert all((q.s.integration.path/g.resource).read_bytes() == b"refactor" for g in q.writes.values())


def test_parallel_disjoint(case):
    q = case
    q.s.budget.begin_cycle(1,q.s.contract.sha256,{u.id:q.s.contract.lineage_for(u.id) for u in q.s.contract.units})
    for stage in ("prepare","red","code","verify","refactor","final_verify"):
        q.s.step(stage,stage)
    assert len(q.seen) == 4 and q.checked[-1].full_suite
    assert all((q.s.integration.path/g.resource).read_bytes()==b"refactor" for g in q.writes.values())


@pytest.mark.parametrize("change",["stale","intermediate","actor","during"])
def test_dependency_holds(case,change):
    q = case
    green(q)
    q.s.step("refactor","polish")
    q.s.step("final_verify","checked")
    root = q.s.integration.path
    target = root/q.writes[SECOND].resource
    if change == "stale":
        q.host.passed[FIRST] = q.s.integration.base_revision
    elif change == "intermediate":
        git(root,"commit","--allow-empty","-m","foreign")
        q.host.passed[FIRST] = git(root,"rev-parse","HEAD")
    elif change == "actor":
        q.s.manager.rules.insensitive = True
        q.gate.identify = lambda role,uid: "wrong" if uid==SECOND else role
    else:
        q.after_send = lambda: git(root,"commit","--allow-empty","-m","race")
    from unity_coder.core.resource_admission import Deferred
    with pytest.raises((ValueError,RuntimeError,Deferred)):
        q.s.step("code","dependent")
    assert len(q.seen) == (3 if change=="during" else 2)
    assert target.read_bytes() == b"baseline"


def test_alias_never_integrates(case):
    from unity_coder.core.local_executor import WorkerPatch
    q = case
    green(q)
    path = q.writes[FIRST].resource
    q.s.manager.rules.insensitive = True
    q.s.workers.code = lambda *a: WorkerPatch({path.upper(): b"alias"}, "wrong spelling")
    with pytest.raises(ValueError):
        q.s.step("refactor","polish")
    assert (q.s.integration.path/path).read_bytes() == b"green"
