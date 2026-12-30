"""Durability, spend conservation and authority changes at actual effect boundaries."""
from multiprocessing import get_context
import pytest
from test_successor_writes import (case, project, local, workspace, bundle, source_bundle,
                                   FIRST, git, green, Authority, Denied)
from test_contracts import load
from scheduling_fixture import Host
from unity_coder.core.local_executor import LocalExecutionServices
from unity_coder.core.ai_models import ModelError
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.lifecycle import RunLifecycle
from unity_coder.core.review import ReviewGate
from unity_coder.core.workspaces import WorkspaceManager
from unity_coder.core import execution_host


@pytest.mark.parametrize("mode", ["legacy","exhaust","expire","revoke","late","proof","unknown"])
def test_recovery_limits(case,mode,monkeypatch):
    q = case
    green(q)
    s = q.s
    g = q.writes[FIRST]
    def revoke():
        q.gate.revoke("credential",g.id)

    if mode == "legacy":
        again = Authority(s.root,"run1",s.contract.sha256,tuple(q.gate.grants.values()),
                          identify=q.gate.identify, authenticate=q.gate.authenticate, clock=q.gate.clock,
                          dependencies=q.gate.dependencies, reviewer=q.gate.reviewer)
        assert again.status(FIRST) == "active"
        again.require(g.scope)
    if mode == "expire":
        q.before = lambda: setattr(q,"now",100)
    if mode == "revoke":
        reserve = s.budget.reserve
        def interrupt(*args,**kw):
            reserve(*args,**kw)
            revoke()
        monkeypatch.setattr(s.budget,"reserve",interrupt)
    if mode == "late":
        q.after_send = revoke
    if mode == "proof":
        q.before = lambda: (s.root/s.state["evidence_ref"]).write_bytes(b"{}")
    if mode == "unknown":
        def lost():
            raise ModelError("unconfirmed")
        q.after_send = lost
        s.step("refactor","polish")
        assert s.budget.totals()[1] >= 34 and len(q.seen) == 2
    else:
        with pytest.raises(Denied):
            s.step("refactor","polish")
        assert s.budget.totals() == ((10,4) if mode=="late" else (5,2))
        assert len(q.seen) == (2 if mode=="late" else 1)
        if mode in {"expire","legacy","proof","exhaust"}:
            assert len(s.budget._read()["calls"]) == 1
    assert (s.integration.path/g.resource).read_bytes() == b"green"


def restart(data, grants, reviewer, scopes, base):
    c = load(data)
    tmp = data[1]
    root = tmp/"state"
    manager = WorkspaceManager(tmp/"host/Assets/Game",tmp/"external",c,c._rules,
                               run_id="run1",imported_roots=())
    integration = manager.reopen_integration(1,base)
    gate = Authority(root,"run1",c.sha256,grants,identify=lambda role,uid:role,
                     authenticate=lambda _: "human",clock=lambda:1,reviewer=reviewer,
                     dependencies={u.id:u.depends_on for u in c.units})
    gate.successors = scopes
    gate.successor_owner = lambda:"human"
    budget = BudgetLedger(root,"run1",input_limit=100000,output_limit=20000,max_cycles=3,max_added_units=2)
    review = ReviewGate(RunLifecycle(root,"run1",contract_version=1,contract_sha256=c.sha256),
                        authenticate_human=lambda _: "human")
    schedule = Host(tmp/"pool").schedule("run1",c.sha256)
    s = LocalExecutionServices(manager,integration,budget,object(),None,review,
                               preflight=lambda:None,authority=gate,schedule=schedule)
    def duplicate(*a,**kw):
        raise AssertionError("repeated write")
    execution_host.atomic_write = duplicate
    s.reconcile("refactor","polish")
    assert budget.totals() == (10,4)
    assert git(integration.path,"rev-list","--count",base+"..HEAD") == "2"


@pytest.mark.parametrize("when",["before","after","changed"])
def test_restart(case,bundle,when,monkeypatch):
    q = case
    green(q)
    s = q.s
    original = s.effects.apply
    def crash(*a,**kw):
        if when=="after":
            original(*a,**kw)
        raise InterruptedError()
    monkeypatch.setattr(s.effects,"apply",crash)
    with pytest.raises(InterruptedError):
        s.step("refactor","polish")
    assert len(q.seen) == 2
    if when=="changed":
        monkeypatch.setattr(s.effects,"apply",original)
        (s.root/s.state["evidence_ref"]).write_bytes(b"{}")
        with pytest.raises(ValueError):
            s.reconcile("refactor","polish")
        assert len(q.seen) == 2 and (s.integration.path/q.writes[FIRST].resource).read_bytes()==b"green"
        return
    for _ in range(2):
        proc = get_context("spawn").Process(target=restart,args=(bundle,tuple(q.gate.grants.values()),
                    q.gate.reviewer,q.gate.successors,s.integration.base_revision))
        proc.start()
        proc.join(90)
        assert proc.exitcode == 0
