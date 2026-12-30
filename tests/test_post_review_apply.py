"""Real Git, registered Apply and a single writable producer."""
from dataclasses import replace
from types import SimpleNamespace

import pytest

from scheduling_fixture import Host, WORK
from test_dependency_reuse import result
from test_post_review_consumer import lineage, downstream
from test_post_review_cycles import grant
from unity_coder.openspec_verify import verify as target_verify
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
    q = lineage(tmp_path)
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
        (repo/"Tests/H.txt").write_bytes((host.root/"Tests/H.txt").read_bytes())
        for path, raw in bundle.files().items():
            (repo/path).parent.mkdir(parents=True, exist_ok=True)
            (repo/path).write_bytes(raw)
        for f in ("presentation.json","coding-profile.json","environment.json"):
            (repo/f).write_bytes((host.root/f).read_bytes())
        git(repo,"add",".")
        git(repo,"commit","-m",name)
        setattr(q,name,git(repo,"rev-parse","HEAD"))
    q.host.revision_grant = grant(q.old, parent=q.parent)
    c = q.current
    m = WorkspaceManager(repo,tmp_path/"w",c,q.host.rules,run_id="run1",imported_roots=())
    ws = m.create_integration(4,q.seed)
    state = tmp_path/"state"
    lease = RunLease(state,"run1","host")
    lease.acquire(owner_alive=lambda _:False)
    book = BudgetLedger(state,"run1",input_limit=100000,output_limit=20000,max_cycles=4,max_added_units=2)
    for contract in [*q.history,c]:
        book.begin_cycle(contract.contract_version,contract.sha256,
                         {u.id:contract.lineage_for(u.id) for u in contract.units})
    review = ReviewGate(RunLifecycle(state,"run1",contract_version=4,contract_sha256=c.sha256),
                        authenticate_human=lambda value:"human")
    scopes = [("engine","*","apply","demo","run1"), ("judge","H","review","tests","offline-reviewer"),
              ("judge","*","review","final","offline-reviewer"),
              ("coder","A","write","Runtime/A.txt",q.seed),
              ("engine","*","complete","finalize",ws.branch)]
    for stage in ("green","refactor"):
        scopes += [("coder","A","work",stage,ws.branch), ("engine","A","integrate",stage,ws.branch)]
    grants = [Grant(str(i),"run1",c.sha256,"human",role,role,u,op,r,d,100,2,())
              for i,(role,u,op,r,d) in enumerate(scopes)]
    gate = Authority(state,"run1",c.sha256,grants,clock=lambda:1,identify=lambda r,u:r,
                     authenticate=review.authenticate,dependencies={u.id:u.depends_on for u in c.units},
                     reviewer=Reviewer("judge","readonly","offline-reviewer","independent",
                                       ("coder",),("work",),("offline-implementer",)),
                     successors=(Successor("3",digest(str(m.repository)),ws.branch,4,
                                           ("green","refactor"),(),2),),
                     successor_owner=lambda:"human")
    gate.initialize()
    pool = Host(tmp_path/"pool")
    pool.jobs["G"] = Job("G",WORK,needs=("A",))
    q.calls, q.checks, q.finals, q.reviews = [], [], [], []
    q.allowed, q.covered, q.fault = True, True, ""
    q.scope = downstream(q)
    q.judges = []
    assert q.host.admit(q.b) == q.current
    q.judges.append("plan")

    def verify(req,root,patches):
        q.checks.append(req)
        first = req.candidate_revision == q.seed
        bad = ("H.A","H.G") if first else ()
        evidence = result(req,bad)
        if q.fault == "partial":
            return replace(evidence,test_result=replace(evidence.test_result,executed=()))
        if "H.A" in req.test_selection and "H.A" not in bad:
            pool.passed["A"] = req.candidate_revision
        return evidence

    def code(unit,stage,*args):
        q.calls.append((unit.id,stage))
        return WorkerPatch({unit.owns[0]:stage.encode()},"translate producer")

    def tests(unit,files,token,*,coverage):
        q.judges.append("coverage")
        q.reviews.append(coverage)
        return "Approved expected value translation only"

    def final(evidence,files,token):
        q.judges.append("final")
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
        q.s.reuse_coverage = lambda record:q.covered and record["unit"]=="G" and bool(q.reviews)
        q.s.consumer_failures = lambda proof:q.fault!="unrelated" and set(proof["failed"])=={"H.A","H.G"}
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


def test_registered_fourth_cycle(rig):
    q = rig
    assert q.run()["result"]["outcome"] == "awaiting_human_review"
    assert q.calls == [("A","green"),("A","refactor")]
    assert q.judges == ["plan","coverage","final"]
    assert not list(q.root.glob("w/**/unit-v4-G"))
    assert q.finals[0][1]["Runtime/G.txt"] == "small"
    req = q.finals[0][0].request
    assert set(req.test_selection)=={"H.A","H.G"} and req.full_suite
    q.reopen()
    assert q.run()["result"]["outcome"] == "awaiting_human_review"
    gate = q.s.review
    assert gate.decide("user",req,"accept",findings=(),component="behavior")["decision"]=="pending"
    gate.decide("user",req,"accept",findings=(),component="visual")
    assert q.run()["result"]["outcome"]=="pass"
    from shutil import copytree
    root = copytree(q.host.root, q.root / "checked")
    raw = api.instructions(root,"demo")
    raw["root"]["path"] = str(root)
    for task in raw["tasks"]:
        task["done"]=True
    f=root/"tasks.md"
    f.write_bytes(f.read_bytes().replace(b"[ ]",b"[x]"))
    report=target_verify(root,raw,q.book.root,"run1",q.ws.path,
                         revision_source=lambda: (q.host, q.b))
    assert report["approved_parent"]==req.candidate_revision
    assert len(q.calls)==2 and len(q.finals)==1


@pytest.mark.parametrize("fault",["unrelated","coverage","weakened","partial","revoked"])
def test_deny_before_work(rig,fault):
    q=rig
    q.fault=fault
    q.covered=fault!="coverage"
    q.allowed=fault!="revoked"
    if fault=="weakened":
        q.scope=replace(q.scope,replacements={"H":(("anything","translated"),)})
    with pytest.raises((ValueError, RuntimeError, PermissionError)):
        q.run()
    assert not q.calls


def test_pending_and_drift(rig):
    q=rig
    q.s.step("prepare","prep")
    q.s.step("red","base")
    assert q.s.tdd.state("G").stage != "complete" and ready_units(q.s.tdd)==("A",)
    q.reopen()
    q.s.step("code","write")
    p=q.ws.path/"Runtime/G.txt"
    p.write_bytes(b"foreign")
    git(q.ws.path,"commit","-am","foreign")
    p.write_bytes(b"small")
    git(q.ws.path,"commit","-am","rollback")
    with pytest.raises((ValueError, RuntimeError, PermissionError)):
        q.s.step("verify","check")
    assert len(q.calls)==1 and not q.finals
