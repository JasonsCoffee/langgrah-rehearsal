"""Real shared ledger files. Host callbacks represent authenticated external receipts."""
from concurrent.futures import ProcessPoolExecutor
import multiprocessing
import time
import pytest

from test_successor_capacity import SCOPES, book, held
from unity_coder.core import execution_ledger as ledger

FINAL = "final-review-v3-step6-final_verify"


def prepare(root):
    caps = {k:dict(input=2400000, output=600000, calls=15) for k in SCOPES+["unit/A"]}
    def open_book(name, count):
        b = book(root,name)
        for i in range(1,count+1):
            b.begin_cycle(i,str(i)*64,{"A":("A",)})
        b.enroll(SCOPES,dict(caps,request=dict(input=200000,output=50000,calls=1)))
        return b
    old = open_book("prior",3)
    old.protect_final(200000,50000,judge_calls=7)
    for i in range(13):
        op = str(i) if i<12 else FINAL
        old.reserve(op,"A" if i<12 else None,200000,50000,role="coder" if i<6 else "judge")
        old.dispatch(op)
        old.reconcile(op,11000 if i<12 else 18632,1300 if i<12 else 1584,outcome="accepted")
    new = open_book("next",4)
    proof = dict(source="prior",contract="3"*64,candidate="a"*40,operation=FINAL,
                 actual=[18632,1584],binding=old._read()["calls"][FINAL]["binding"],
                 verification="a"*64,review="b"*64,revision="c"*64,provider="d"*64,
                 execution="contract",playable="request_changes",actor="owner",
                 outcome="passed",independent=True,accepted=False,cancelled=False)
    new.settled_review = lambda source:dict(proof)
    return old,new,proof


def preview(b):
    return b.preview_successor(key="revision",actor="owner",expires=int(time.time())+600,
                               sources=["prior"],coder=8,judge=10,input_tokens=200000,output_tokens=50000)


def commit(b,plan):
    with held(b) as lease:
        b.reconcile_successor(plan,lease,authorize=lambda p:p==plan)


def reopen(root):
    b = book(root)
    with held(b) as lease:
        b.recover(lease)
    return b.report()["resources"]


@pytest.mark.parametrize("cut",[False,True])
def test_after_review(tmp_path,monkeypatch,cut):
    old,b,proof = prepare(tmp_path)
    previous = (tmp_path/old.path).read_bytes()
    plan = preview(b)
    if cut:
        write = ledger.atomic_write
        def interrupt(root,path,raw):
            if path==b.path:
                raise OSError("cut")
            write(root,path,raw)
        with monkeypatch.context() as m:
            m.setattr(ledger,"atomic_write",interrupt)
            with pytest.raises(OSError,match="cut"):
                commit(b,plan)
    else:
        commit(b,plan)
    for _ in range(2):
        with ProcessPoolExecutor(1,mp_context=multiprocessing.get_context("spawn")) as pool:
            rows = pool.submit(reopen,tmp_path).result()
        for k,n,free in [("calls",13,4),("input",150632,2049368),("output",17184,532816)]:
            assert (rows[k]["actual"],rows[k]["spendable"]) == (n,free)
    commit(b,plan)
    assert (tmp_path/old.path).read_bytes()==previous
    assert b.report()["roles"]["judge"]["protected"]==1
    with pytest.raises(ValueError):
        old.reserve("again","A",10,10,role="coder")
    with pytest.raises(ValueError):
        commit(b,dict(plan,judge=11))


@pytest.mark.parametrize("bad",[dict(actual=[1,2]),dict(operation="unrelated"),dict(accepted=True),
    dict(independent=False),dict(playable="accept"),dict(execution="pending"),dict(cancelled=True),
    dict(review=""),dict(outcome="unknown"),dict(binding=""),dict(actor="worker"),dict(contract="0"*64)])
def test_revalidate(tmp_path,bad):
    old,b,proof=prepare(tmp_path)
    snap=(tmp_path/ledger.PATH).read_bytes()
    plan=preview(b)
    proof.update(bad)
    with pytest.raises(ValueError):
        preview(b)
    with pytest.raises(ValueError):
        commit(b,plan)
    assert (tmp_path/ledger.PATH).read_bytes()==snap


def test_missing_or_competing(tmp_path):
    _,b,_=prepare(tmp_path)
    plan=preview(b)
    b.settled_review=None
    with pytest.raises(ValueError):
        commit(b,plan)
    with pytest.raises(ValueError):
        preview(b)
