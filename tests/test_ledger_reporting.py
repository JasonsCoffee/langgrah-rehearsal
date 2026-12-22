"""Independent totals and immutable reports."""
import pytest
from test_ledger_admission import enroll


def test_balance(tmp_path):
    b=enroll(tmp_path)
    b.protect_final(30000,100,judge_calls=3)
    b.reserve("done","A",180000,30,role="coder",stage="green",attempt=1)
    b.reconcile("done",180000,25)
    b.reserve("live","A",40000,20,role="judge")
    b.reserve("lost","A",50000,20,role="coder")
    b.uncertain("lost")
    def files():
        return {p:p.read_bytes() for p in tmp_path.rglob("*.json")}
    original=files()
    r=b.report(forecast={"input":(150000,220000,250000)})
    x=r["resources"]["input"]
    assert [x[k] for k in ("actual","active","unknown","remaining","percent","protected","spendable")]==[
        180000,40000,50000,230000,46,30000,200000]
    assert x["shortfalls"]==[0,20000,50000]
    assert r["provider_quota"] is None and r["cost_per_feature"] is None
    assert r["levels"]["provider/sub"]["input"]["remaining"]==230000
    assert r["metrics"]["cache"] is None and r["metrics"]["interventions"] is None
    assert files()==original


def test_breakdown(tmp_path):
    b=enroll(tmp_path)
    for i,outcome in enumerate(("rejected","retry","replacement"),1):
        b.reserve(str(i),"A",20,10,role="coder",binding="test",stage="green",attempt=i)
        b.settle(str(i),binding="test",outcome=outcome,actor="owner",proof="p"+str(i),
                 input_tokens=10,output_tokens=4,authorize=lambda _:True)
    r=b.report(accepted_features=1,provider_quota=72)
    assert r["cost_per_feature"]["input"]==30 and r["cost_per_feature"]["output"]==12
    assert r["provider_quota"]==72 and r["resources"]["calls"]["actual"]==3
    assert [e["outcome"] for e in r["entries"]]==["rejected","retry","replacement"]
    assert all(e["stage"]=="green" and e["attempt"]==i and e["feature"]=="feature/one"
               and e["unit"]=="A" and e["role"]=="coder" and e["contract"]=="rev"
               for i,e in enumerate(r["entries"],1))
    with pytest.raises(ValueError):
        b.report(forecast={"input":(10,1,3)})
