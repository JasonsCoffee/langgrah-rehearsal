"""Review planner and final-capacity tests with real reservation locks."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import replace
import pytest

from test_authority_review import READER
from test_production_authority import policy, grant, material
from test_authority_dispatch import pay, calls
from unity_coder.core.budget import BudgetLedger, BudgetExhausted


def test_group_and_dispute():
    from unity_coder.core.review_policy import Question, plan, answers
    a=Question("A","rev","specialist","rights","normal")
    b=replace(a,key="B")
    assert plan([a,b])==[("A","B")]
    for field in ("candidate","gate","access","risk"):
        assert len(plan([a,replace(b,**{field:"other"})]))==2
    assert plan([replace(a,deterministic=True,mandatory=False)])==[]
    with pytest.raises(ValueError):
        plan([replace(a,ready=False)])
    for raw in ('{}','{"A":1,"A":2,"B":3}','{"A":1,"B":2,"C":3}'):
        with pytest.raises(ValueError):
            answers(raw,("A","B"))
    assert answers('{"A":1,"B":2}',("A","B"))=={"A":1,"B":2}
    with pytest.raises(ValueError):
        plan([replace(a,second=True)])
    assert len(plan([a,replace(b,second=True,reason="conflicting evidence")]))==2


def test_complete_packet_independence(tmp_path):
    from unity_coder.core.authority import Denied
    parts=tuple(material(k,k) for k in ("criteria","spec","evidence","candidate"))
    g=grant(role="judge",resource="model-judge",actor="reader",categories=[p.category for p in parts])
    seen=[]
    for i,change in enumerate((dict(read_only=False),dict(contributor_models=("MODEL-JUDGE",)),
                               dict(session="session-1"),dict(contributors=("reader",)),{})):
        root=tmp_path/str(i)
        gate=policy(root,g,reviewer=replace(READER,**change),inspect=lambda *_:parts)
        client=calls(root,gate,seen,role="judge")
        if change:
            with pytest.raises(Denied):
                pay(client,"denied",text="".join(p.text for p in parts))
            assert client.budget.totals()==(0,0)
        else:
            pay(client,"ok",text="".join(p.text for p in parts))
    assert len(seen)==1


def budget(root):
    b=BudgetLedger(root,"run",input_limit=100,output_limit=80,max_cycles=2,max_added_units=1)
    b.begin_cycle(1,"contract",{"A":("A",)})
    return b


def test_final_survives_races_and_reopen(tmp_path):
    b=budget(tmp_path)
    b.protect_final(60,50,judge_calls=2)
    def attempt(i):
        try:
            budget(tmp_path).reserve(str(i),"A",40,30,role="judge")
            return True
        except BudgetExhausted:
            return False
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sum(pool.map(attempt,[1,2]))==1
    assert b.totals()==(40,30)
    b.protect_final(60,50,judge_calls=2)
    key="final-review-v1-step6-final_verify"
    for _ in range(2):
        budget(tmp_path).reserve(key,None,60,50,role="judge")
    assert b.totals()==(100,80)
    b.reconcile(key,10,10)
    with pytest.raises(BudgetExhausted):
        budget(tmp_path).reserve("extra","A",1,1,role="judge")
    assert b.totals()==(50,40)


@pytest.mark.parametrize("role,i,o",[("judge",1,1),("coder",41,1),("coder",1,31)])
def test_final_capacity_blocks_each_limit(tmp_path,role,i,o):
    b=budget(tmp_path)
    b.protect_final(60,50,judge_calls=1)
    with pytest.raises(BudgetExhausted):
        budget(tmp_path).reserve("extra","A",i,o,role=role)
    assert b.totals()==(0,0)


def test_actual_grouped_transport(bundle):
    from test_contracts import load
    from test_model_coding_workers import Calls
    from test_review_shared_routing import VerificationRequest, VerificationResult
    from unity_coder.core.coding_workers import ModelCodingWorkers
    import json
    contract=load(bundle)
    units=tuple(u for u in contract.units if u.role=="impl")
    req=VerificationRequest("v","run1",1,contract.sha256,"candidate","p","c","e",("T",))
    evidence=VerificationResult(req,"tests","failed",tuple(u.id for u in units),failed_tests=("T",))
    judge=Calls("judge","reviewer",json.dumps({u.id:dict(defect_class="implementation",explanation="bad") for u in units}))
    workers=ModelCodingWorkers(contract,Calls("coder","author",""),judge)
    result=workers.judge_group(units,evidence,{contract.spec.path:"rule"},"group")
    assert set(result)==set(evidence.related_units) and len(judge.prompts)==1
    assert "rule" in judge.prompts[0][2] and "author notes" not in judge.prompts[0][2]


from test_contracts import bundle
