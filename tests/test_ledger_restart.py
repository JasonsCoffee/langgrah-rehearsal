"""Real process death at ledger publication and dispatch boundaries."""
import json
from pathlib import Path
import subprocess
import sys
import pytest
from test_ledger_admission import enroll, ledger
from unity_coder.core.lifecycle import RunLease


CHILD = """
import sys,json,os
from pathlib import Path
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.lifecycle import RunLease
from unity_coder.core import execution_ledger as store
root=Path(sys.argv[1])
mode=sys.argv[2]
b=BudgetLedger(root,"one",input_limit=1000000,output_limit=200000,max_cycles=4,max_added_units=3)
lease=RunLease(root,"one","child")
if mode=="race":
    try:lease.acquire(owner_alive=lambda _:True)
    except ValueError:sys.exit(12)
    sys.exit(3)
lease.acquire(owner_alive=lambda _:False,reclaim_stale=True)
if mode=="resume":
    b.recover(lease)
    print(json.dumps(b.report(),sort_keys=True))
    lease.release()
    sys.exit(0)
write=store.atomic_write
def cut(root,path,data):
    if path==b.path: os._exit(23)
    return write(root,path,data)
if mode=="reserve":store.atomic_write=cut
b.reserve("op","A",60,5,role="coder",binding="request")
if mode=="grant":
    store.atomic_write=cut
    b.extend("more","input",100,120,actor="owner",authorize=lambda _:True)
if mode=="dispatch":b.dispatch("op")
if mode=="receipt":
    b.dispatch("op")
    store.atomic_write=cut
    b.reconcile("op",11,2)
if mode=="settled":b.reconcile("op",11,2)
os._exit(23)
"""


def child(path,mode,expected=0):
    result=subprocess.run([sys.executable,"-c",CHILD,str(path),mode],capture_output=True,text=True,timeout=45)
    assert result.returncode==expected, result.stderr
    return result.stdout


@pytest.mark.parametrize("mode", ["reserve","dispatch","receipt","settled","grant"])
def test_interrupt(tmp_path,mode):
    b=enroll(tmp_path,limits={"feature/one":dict(input=100,output=100,calls=5)},
             ceilings={"feature/one":dict(input=120,output=100,calls=5)})
    baseline=b.report()
    lease=RunLease(tmp_path,"one","parent")
    lease.acquire(owner_alive=lambda _:False)
    child(tmp_path,"race",12)
    lease.release()
    child(tmp_path,mode,23)
    first=json.loads(child(tmp_path,"resume"))
    assert first==json.loads(child(tmp_path,"resume"))
    assert len(first["entries"])==1 and not baseline["entries"]
    x=first["resources"]["input"]
    assert x["allowance"]==(120 if mode=="grant" else 100)
    if mode in ("receipt","settled"):
        assert (x["actual"],x["unknown"])==(11,0)
    else:
        assert (x["actual"],x["unknown"])==(0,60)
    assert b.totals()==((11,2) if mode in ("receipt","settled") else (60,5))


def test_compatibility(tmp_path):
    from unity_coder.core.execution_ledger import inspect_snapshot
    b=ledger(tmp_path)
    b.begin_cycle(1,"old",{"A":("A",)})
    b.reserve("unresolved","A",3,4)
    src=tmp_path/b.path
    original=src.read_bytes()
    for raw,expected in [(original,"legacy"),(b'{"version":900}',"unsupported"),(b"{","corrupt")]:
        target=tmp_path/"copy.json"
        target.write_bytes(raw)
        assert inspect_snapshot(target)==expected
        assert target.read_bytes()==raw
    assert src.read_bytes()==original
