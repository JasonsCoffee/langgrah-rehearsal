"""Settlement is distinct from authorization to continue."""
import json
from pathlib import Path
import pytest
from test_ledger_admission import enroll, ledger
from test_ai_models import config, response
from unity_coder.core.ai_models import ModelClient, ModelError, load_ai_config
from unity_coder.core.model_calls import ModelCalls

DATA = json.loads(Path("tests/fixtures/execution_ledger/outcomes.json").read_bytes())


def test_late_receipt(tmp_path):
    b = enroll(tmp_path)
    b.reserve("op","A",100,40,role="coder",binding="original")
    b.uncertain("op")
    b.begin_cycle(2,"next",{"A":("A",),"B":("A","B")})
    b = ledger(tmp_path)
    assert b.unit_totals("B")== (100,40)
    with pytest.raises(ValueError):
        b.reserve("replacement","B",1,1,role="coder")
    for _ in range(2):
        b.settle("op", **DATA["late"], authorize=lambda _: True)
    assert b.unit_totals("B")==b.totals()==(11,3)
    assert b.report()["entries"][0]["version"]==1
    with pytest.raises(ValueError):
        b.settle("op", **dict(DATA["late"],input_tokens=12), authorize=lambda _: True)
    assert b.totals()==(11,3)
    with pytest.raises(ValueError):
        ledger(tmp_path).reserve("more","B",1,1,role="coder")


def test_proof_and_overrun(tmp_path):
    b = enroll(tmp_path)
    b.reserve("op","A",100,40,role="coder",binding="original")
    with pytest.raises(ValueError):
        b.settle("op",**DATA["absent"],authorize=lambda _:False)
    assert b.totals()==(100,40)
    b.settle("op",**DATA["absent"],authorize=lambda _:True)
    assert b.totals()==(0,0)
    b.reserve("bad","A",20,5,role="coder",binding="original")
    b.settle("bad",**DATA["rejected"],authorize=lambda _:True)
    assert b.totals()==(500001,9)
    with pytest.raises(ValueError):
        b.reserve("more","A",1,1,role="coder")


@pytest.mark.parametrize("failure",[False,True])
def test_transport(tmp_path,failure):
    b=enroll(tmp_path)
    seen=[]
    def send(*args):
        seen.append(1)
        if failure:
            raise OSError("interrupted")
        return response()
    calls=ModelCalls(ModelClient(load_ai_config(config(tmp_path)).coder,transport=send),b,"one")
    if failure:
        with pytest.raises(ModelError):
            calls.generate("first","A","prompt",max_output_tokens=64)
        assert b.report()["resources"]["output"]["unknown"]==64
        for op in ("first","new"):
            with pytest.raises((ModelError,ValueError)):
                calls.generate(op,"A","prompt",max_output_tokens=64)
    else:
        for _ in range(2):
            calls.generate("first","A","prompt",max_output_tokens=64)
        assert b.report()["resources"]["input"]["actual"]==8
    assert seen==[1]

def test_missing_dispatch_record_cannot_resend(tmp_path):
    seen=[]
    b=ledger(tmp_path)
    b.begin_cycle(1,"rev",{"A":("A",)})
    client=ModelClient(load_ai_config(config(tmp_path)).coder,transport=lambda *_: seen.append(1) or response())
    b.reserve("pending","A",client.reserve_input("prompt"),64,role="coder")
    try:
        ModelCalls(client,b,"one").generate("pending","A","prompt",max_output_tokens=64)
    except ValueError:
        pass
    assert seen==[] and b.totals()[1]==64
