"""Real Git, registered Apply and a single writable consumer."""
from dataclasses import replace
from types import SimpleNamespace

import pytest

from scheduling_fixture import Host, WORK
from test_dependency_reuse import pair, binding, result, ps
from test_local_executor import (BudgetLedger, LocalExecutionServices, ProductionExecutor,
                                 ReviewGate, RunLease, RunLifecycle, WorkerPatch)
from test_scheduled_execution import provider
from test_workspaces import git
from unity_coder import delegated_apply as api
from unity_coder.core.authority import Authority, Grant, Reviewer, Successor, digest
from unity_coder.core.dispatch import ready_units
from unity_coder.core.production_scheduling import Job
from unity_coder.core.workspaces import WorkspaceManager


@pytest.fixture
def rig(tmp_path, monkeypatch):
    q = pair(tmp_path)
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-b", "fixture/base")
    for k,v in [("user.name","Tester"), ("user.email","test@example.invalid"), ("core.autocrlf","false")]:
        git(repo, "config", k, v)
    for unit in q.old.units:
        path = repo / unit.owns[0]
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(q.files[unit.id])
    for host, bundle, name in [(q.first,q.a,"parent"), (q.host,q.b,"seed")]:
        for path, raw in bundle.files().items():
            (repo/path).parent.mkdir(parents=True, exist_ok=True)
            (repo/path).write_bytes(raw)
        for f in ("presentation.json","coding-profile.json","environment.json"):
            (repo/f).write_bytes((host.root/f).read_bytes())
        git(repo,"add",".")
        git(repo,"commit","-m",name)
        setattr(q,name,git(repo,"rev-parse","HEAD"))
    c = q.current
    m = WorkspaceManager(repo,tmp_path/"w",c,q.host.rules,run_id="run1",imported_roots=())
    ws = m.create_integration(2,q.seed)
    state = tmp_path/"state"
    lease = RunLease(state,"run1","host")
    lease.acquire(owner_alive=lambda _:False)
    book = BudgetLedger(state,"run1",input_limit=100000,output_limit=20000,max_cycles=3,max_added_units=2)
    for contract in (q.old,c):
        book.begin_cycle(contract.contract_version,contract.sha256,
                         {u.id:contract.lineage_for(u.id) for u in contract.units})
    review = ReviewGate(RunLifecycle(state,"run1",contract_version=2,contract_sha256=c.sha256),
                        authenticate_human=lambda value:"human")
    scopes = [("engine","*","apply","demo","run1"), ("judge","H","review","tests","offline-reviewer"),
              ("judge","*","review","final","offline-reviewer"),
              ("coder","G","write","Runtime/G.txt",q.seed)]
    for stage in ("green","refactor"):
        scopes += [("coder","G","work",stage,ws.branch), ("engine","G","integrate",stage,ws.branch)]
    grants = [Grant(str(i),"run1",c.sha256,"human",role,role,u,op,r,d,100,2,())
              for i,(role,u,op,r,d) in enumerate(scopes)]
    gate = Authority(state,"run1",c.sha256,grants,clock=lambda:1,identify=lambda r,u:r,
                     authenticate=review.authenticate,dependencies={u.id:u.depends_on for u in c.units},
                     reviewer=Reviewer("judge","readonly","offline-reviewer","independent",
                                       ("coder",),("work",),("offline-implementer",)),
                     successors=(Successor("3",digest(str(m.repository)),ws.branch,2,
                                           ("green","refactor"),("A",),2),),
                     successor_owner=lambda:"human")
    gate.initialize()
    pool = Host(tmp_path/"pool")
    pool.jobs["G"] = Job("G",WORK,needs=("A",))
    q.calls, q.checks, q.finals, q.reviews = [], [], [], []
    q.allowed, q.covered, q.fault = True, True, ""
    q.scope = binding(q) if hasattr(ps, "ReuseScope") else None

    def verify(req,root,patches):
        q.checks.append(req)
        first = req.candidate_revision == q.seed
        bad = ("H.G",) if first and q.fault == "red" else ("H.A",) if q.fault == "failed" else ()
        evidence = result(req,bad)
        if q.fault == "partial":
            return replace(evidence,test_result=replace(evidence.test_result,executed=()))
        if "H.A" in req.test_selection and "H.A" not in bad:
            pool.passed["A"] = req.candidate_revision
        return evidence

    def code(unit,stage,*args):
        q.calls.append((unit.id,stage))
        return WorkerPatch({unit.owns[0]:stage.encode()},"change consumer")

    def tests(unit,files,token,*,coverage):
        q.reviews.append(coverage)
        return "Consumer change covered, dependency obligations unchanged"

    def final(evidence,files,token):
        q.finals.append((evidence,files))
        findings = [{"unit_id":"A","reason":"bad dependency","defect_class":"implementation"}] if q.fault=="finding" else []
        return dict(judge="offline-reviewer",coder="offline-implementer",
                    verdict=dict(summary="reviewed",tasks={"demo:1":"covered","demo:2":"covered"},findings=findings))

    from unity_coder.core.review import ReviewPackage

    def guidance(request):
        return ReviewPackage(request, "visual", ("Runtime/G.txt",),
                             "Open the synthetic consumer output alongside its verified upstream reference.",
                             ("Compare the revised label with the original icon.",),
                             ("Runtime/A.txt",), "Text fixtures exercise review routing only.")

    def reopen():
        q.s = LocalExecutionServices(m,ws,book,SimpleNamespace(code=code,review_tests=tests,final_review=final),
                    verify,review,review_package=guidance,preflight=lambda:None,authority=gate,schedule=pool.schedule("run1",c.sha256),
                    review_source=lambda:(q.host,q.b),review_access=lambda uid,p:True)
        q.s.reuse_source = lambda:q.scope
        q.s.reuse_coverage = lambda record:q.covered and record["unit"]=="A" and bool(q.reviews)
        q.ex = ProductionExecutor(state,"run1",c,book,lease,q.s)

    q.reopen, q.ws, q.book = reopen, ws, book
    reopen()
    root = q.host.root
    (root/"openspec/changes").mkdir(parents=True)
    monkeypatch.setenv("FRAMEWORK_APPLY_HOST","fixture")
    monkeypatch.setattr(api,"entry_points",lambda **kw:[SimpleNamespace(load=lambda:provider(q.ex))])
    monkeypatch.setattr(api,"instructions",lambda *args:dict(root={"path":str(root)},state="ready",
        schemaName="synthetic",changeName="demo",contextFiles={"tasks":["tasks.md"]},
        tasks=[dict(id=str(i),description=name,done=False,sourcePath="tasks.md",line=i)
               for i,name in enumerate(["Round","Bonus"],1)]))
    q.run = lambda:api.dispatch(root,"demo")
    return q


