"""Offline controls for a verified no-change producer and dependent writer."""
from hashlib import sha256
from multiprocessing import get_context
from types import SimpleNamespace

import pytest

from test_successor_handoff import (FIRST, SECOND, api, bundle, case, git, green, local,
                                    project, provider, source_bundle, workspace)
from unity_coder.core.authority import Denied
from unity_coder.core.local_executor import WorkerPatch


def no_change(q):
    original = q.s.workers.code

    def code(unit, stage, *args):
        patch = original(unit, stage, *args)
        if unit.id == FIRST and stage == "refactor":
            return WorkerPatch({}, "Green is already minimal")
        return patch

    q.s.workers.code = code


def snapshot(q):
    return {k: sha256((q.s.integration.path / g.resource).read_bytes()).hexdigest()
            for k, g in q.writes.items()}


def test_registered_unchanged_producer(case, monkeypatch):
    q = case
    no_change(q)
    (q.project / "openspec/config.yaml").write_text("schema: superpowers\n")
    api.configure(q.project)
    monkeypatch.setenv("FRAMEWORK_APPLY_HOST", "fixture")
    monkeypatch.setattr(api, "entry_points", lambda **kw: [SimpleNamespace(load=lambda: provider(q.ex))])
    try:
        report = api.dispatch(q.project, "queue-reorder")
    except Denied:
        print(q.seen, q.s.budget.totals(), snapshot(q), q.s.tdd.state(FIRST).stage,
              [r.candidate_revision for r in q.checked], q.host.passed)
        raise
    assert report["result"]["outcome"] == "awaiting_human_review"
    assert q.seen == ["green"+FIRST, "refactor"+FIRST, "green"+SECOND, "refactor"+SECOND]
    assert q.s.budget.totals() == (20, 8)
    assert q.checked[1].candidate_revision == q.checked[2].candidate_revision
    assert q.checked[3].candidate_revision != q.checked[2].candidate_revision
    assert q.checked[-1].full_suite and len(q.checked) == 5
    assert git(q.s.integration.path, "rev-list", "--count", q.s.integration.base_revision+"..HEAD") == "3"
    assert snapshot(q) == {FIRST: sha256(b"green").hexdigest(), SECOND: sha256(b"refactor").hexdigest()}
    journal = q.gate._read()["writes_v1"]
    assert len(journal["history"]) == 4
    prior = journal["history"][:2]
    assert prior[1]["before"] == prior[1]["after"] == q.checked[1].candidate_revision
    import json
    expected = sha256(json.dumps(prior, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    assert journal["operations"][journal["history"][2]["token"]]["history"] == expected


def completed(q):
    no_change(q)
    green(q)
    s = q.s
    s.step("refactor", "polish")
    s.step("final_verify", "checked")
    assert s.tdd.state(FIRST).stage == "complete"
    assert q.checked[-2].candidate_revision == q.checked[-1].candidate_revision
    assert q.seen == ["green"+FIRST, "refactor"+FIRST]


@pytest.mark.parametrize("fault", ["missing", "changed", "pending", "foreign", "worker", "no_final"])
def test_unproven_history(case, fault):
    q = case
    completed(q)
    s = q.s
    before = snapshot(q)
    calls = s.budget._read()["calls"]
    if fault == "missing":
        (s.root / s.prefix / "receipts/polish.json").unlink()
    elif fault == "changed":
        (s.root / s.state["evidence_ref"]).write_bytes(b"{}")
    elif fault == "pending":
        state = q.gate._read()
        state["writes_v1"]["pending"] = {"token": "polish-"+FIRST}
        q.gate._write(state)
    elif fault == "foreign":
        git(s.integration.path, "commit", "--allow-empty", "-m", "unrelated")
        q.host.passed[FIRST] = git(s.integration.path, "rev-parse", "HEAD")
    elif fault == "worker":
        name = "worker-polish-" + FIRST
        receipt = s.effects.read(name)
        receipt["result"]["reason"] = "changed"
        s.effects.write(name, receipt)
    else:
        state = q.gate._read()
        del state["writes_v1"]["checks"]["checked"]
        q.gate._write(state)
    with pytest.raises(Denied):
        s.step("code", "dependent")
    assert len(q.seen) == 2 and s.budget.totals() == (10, 4)
    assert s.budget._read()["calls"] == calls and snapshot(q) == before


def test_parallel_current_peer(case):
    q = case
    no_change(q)
    s = q.s
    s.budget.begin_cycle(1, s.contract.sha256, {u.id: s.contract.lineage_for(u.id) for u in s.contract.units})
    for stage in ("prepare", "red", "code", "verify", "refactor", "final_verify"):
        s.step(stage, stage)
    assert len(q.seen) == 4 and q.checked[-1].full_suite
    assert snapshot(q)[FIRST] == sha256(b"green").hexdigest()
    assert snapshot(q)[SECOND] == sha256(b"refactor").hexdigest()


def resume(data, grants, reviewer, scopes, base, revision):
    from test_successor_recovery import (load, WorkspaceManager, Authority, BudgetLedger, Host,
                                         ReviewGate, RunLifecycle, LocalExecutionServices)
    from scheduling_fixture import WORK
    from unity_coder.core.production_scheduling import Job

    c = load(data)
    tmp = data[1]
    root = tmp / "state"
    manager = WorkspaceManager(tmp / "host/Assets/Game", tmp / "external", c, c._rules,
                               run_id="run1", imported_roots=())
    integration = manager.reopen_integration(1, base)
    gate = Authority(root, "run1", c.sha256, grants, identify=lambda role, uid: role,
                     authenticate=lambda _: "human", clock=lambda: 1, reviewer=reviewer,
                     dependencies={u.id: u.depends_on for u in c.units},
                     successors=scopes, successor_owner=lambda: "human")
    ledger = BudgetLedger(root, "run1", input_limit=100000, output_limit=20000, max_cycles=3, max_added_units=2)
    review = ReviewGate(RunLifecycle(root, "run1", contract_version=1, contract_sha256=c.sha256),
                        authenticate_human=lambda _: "human")
    host = Host(tmp / "pool")
    host.jobs[SECOND] = Job(SECOND, WORK, needs=(FIRST,))
    host.passed[FIRST] = revision
    s = LocalExecutionServices(manager, integration, ledger, object(), None, review,
                               preflight=lambda: None, authority=gate, schedule=host.schedule("run1", c.sha256))
    assert s.reconcile("code", "dependent").next_stage == "verify"
    assert git(integration.path, "rev-list", "--count", base+"..HEAD") == "2"
    assert ledger.totals() == (15, 6)
    assert len(gate._read()["writes_v1"]["history"]) == 3


def test_fresh_restart(case, bundle, monkeypatch):
    q = case
    completed(q)

    def stop(*args):
        raise InterruptedError()

    monkeypatch.setattr(q.s.effects, "apply", stop)
    with pytest.raises(InterruptedError):
        q.s.step("code", "dependent")
    assert len(q.seen) == 3
    for _ in range(2):
        proc = get_context("spawn").Process(target=resume, args=(
            bundle, tuple(q.gate.grants.values()), q.gate.reviewer, q.gate.successors,
            q.s.integration.base_revision, q.host.passed[FIRST]))
        proc.start()
        proc.join(90)
        assert proc.exitcode == 0
