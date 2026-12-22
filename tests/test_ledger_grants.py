"""Only explicit grants change current capacity."""
import pytest
from test_ledger_admission import enroll, ledger
from test_coder_extension import stopped
from unity_coder.core.coder_extension import extend_coder, reconnect_coder


def test_extensions(tmp_path):
    cap=dict(input=100,output=80,calls=2)
    b=enroll(tmp_path, limits={"feature/one":cap,"project/demo":dict(cap,input=140)},
             ceilings={"feature/one":dict(cap,input=180)})
    b.reserve("a","A",20,5,role="coder")
    b.uncertain("a")
    def amend(key,old,new,approved=True):
        ledger(tmp_path).extend(key,"input",old,new,actor="owner",authorize=lambda _:approved)
    with pytest.raises(ValueError):
        amend("first",100,110,False)
    for key,old,new in [("first",100,110),("second",110,130),("second",110,130),("first",100,110)]:
        amend(key,old,new)
    for key,old,new in [("first",100,115),("fork",100,120),("above",130,150)]:
        with pytest.raises(ValueError):
            amend(key,old,new)
    b.begin_cycle(2,"next",{"A":("A",),"B":("A","B")})
    view=b.report()["resources"]["input"]
    assert (view["allowance"],view["remaining"],view["unknown"])==(130,110,20)
    assert b.unit_totals("B")== (20,5)
    with pytest.raises(ValueError):
        b.reserve("big","B",1,50001,role="coder")


def test_renewal_only_in_simulation(tmp_path):
    b=enroll(tmp_path)
    b.reserve("op","A",10,1,role="coder")
    b.reconcile("op",8,1)
    b.reserve("hold","A",4,1,role="coder")
    b.uncertain("hold")
    b.begin_cycle(2,"successor",{"A":("A",)})
    before=b.report()
    assert before["resources"]["input"]["remaining"]==499988
    from unity_coder.core.ledger_report import simulate_successor
    for _ in range(2):
        window=simulate_successor(before,previous=1,successor=2,reason="revised_spec",
                                  allocation=100,parent_remaining=120)
        assert window==dict(window=2,available=96,cumulative=8,unknown=4,coder_ceiling=50000)
    for version,reason,amount in [(2,"exhausted",100),(3,"revised_spec",100),(2,"revised_spec",121)]:
        with pytest.raises(ValueError):
            simulate_successor(before,previous=1,successor=version,reason=reason,
                               allocation=amount,parent_remaining=120)
    assert b.report()==before


def test_preserve_approved_coder_extension(stopped):
    client,root,result=stopped
    approved=lambda grant: grant["authorization_ref"]=="owner"
    for _ in range(2):
        extend_coder(client,result,new_limit=2,authorization_ref="owner",authorize=approved)
    assert reconnect_coder(client,"sample",authorize=approved).max_calls==2
    with pytest.raises(ValueError):
        extend_coder(client,result,new_limit=3,authorization_ref="owner",authorize=approved)