def test_ready_after_freeze(rig):
    rig.s.step("prepare","prep")
    rig.s.step("red","base")
    assert ready_units(rig.s.tdd) == ("G",)


@pytest.mark.parametrize("fault", ["","red"])
def test_registered(rig,fault):
    q = rig
    q.fault = fault
    assert q.run()["result"]["outcome"] == "awaiting_human_review"
    assert q.calls == [("G","green"),("G","refactor")]
    assert len(q.reviews)==len(q.finals)==1
    assert q.finals[0][0].full_suite_verified and q.finals[0][1]["Runtime/A.txt"]=="verified"
    assert set(q.checks[-1].test_selection)=={"H.A","H.G"}
    assert q.book.totals()==(0,0) and not list(q.root.glob("w/**/unit-v2-A"))
    assert q.s.state["reuse"]["unit"]=="A"
    assert q.s.review.state()["decision"]=="pending"


@pytest.mark.parametrize("fault", ["denied","failed","partial","coverage","missing"])
def test_before_worker(rig,fault):
    q = rig
    q.fault = fault
    q.allowed = fault != "denied"
    q.covered = fault != "coverage"
    if fault=="missing":
        q.s.reuse_coverage=None
    with pytest.raises((ValueError,RuntimeError,PermissionError)):
        q.run()
    assert not q.calls and not q.finals and not q.book.totals()[0]


@pytest.mark.parametrize("fault", ["restart","rollback","drift","lost","revoked","receipt"])
def test_reconcile(rig,fault):
    q = rig
    q.s.step("prepare","prep")
    q.reopen()
    q.s.step("red","base")
    q.reopen()
    q.s.reconcile("red","base")
    assert len(q.checks)==len(q.reviews)==1
    if fault=="restart":
        q.s.step("code","write")
        assert q.calls==[("G","green")]
        return
    if fault=="lost":
        q.s.reuse_source=None
    if fault=="revoked":
        q.allowed=False
    if fault=="receipt":
        q.s.effects.write("verify-base",{})
    if fault in ("drift","rollback"):
        p=q.ws.path/"Runtime/A.txt"
        p.write_bytes(b"change")
        git(q.ws.path,"commit","-am","foreign")
        if fault=="rollback":
            p.write_bytes(b"verified")
            git(q.ws.path,"commit","-am","revert")
    with pytest.raises((RuntimeError,ValueError,PermissionError)):
        q.s.step("code","write")
    assert not q.calls


def test_protected_finding(rig):
    rig.fault="finding"
    assert rig.run()["result"]["outcome"]=="rework"
    assert rig.calls==[("G","green"),("G","refactor")]
    assert len(rig.finals)==1
