"""D4 regression checks for assignment history and approved offline dispatch."""
from copy import deepcopy

import pytest

from production_fixture import approve, compiler, fixture, make, specialist
from unity_coder.core.assignment_sizing import assess
from unity_coder.core.specialists import Registry


def attempt(label, outcome="stalled", candidate="safe"):
    return dict(outcome=outcome, candidate=candidate, failure=label, input=12, output=8)


@pytest.mark.parametrize("second", ["x", "y"])
def test_label_does_not_reset_stall(second):
    policy = fixture("policy")
    unit = fixture("journeys")["units"]["B"]
    history = [attempt("x"), attempt(second)]
    original = deepcopy(history)
    result = assess(unit, policy, history=history)
    sent = []
    with pytest.raises(ValueError, match="no-progress"):
        result.dispatch(lambda: sent.append("B"))
    assert sent == []
    assert result.limits == ("no-progress",)
    assert result.candidate == "safe" and result.usage == (24, 16)
    assert len(set(result.split)) >= 2
    assert all(unit["responsibilities"][0] in step for step in result.split)
    assert policy == fixture("policy") and history == original


def test_mixed_window_preserves_older_charges():
    policy = dict(fixture("policy"), attempts=3)
    unit = fixture("journeys")["units"]["B"]
    history = [attempt("old", candidate="prior"), attempt("x", "failed"),
               attempt("y", "truncated"), attempt("z")]
    assert not assess(unit, policy, history=history[:-1]).limits
    result = assess(unit, policy, history=history)
    assert result.limits == ("no-progress",)
    assert result.candidate == "safe" and result.usage == (48, 32)


@pytest.mark.parametrize("outcome, blocked", [("truncated", True), ("stalled", False)])
def test_candidate_change_preserves_truncation_guard(outcome, blocked):
    history = [attempt("x", outcome, "prior"), attempt("y", outcome)]
    result = assess(fixture("journeys")["units"]["B"], fixture("policy"), history=history)
    assert result.limits == (("no-progress",) if blocked else ())
    assert result.usage == (24, 16)


@pytest.mark.parametrize("labels", ["x", "xx", "xy"])
def test_history_after_publication(tmp_path, labels):
    host, grants = compiler(tmp_path)
    calls = []
    observed = []
    worker = specialist("worker")

    def record(job):
        calls.append(job["task"])
        return worker.handler(job)

    host.registry = Registry([specialist("planner"), specialist("worker", handler=record),
                              specialist("verifier")])
    bundle = make(host)
    approve(bundle, grants)
    host.publish(bundle)
    host.policy["attempt_history"] = {"B": [attempt(label) for label in labels]}
    before = deepcopy(host.policy)

    def dispatch():
        host.dispatch(bundle, lambda key, receipt: observed.append(key))

    task = fixture("journeys")["units"]["B"]["task"]
    if len(labels) == 1:
        dispatch()
        assert calls.count(task) == observed.count("B") == 1
    else:
        with pytest.raises(ValueError, match="no-progress"):
            dispatch()
        assert task not in calls and "B" not in observed
    assert host.policy == before
