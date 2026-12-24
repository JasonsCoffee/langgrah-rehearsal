"""Frozen revision impact, decision and geometric controls."""
import json
from pathlib import Path

import pytest


def test_impact_without_redispatch():
    from unity_coder.core.playable_review import route
    graph = {k: [] for k in "ABCDEFGH"}
    graph.update(G=["D","F"], H=["G"], E=["B"], F=["B"])
    plan = route(graph, {"D"}, {"G"}, {"H"})
    assert plan == {**dict.fromkeys("ABCEF", "preserve"), "D":"revise", "G":"integrate", "H":"verify"}
    assert {k for k,v in route(graph, {"B"}, {"G"}, {"H"}).items()
            if v != "preserve"} == set("BEFGH")
    with pytest.raises(ValueError):
        route(graph | {"D":["missing"]}, {"D"}, {"G"}, {"H"})


def test_fixed_feet_and_height():
    from unity_coder.core.playable_review import framing
    cfg = json.loads((Path(__file__).parent/"fixtures/playable_review.json").read_bytes())
    before = dict(height=400, left=[100,500], right=[170,500], contact=[0,0], margin=50)
    after = dict(before, height=424, margin=26)
    assert not framing(cfg, before, after)
    for mutation in (dict(height=400),dict(height=440),dict(left=[103,500]),dict(right=[170,497]),
                     dict(contact=[-.03,0]),dict(margin=7),dict(height=float("nan"))):
        assert framing(cfg, before, after | mutation)


def test_decisions_are_scoped(tmp_path):
    from unity_coder.core.playable_review import Decisions
    state = dict(run="demo", revision="rev", candidate="one", evidence="a", policy="p", reference="r")
    permissions = {"behavior","visual","request_changes","reject"}
    book = Decisions(tmp_path, lambda: state.copy(), lambda action: "owner" if action in permissions else None)
    old = state.copy()
    def act(name, op, note="", ready=True):
        return book.record(old, name, op, note, ready)
    for action in ("transfer","merge","push","release","accept","defer"):
        with pytest.raises(ValueError):
            act(action, "bad", "minor")
    with pytest.raises(ValueError):
        act("behavior", "green", ready=False)
    permissions.add("defer")
    with pytest.raises(ValueError):
        act("defer", "no-note")
    act("defer", "minor", "optional lighting")
    act("behavior","first")
    assert not book.complete(old)
    assert act("visual","second") == act("visual","second")
    assert len(book.history()) == 3 and book.complete(old)
    with pytest.raises(ValueError):
        act("behavior","second")
    for key in old:
        state[key] = "changed"
        assert not book.complete(old) and not book.complete(state)
        with pytest.raises(ValueError):
            act("visual","stale")
        state[key] = old[key]
    act("request_changes", "revise", "increase size and keep feet fixed")
    assert not book.complete(old)
    with pytest.raises(ValueError):
        act("visual", "again")
    state["candidate"] = "two"
    old = state.copy()
    act("reject","stop","wrong direction")
    with pytest.raises(ValueError):
        act("behavior", "late")
    assert len(book.history()) == 5
