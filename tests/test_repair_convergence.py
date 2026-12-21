"""Multiple issues, dispositions and bounded follow-up."""
import pytest
from unity_coder.core.final_review import validate_verdict
from unity_coder.core.loop_control import Observation, RetryPolicy


def finding(reason):
    return dict(unit_id="A",defect_class="implementation",reason=reason)


def test_multiple_issues_and_advice():
    from unity_coder.core.review_policy import triage
    old=finding("old")
    new=finding("new")
    advice=dict(finding("prefer blue"),disposition="advisory")
    findings=[old,new,advice]
    validate_verdict(dict(summary="ok",tasks={"task":"checked"},findings=findings),{"task"},{"A"})
    blockers,notes,duplicates=triage(findings,[old])
    assert blockers==[new] and notes==[advice] and duplicates==[old]
    assert triage([dict(old,evidence="fresh")],[old])[0]
    with pytest.raises(ValueError):
        validate_verdict(dict(summary="ok",tasks={"task":"checked"},findings=[dict(old,disposition="skip")]),
                         {"task"},{"A"})


def test_dispute_routes_and_followup():
    from unity_coder.core.review_policy import escalation, followup
    assert escalation("technical")=="architect"
    for topic in ("creative","scope"):
        assert escalation(topic)=="human"
    assert set(followup(["a"],["b","a"],["c"],["d"]))==set("abcd")


def test_stall_and_regression_bounds():
    policy=RetryPolicy(max_attempts=5)
    def failure(*items):
        return policy.evaluate("A",Observation("tests",items))
    failure("one")
    assert failure("one","two").kind=="restore_retry"
    assert failure("one","two","three").kind=="restore_escalate"
    policy=RetryPolicy()
    failure("a")
    assert failure("a").kind=="escalate"
    policy=RetryPolicy(max_attempts=1)
    assert failure("a").kind=="escalate"
    assert policy.state("A").failed_attempts==1
