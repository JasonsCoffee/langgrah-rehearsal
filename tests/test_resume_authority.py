import pytest
from test_authority_dispatch import calls, pay, policy
from test_ledger_admission import enroll


def shared(root, seen):
    model = calls(root, policy(root), seen)
    keys = ["provider/sub", "project/demo", "milestone/m", "feature/f", "contract/c"]
    model.budget.enroll(keys, {k: dict(input=90000, output=3000, calls=5)
                             for k in keys+["unit/A","unit/B","unit/C","request"]})
    return model


def test_replacement_is_explicit_and_single_use(tmp_path):
    from unity_coder.core.resume import replace_rejected
    seen = []
    m = shared(tmp_path, seen)
    pay(m, "prior")
    def request(key="fresh", text="code", approved=True):
        return replace_rejected(m, "prior", key, text, actor="owner", grant="permission",
            candidate="candidate", authorize=lambda g: approved and g["contract"] == "contract")
    with pytest.raises(ValueError):
        request()
    m.budget.reject_output("prior", "invalid")
    for args in [("prior",), ("fresh","changed"), ("fresh","code",False)]:
        with pytest.raises(ValueError):
            request(*args)
    assert len(seen) == 1
    assert request().text == "done"
    with pytest.raises(ValueError):
        request("another")
    assert len(seen) == 2 and m.budget.totals() == (10,4)


def test_hold_and_non_dispatch(tmp_path):
    from unity_coder.core.resume import replace_rejected
    seen = []
    m = shared(tmp_path, seen)
    b = m.budget
    b.reserve("unused","A",20,10,role="coder")
    b.reconcile("unused",0,0,outcome="not_sent")
    assert b.totals() == (0,0)
    b.reserve("lost","A",20,10,role="coder")
    b.uncertain("lost")
    with pytest.raises(ValueError):
        replace_rejected(m,"lost","other","code",actor="owner",grant="ok",
                         candidate="candidate",authorize=lambda _: True)
    # Isolated future policy example. Only synthetic arithmetic, never dispatch.
    simulated = {"lost": (20,10)}
    for _ in range(2):
        simulated.setdefault("other", (5,2))
    assert len(simulated) == 2 and sum(i for i,_ in simulated.values()) == 25
    assert b.totals() == (20,10)
    for _ in range(2):
        b.settle("lost",binding=b.request_binding("lost"),proof="receipt",actor="owner",
                 outcome="rejected",input_tokens=5,output_tokens=2,authorize=lambda _: True)
    assert not seen and b.totals() == (5,2)


def test_protected_replacement(tmp_path):
    from unity_coder.core.resume import replace_rejected
    seen = []
    m = shared(tmp_path, seen)
    m.budget.protect_final(100,2968,judge_calls=1)
    pay(m,"prior")
    m.budget.reject_output("prior","rejected")
    with pytest.raises(ValueError):
        replace_rejected(m,"prior","other","code",actor="owner",grant="ok",
                         candidate="candidate",authorize=lambda _: True)
    assert len(seen) == 1 and m.budget.totals() == (5,2)
