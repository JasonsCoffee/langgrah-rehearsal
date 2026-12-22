import pytest

from production_fixture import fixture


def test_local_and_split():
    from unity_coder.core.assignment_sizing import assess

    unit = fixture("journeys")["units"]["B"]
    policy = fixture("policy")
    sent = []
    local = assess(unit, policy)
    local.dispatch(lambda: sent.append("local"))
    unit["demand"]["input"] = 201
    unit["responsibilities"] = ["logic", "layout"]
    large = assess(unit, policy)
    assert "input" in large.limits and large.split == ("logic", "layout")
    assert large.requires_approval
    with pytest.raises(ValueError):
        large.dispatch(lambda: sent.append("large"))
    assert sent == ["local"]


@pytest.mark.parametrize("reason", ["truncated", "stalled"])
def test_bounded_repair(reason):
    from unity_coder.core.assignment_sizing import assess

    policy = fixture("policy")
    unit = fixture("journeys")["units"]["B"]
    calls = []
    for row in policy["workloads"]["stall"]:
        check = assess(unit, policy, history=calls)
        if check.limits:
            break
        check.dispatch(lambda: calls.append(dict(outcome=reason, candidate="safe", failure="x",
                                                input=row[0], output=row[1])))
    assert len(calls) == 2 and check.split and check.requires_approval
    assert check.candidate == "safe" and check.usage == (120, 70)
    assert policy == fixture("policy")
    with pytest.raises(ValueError):
        check.dispatch(lambda: calls.append({}))


@pytest.mark.parametrize("field", ["input", "output", "verification", "tools", "risk", "repair"])
def test_dimension(field):
    from unity_coder.core.assignment_sizing import assess

    unit = fixture("journeys")["units"]["A"]
    unit["demand"][field] = 999999
    assert field in assess(unit, fixture("policy")).limits
