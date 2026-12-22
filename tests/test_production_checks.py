import pytest

from production_fixture import fixture


def rows():
    return [dict(id=c["id"], candidate="new", verdict="PASS", evidence="receipt-" + c["id"],
                 actor="owner" if c["level"] == 7 else "judge", manual=False)
            for c in fixture("checks")]


def trusted(row):
    return row["actor"] == ("owner" if row["id"].startswith("human-") else "judge")


def test_freeze():
    from unity_coder.core.production_checks import freeze, evaluate

    checks = fixture("checks")
    policy = fixture("policy")
    frozen = freeze(checks, policy)
    assert frozen == freeze(checks[::-1], policy)
    assert len(frozen.digest) == 64
    with pytest.raises(ValueError):
        freeze(checks[1:], policy)
    with pytest.raises(ValueError):
        freeze(checks, dict(policy, reviewer=policy["author"]))
    with pytest.raises(ValueError):
        freeze(checks, dict(policy, review_model=policy["model"]))
    checks[1]["threshold"] = 0
    assert freeze(checks, policy).digest != frozen.digest
    assert not evaluate(frozen, rows(), "new", trusted, expected="wrong").passed


@pytest.mark.parametrize("verdict", ["FAIL", "BLOCKED", "INCONCLUSIVE", "NOT_APPLICABLE", "unknown"])
def test_blocking(verdict):
    from unity_coder.core.production_checks import freeze, evaluate

    plan = freeze(fixture("checks"), fixture("policy"))
    evidence = rows()
    evidence[0]["verdict"] = verdict
    assert not evaluate(plan, evidence, "new", trusted, expected=plan.digest).passed


def test_authorized_exclusion_and_manual():
    from unity_coder.core.production_checks import freeze, evaluate

    checks = fixture("checks")
    checks[1]["exclude"] = "No structural output in this fixture"
    policy = fixture("policy")
    with pytest.raises(ValueError):
        freeze(checks, policy)
    plan = freeze(checks, dict(policy, exclusions={"structure": checks[1]["exclude"]}))
    records = rows()
    records[1]["verdict"] = "NOT_APPLICABLE"
    records[3]["verdict"] = "INCONCLUSIVE"
    manual = dict(records[3], manual=True, verdict="PASS", evidence="manual-review")
    result = evaluate(plan, records + [manual], "new", trusted, expected=plan.digest)
    assert result.passed and result.inconclusive == ("motion",)
    for bad in [dict(manual, actor="worker"), dict(manual, candidate="old")]:
        assert not evaluate(plan, records + [bad], "new", trusted, expected=plan.digest).passed
    records[3]["verdict"] = "FAIL"
    assert not evaluate(plan, records + [manual], "new", trusted, expected=plan.digest).passed


def test_repair_and_final():
    from unity_coder.core.production_checks import freeze, evaluate

    plan = freeze(fixture("checks"), fixture("policy"))

    def check(records, **opts):
        return evaluate(plan, records, "new", trusted, expected=plan.digest, **opts)

    assert check(rows()).passed
    targeted = check([rows()[2]], impacted={"behavior"})
    assert targeted.passed and not targeted.final
    assert not check([rows()[2]]).passed
    assert not check(rows()[:-1]).passed
    assert not check(rows(), placeholder=True).passed
    for bad in [dict(rows()[-1], candidate="old"), dict(rows()[-1], actor="worker"),
                dict(rows()[-1], evidence="")]:
        assert not check(rows()[:-1] + [bad]).passed
