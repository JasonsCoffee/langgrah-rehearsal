"""Cross-process admission and conservation against real private files."""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import pytest
from unity_coder.core.budget import BudgetLedger


def ledger(root, run="one"):
    return BudgetLedger(root, run, input_limit=1000000, output_limit=200000, max_cycles=4, max_added_units=3)


def enroll(root, run="one", **options):
    b = ledger(root, run)
    b.begin_cycle(1, "rev", {"A": ("A",)})
    path = ["provider/sub", "project/demo", "milestone/m", "feature/"+run, "contract/"+run]
    limits = {k: dict(input=500000, output=100000, calls=30) for k in path+["unit/A", "request"]}
    limits.update(options.pop("limits", {}))
    b.enroll(path, limits, **options)
    return b


def claim(root, run, barrier, transfer=False):
    b = ledger(root, run)
    barrier.wait(timeout=40)
    try:
        if transfer:
            b.transfer("move", "two", "input", 70, actor="owner", authorize=lambda _: True)
        else:
            b.reserve("work", "A", 70, 1, role="coder")
        return True
    except ValueError:
        return False


@pytest.mark.parametrize("transfer", [False, True])
def test_one_winner(tmp_path, transfer):
    cap = dict(input=100, output=100, calls=5)
    a = enroll(tmp_path, limits={"feature/one" if transfer else "provider/sub": cap})
    b = enroll(tmp_path, "two", limits={"feature/two" if transfer else "provider/sub": cap},
               ceilings={"feature/two": dict(cap, input=200)} if transfer else {})
    ctx = multiprocessing.get_context("spawn")
    with ctx.Manager() as manager, ProcessPoolExecutor(2, mp_context=ctx) as pool:
        barrier = manager.Barrier(2)
        first = pool.submit(claim, tmp_path, "one", barrier)
        second = pool.submit(claim, tmp_path, "one" if transfer else "two", barrier, transfer)
        assert sum((first.result(), second.result())) == 1
    if transfer:
        assert sum(budget.report()["resources"]["input"]["allowance"] for budget in (a,b)) == 200
        assert a.report()["resources"]["input"]["remaining"] == 30
    else:
        assert sorted((a.totals(), b.totals())) == [(0,0), (70,1)]


@pytest.mark.parametrize("scope", ["provider/sub","project/demo","milestone/m","feature/one",
                                   "contract/one","unit/A","request"])
def test_each_limit_and_identity(tmp_path, scope):
    b = enroll(tmp_path, limits={scope:dict(input=60,output=50,calls=1)})
    with pytest.raises(ValueError):
        b.reserve("x","A",61,1,role="coder")
    for _ in range(2):
        b.reserve("x","A",60,1,role="coder",binding="route-input")
    with pytest.raises(ValueError):
        b.reserve("x","A",60,1,role="coder",binding="changed")
    assert b.totals() == (60,1)


def test_shared_final_protection_and_transfers(tmp_path):
    cap = dict(input=100,output=80,calls=2)
    a = enroll(tmp_path, limits={"project/demo":cap,"feature/one":cap})
    other = enroll(tmp_path,"two",limits={"project/demo":cap,"feature/two":dict(cap,input=50)},
                   ceilings={"feature/two":cap})
    a.protect_final(60,50,judge_calls=2)
    for i,o in [(41,1),(1,31)]:
        with pytest.raises(ValueError):
            other.reserve("excess","A",i,o,role="coder")
    a.reserve("a","A",20,10,role="coder")
    for resource,amount in [("input",21),("input:output",1)]:
        with pytest.raises(ValueError):
            a.transfer("bad","two",resource,amount,actor="owner",authorize=lambda _: True)
    for _ in range(2):
        a.transfer("ok","two","input",20,actor="owner",authorize=lambda _: True)
    assert other.report()["resources"]["input"]["allowance"] == 70
    with pytest.raises(ValueError):
        other.reserve("extra","A",1,1,role="coder")
    for _ in range(2):
        a.reserve("final-review-v1-step6-final_verify",None,60,50,role="judge")
    assert a.totals()==(80,60)
