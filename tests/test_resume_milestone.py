import json
from test_contracts import bundle
from test_workspaces import workspace, git
from test_ledger_admission import ledger, enroll
from resume_worker import launch, prepare, CONTROL


def test_uninterrupted_control(bundle, workspace):
    root = prepare(bundle,workspace)
    before = git(workspace[1],"rev-parse","HEAD")
    assert launch(root)["outcome"] == CONTROL["outcome"]
    report = ledger(root,"run1").report()
    assert report["resources"]["calls"]["actual"] == CONTROL["sends"]
    assert report["resources"]["calls"]["protected"] == 1
    assert git(workspace[1],"rev-parse","HEAD") == before
    steps = json.loads((root/".agent/runs/run1/executor-v1.json").read_bytes())["steps"]
    assert [s["stage"] for s in steps] == CONTROL["stages"]
    assert sorted(p.name for p in root.glob("effect-*")) == sorted(
        "effect-"+n for n in CONTROL["effects"]+["git","verifier","send"])


def test_late_receipt_across_window(tmp_path):
    from unity_coder.core.ledger_report import simulate_successor
    b = enroll(tmp_path, ceilings={"feature/one":dict(input=500000,output=100000,calls=30)},
               limits={"feature/one":dict(input=300000,output=100000,calls=30)})
    for _ in range(2):
        for key,old in [("first",300000),("second",400000)]:
            b.extend(key,"input",old,old+100000,actor="owner",authorize=lambda _:True)
    b.protect_final(30000,10,judge_calls=2)
    b.reserve("bad","A",180000,30,role="coder")
    b.reconcile("bad",180000,25,outcome="rejected")
    b.reserve("live","A",40000,20,role="judge")
    b.reserve("lost","A",50000,20,role="coder")
    b.uncertain("lost")
    b.begin_cycle(2,"next",{"A":("A",)})
    view = b.report(forecast={"input":(150000,220000,250000)})
    row = view["resources"]["input"]
    assert (row["remaining"],row["percent"],row["shortfalls"]) == (230000,46,[0,20000,50000])
    assert view["provider_quota"] is view["cost_per_feature"] is None
    simulated = simulate_successor(view,previous=1,successor=2,reason="revised_spec",
                                   allocation=200000,parent_remaining=230000)
    assert simulated["available"] == 80000 and simulated["coder_ceiling"] == 50000
    for _ in range(2):
        b.settle("lost",binding=b.request_binding("lost"),proof="late",actor="owner",
                 outcome="accepted",input_tokens=10000,output_tokens=1,authorize=lambda _:True)
    after = b.report(accepted_features=1)
    assert after["cost_per_feature"]["input"] == 190000
    assert after["resources"]["input"]["remaining"] == 270000
    assert after["entries"][0]["outcome"] == "rejected"
    assert view["resources"]["input"]["unknown"] == 50000
