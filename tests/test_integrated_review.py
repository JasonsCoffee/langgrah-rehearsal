"""Independent quality, usage and scoped decision controls."""
import pytest

from test_integrated_comparison import profile


def test_mandatory_failure_overrides_higher_rank():
    from unity_coder.core.integrated_review import assess
    rubric = profile()["rubric"]
    scores = {k: 5 for k in rubric["weights"]}
    high = assess(rubric, scores, ["face"])
    low = assess(rubric, {k: 3 for k in scores}, [])
    assert high["score"] > low["score"]
    assert not high["eligible"] and low["eligible"]
    for bad in ({}, dict(scores, readability=6), dict(scores, motionClarity=float("nan"))):
        with pytest.raises(ValueError):
            assess(rubric, bad, [])


@pytest.mark.parametrize("field", ["reviewer", "session", "model", "authorized", "read_only", "evidence"])
def test_review_access(field):
    from unity_coder.core.integrated_review import admit
    info = dict(reviewer="judge", session="independent", model="second", authorized=True,
                read_only=True, evidence="original")
    contributors = [("author", "first", "writer")]
    assert admit(info, contributors, "original") is True
    info[field] = dict(reviewer="author", session="first", model="writer", authorized=False,
                       read_only=False, evidence="stale")[field]
    assert admit(info, contributors, "original") is False


def test_counts_preserve_unknowns_and_failed_costs():
    from unity_coder.core.integrated_review import metrics
    a = dict(requirement="readable", revision="rev", unit="ui", evidence="crop",
             disposition="upheld", actionable=True)
    b = dict(a, evidence="other", disposition="disputed", actionable=False)
    findings = [a, dict(a), b]
    attempts = [dict(outcome="failed", tokens=7), dict(outcome="complete", tokens=13)]
    m = metrics(findings, attempts)
    assert m["duplicates"] == [1, 3]
    for field in ("upheld", "disputed", "actionable"):
        assert m[field] == [1, 2]
    assert m["calls"] == 2 and m["tokens"] == 20 and m["escaped"] is None
    assert metrics([], [dict(outcome="unknown", tokens=None)])["tokens"] is None
    assert metrics([], [])["actionable"] is None
    assert metrics([], attempts, window="day1", escaped=1, known=4)["escaped"] == [1, 4]


def test_human_scope():
    from unity_coder.core.integrated_review import accepted
    scope = dict(candidate="fixed", evidence="proof", owner="human", grant="decide",
                 rubric="v1", eligible=True)
    votes = {k: dict(scope, approved=True, kind=k, id=k+"1") for k in ("behavior", "visual")}
    assert accepted(scope, votes, "complete")
    for field in scope:
        assert not accepted(scope, votes | {"visual": dict(votes["visual"], **{field: "other"})}, "complete")
    assert not accepted(scope, votes, "release")
    assert not accepted(scope, {"visual": votes["visual"]}, "complete")
    assert not accepted(scope, votes | {"visual": dict(votes["visual"], id="behavior1")}, "complete")
    pending = dict(scope, eligible=False)
    assert not accepted(pending, {k: v | pending for k, v in votes.items()}, "complete")


def test_windows_and_advice():
    from unity_coder.core.integrated_review import metrics
    item = dict(requirement="a", revision="rev", unit="ui", evidence="crop",
                disposition="pending", actionable=None)
    m = metrics([item, dict(item, evidence="detail", disposition="advisory")],
                [dict(tokens=None, elapsed=4, outcome="failed")])
    assert m["pending"] == m["advisory"] == 1
    assert m["elapsed"] == 4 and m["upheld"] is None
    assert metrics([], [], escaped=1, known=2)["escaped"] is None
    assert metrics([], [], window="a", escaped=0, known=0)["escaped"] is None
    with pytest.raises(ValueError):
        metrics([], [], window="a", escaped=2, known=1)
