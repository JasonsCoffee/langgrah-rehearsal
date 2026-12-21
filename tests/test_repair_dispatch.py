"""Real private worktrees, restarted worker and serialized transport observation."""
import json
from pathlib import Path
import subprocess
import sys
import pytest

from test_contracts import bundle, load, Rules
from test_workspaces import workspace, WorkspaceManager
from test_local_executor import local, run, Workers, ReviewGate, RunLifecycle, BudgetLedger, LocalExecutionServices
from test_repair_evidence import ORIGINAL
from test_model_coding_workers import Calls
from test_review_shared_routing import failure
from unity_coder.core.verification import VerificationResult
from unity_coder.core.evidence import Violation
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.model_calls import ModelCalls
from unity_coder.core.ai_models import ModelConfig, ModelClient
from unity_coder.core.local_executor import TestReviewRejected as Rejected


def restarted():
    raw, path, base = json.load(sys.stdin)
    root = Path(path)
    contract = load((raw, root))
    repo = root/"host/Assets/Game"
    manager = WorkspaceManager(repo, root/"external", contract, Rules(), run_id="run1", imported_roots=(repo.parent,))
    ledger = BudgetLedger(root/"state","run1",input_limit=100000,output_limit=20000,max_cycles=3,max_added_units=2)
    review = ReviewGate(RunLifecycle(ledger.root,"run1",contract_version=1,contract_sha256=contract.sha256),
                        authenticate_human=lambda _:None)
    def send(url,key,payload,timeout):
        context = json.loads(payload["messages"][0]["content"].split("\n",1)[1])
        (root/"request.json").write_text(json.dumps(context))
        answer = json.dumps({"files":{context["owns"][0]:"fixed"},"reason":"repair"})
        return dict(id="r",model="one",choices=[dict(message=dict(content=answer),finish_reason="stop")],
                    usage=dict(prompt_tokens=8,completion_tokens=2))
    model = ModelClient(ModelConfig("coder","openrouter","one","fake"),transport=send)
    workers = Workers()
    workers.code = ModelCodingWorkers(contract,ModelCalls(model,ledger,"run1"),
                                     Calls("judge","two",""),max_output_tokens=256).code
    service = LocalExecutionServices(manager,manager.reopen_integration(1,base),ledger,workers,
                                     lambda *_:None,review,preflight=lambda:None)
    service._code(("U1-state",),"green","resume")
    assert ledger.totals()==(8,2)


def test_compiler_actual_send_after_restart(local,bundle):
    executor,s,workers,_,_,_=local
    for step in ("prepare","red","code"):
        executor.advance(step)
    data = ORIGINAL["diagnostic"]
    # The original four fields reproduce the existing empty feedback before coordinates exist.
    diag = Violation(**{k:v for k,v in data.items() if k in Violation.__dataclass_fields__})
    s.verifier=lambda request,*_:VerificationResult(request,"compile","failed",("U1-state",),(diag,))
    executor.advance("verify")
    assert executor.stage()=="code"
    subprocess.run([sys.executable,__file__],input=json.dumps([bundle[0],str(bundle[1]),s.integration.base_revision]),
                   text=True,check=True,timeout=90)
    context=json.loads((bundle[1]/"request.json").read_bytes())
    feedback=json.loads(context["feedback"])
    assert "findings" in feedback, feedback
    item,=feedback["findings"]
    assert item["observed"]==data and item["excerpt"]=="implemented"
    assert item["recheck"]=="recompile" and item["candidate"]==s.state["verification"]["request"]["candidate_revision"]
    assert item["scope"]==context["owns"] and item["id"] and item["reproduce"]
    assert "Repair the owned behavior" not in context["feedback"]


def test_shared_mixed_and_unavailable(local):
    executor,s,w,*_=local
    evidence=failure(s)
    w.judge=lambda u,*_:("contract" if u.id=="U1-state" else "implementation","classify")
    s._failed(evidence,"verify","mixed")
    item=s.state["finding_history"][0]
    assert item["classes"]=={"U1-state":"contract","U2-system":"implementation"}
    assert item["evidence"] and item["requirement"]


def test_operational_preserves_attempts(local):
    executor,s,*_=local
    result=s._failed(VerificationResult(failure(s).request,"compile","operational"),"verify","op")
    assert result.result["outcome"]=="operational" and not s.retry.state("U1-state").failed_attempts


def test_test_author_only(local):
    executor,s,w,*_=local
    w.review_tests=lambda *_: (_ for _ in ()).throw(Rejected("setup only"))
    executor.advance("prepare")
    assert s.state["preparation_feedback"]=={"U0-tests":"setup only"}
    assert set(s.state["finding_history"][0]["classes"])=={"U0-tests"}


@pytest.mark.parametrize("origin",["human","final"])
def test_review_feedback_source(local,origin):
    executor,s,w,_,_,gate=local
    if origin=="final":
        original=w.final_review
        def review(*args):
            result=original(*args)
            result["verdict"]["findings"]=[dict(unit_id="U1-state",defect_class="implementation",reason="lost value")]
            return result
        w.final_review=review
        for stage in ("prepare","red","code","verify","refactor","final_verify"):
            executor.advance(stage)
    else:
        assert run(executor)["outcome"]=="awaiting_human_review"
        from unity_coder.core.local_executor import _verification
        gate.decide("credential",_verification(s.state["verification"]).request,
                    "implementation",findings=("lost value",))
        executor.resume_review()
        executor.advance("repair")
    item=s.state["finding_history"][-1]
    assert item["gate"]==origin and item["recheck"] and "lost value" in str(item["observed"])
    if origin=="final":
        assert set(item["classes"])=={"U1-state"}


if __name__=="__main__":
    restarted()
