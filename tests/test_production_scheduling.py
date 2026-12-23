from dataclasses import replace

import pytest

from scheduling_fixture import Host


def test_rank_and_replay(tmp_path):
    host = Host(tmp_path)
    host.free["slots"] = 1
    schedule = host.schedule()
    host.jobs["B"] = replace(host.jobs["B"], critical=True)
    host.jobs["C"] = replace(host.jobs["C"], blocker=True)
    for order in ("ABC", "CBA"):
        selected, held = schedule.choose(tuple(order), "green", "rev")
        assert selected == ("C",)
        assert "slots" in held["B"]
    host.denials["C"] = "owner must decide color"
    selected, held = schedule.choose(tuple("CBA"), "green", "rev")
    assert selected == ("B",) and "owner" in held["C"]
    host.jobs["B"] = replace(host.jobs["B"], critical=False)
    assert schedule.choose(("B", "A"), "green", "rev")[0] == ("A",)
    assert host.models == [] and not host.pool.used()


@pytest.mark.parametrize("reason", ["missing authority", "ownership changed", "lease lost"])
def test_denial_is_local(tmp_path, reason):
    host = Host(tmp_path)
    host.denials["A"] = reason
    selected, held = host.schedule().choose(("A", "B"), "green", "rev")
    assert selected == ("B",) and reason in held["A"]


def test_integrator_requires_exact_passes(tmp_path):
    host = Host(tmp_path)
    schedule = host.schedule()
    host.passed["A"] = "rev"
    for prior in (None, "old"):
        host.passed["B"] = prior
        selected, held = schedule.choose(("I", "C"), "green", "rev")
        assert selected == ("C",) and "B" in held["I"]
    host.passed["B"] = "rev"
    assert schedule.choose(("I",), "green", "rev")[0] == ("I",)
    assert not schedule.choose(("I",), "green", "changed")[0]

def test_compiled_plan_priorities(tmp_path):
    import json
    from production_fixture import approve, compiler, make
    from unity_coder.core.production_scheduling import plan_jobs
    from scheduling_fixture import WORK

    host, grants = compiler(tmp_path)
    bundle = make(host)
    approve(bundle, grants)
    contract = host.publish(bundle)
    plan = json.loads(bundle.plan)
    jobs = plan_jobs(plan, contract, lambda uid: WORK)
    assert set(jobs) == set(plan["units"])
    assert {k for k, j in jobs.items() if j.critical} == set(plan["critical"])
    assert set(jobs["G"].needs) == set(plan["units"]["G"]["needs"])
    plan["units"]["G"]["needs"] = {}
    with pytest.raises(ValueError):
        plan_jobs(plan, contract, lambda uid: WORK)
