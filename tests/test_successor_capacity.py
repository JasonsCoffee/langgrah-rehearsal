"""Exclusive replacement under an existing shared spending history."""
import json
import time
from contextlib import contextmanager

import pytest

from unity_coder.core.budget import BudgetLedger
from unity_coder.core.execution_ledger import PATH
from unity_coder.core.lifecycle import RunLease

SCOPES = ["provider/sub", "project/demo", "milestone/m", "feature/f", "contract/base"]
OLD = ["first", "second", "third"]
FINAL = "final-review-v2-step6-final_verify"


def book(root, name="next"):
    return BudgetLedger(root, name, input_limit=2400000, output_limit=600000,
                        max_cycles=4, max_added_units=1)


def enroll(root, name, scopes=SCOPES):
    b = book(root, name)
    b.begin_cycle(1, "base", {"A": ("A",)})
    if name == "next":
        b.begin_cycle(2, "revision", {"A": ("A",)})
    caps = {k: dict(input=2400000, output=600000, calls=12) for k in scopes + ["unit/A"]}
    b.enroll(scopes, dict(caps, request=dict(input=200000, output=50000, calls=1)))
    return b


def history(root):
    for i, name in enumerate(OLD):
        b = enroll(root, name)
        b.protect_final(200000, 50000, judge_calls=6)
        for j in range([2, 2, 4][i]):
            op = str(j)
            b.reserve(op, "A", 20000, 2000, role=("coder", "judge")[j % 2])
            b.dispatch(op)
            b.reconcile(op, 13290 if j == 3 else 11000, 1457 if j == 3 else 1000,
                        outcome="rejected" if j == 3 else "accepted")
    return enroll(root, "next")


def preview(b, **changes):
    args = dict(key="move", sources=OLD, actor="owner", expires=int(time.time()) + 600,
                coder=8, judge=7, input_tokens=200000, output_tokens=50000)
    return b.preview_successor(**(args | changes))


@contextmanager
def held(b):
    lease = RunLease(b.root, b.run, "test")
    lease.acquire(owner_alive=lambda _: True)
    try:
        yield lease
    finally:
        lease.release()


def commit(b, plan, allowed=True):
    with held(b) as lease:
        return b.reconcile_successor(plan, lease, authorize=lambda p: allowed and p == plan)


def test_reproduce(tmp_path):
    b = history(tmp_path)
    rows = b.report()["resources"]
    assert [rows[r]["actual"] for r in ("input", "output", "calls")] == [90290, 8457, 8]
    assert rows["calls"]["spendable"] == 1
    b.protect_final(200000, 50000, judge_calls=3)
    assert b.report()["resources"]["calls"]["spendable"] == 0
    with pytest.raises(ValueError):
        b.extend("ordinary", "calls", 12, 15, actor="owner", authorize=lambda _: True)


def test_handoff(tmp_path):
    b = history(tmp_path)
    before = b.report()["entries"]
    plan = preview(b)
    commit(b, plan)
    view = book(tmp_path).report()
    assert view["entries"] == before
    assert view["handoffs"][-1]["key"] == "move"
    assert view["roles"]["coder"]["remaining"] == 4
    assert view["roles"]["judge"]["spendable"] == 2
    for key in SCOPES:
        rows = view["levels"][key]
        assert [rows["calls"][k] for k in ("allowance", "ceiling", "remaining", "spendable")] == [15,15,7,6]
        assert [rows[k]["protected"] for k in ("input", "output", "calls")] == [200000,50000,1]
        assert [rows[k]["ceiling"] for k in ("input", "output")] == [2400000,600000]
    assert book(tmp_path, "first").report()["entries"] == before
    with pytest.raises(ValueError):
        b.reserve("bad", "A", 1, 50001, role="coder")
    with pytest.raises(ValueError):
        b.reserve("unknown", "A", 1, 1, role="other")
    for j in range(4):
        b.reserve(str(j), "A", 1, 1, role="coder")
    with pytest.raises(ValueError):
        b.reserve("extra", "A", 1, 1, role="coder")
    for j in range(2):
        b.reserve("j"+str(j), "A", 1, 1, role="judge")
    with pytest.raises(ValueError):
        b.reserve("extra", "A", 1, 1, role="judge")
    b.reserve(FINAL, None, 200000, 50000, role="judge")
    b.dispatch(FINAL)
    assert b.report()["resources"]["calls"]["protected"] == 0
    with pytest.raises(ValueError):
        b.reserve("final-review-v2-step7-final_verify", None, 1, 1, role="judge")


@pytest.mark.parametrize("fault", ["deny","expired","stale","changed","active","unknown",
                                   "converted","missing","sibling","weak","wrong","duplicate"])
def test_refuse(tmp_path, fault):
    b = history(tmp_path)
    src = book(tmp_path, "first")
    plan = preview(b)
    if fault in ("stale", "active", "unknown"):
        src.reserve("new", "A", 1, 1, role="coder")
        if fault == "unknown":
            src.uncertain("new")
        if fault == "stale":
            src.reconcile("new", 0, 0, outcome="not_sent")
    if fault == "converted":
        src.reserve("final-review-v1-step4-final_verify", None, 1, 1, role="judge")
        src.reconcile("final-review-v1-step4-final_verify", 1, 1)
    if fault == "sibling":
        enroll(tmp_path, "peer", SCOPES[:3]+["feature/g","contract/g"])
    if fault == "changed":
        plan["coder"] = 9
    variations = {"expired":dict(expires=1), "missing":dict(sources=OLD[:2]),
                  "weak":dict(output_tokens=10), "wrong":dict(sources=["other"]),
                  "duplicate":dict(sources=OLD+OLD)}
    path = tmp_path / PATH
    raw = path.read_bytes()
    with pytest.raises(ValueError):
        if fault not in ("deny", "stale", "changed"):
            plan = preview(b, **variations.get(fault, {}))
        commit(b, plan, fault != "deny")
    assert path.read_bytes() == raw
