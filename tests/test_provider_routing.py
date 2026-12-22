from dataclasses import replace
import pytest
from test_authority_dispatch import URL, pay
from test_resume_authority import shared


def route(**changes):
    from unity_coder.core.provider_routing import Route
    return replace(Route("coder","model-coder",URL,"code",1,80,"subscription",
                         quota_source="provider", hard_cap=True), **changes)


def test_preference_and_escalation():
    from unity_coder.core.provider_routing import select
    normal = route()
    expert = route(model="expert", rank=2)
    assert select([expert,normal], "code", tool_ready=True) is None
    assert select([expert,normal], "code") == normal
    assert select([replace(normal,quota=0),route(model="alternate")],"code").model == "alternate"
    with pytest.raises(ValueError):
        select([expert],"code")
    assert select([expert,normal],"code",minimum=2,reason="independent risk review") == expert
    with pytest.raises(ValueError):
        select([route(role="judge")],"code",role="judge",coder="model-coder")


@pytest.mark.parametrize("bad", [dict(quota=0),dict(quota=None),dict(approved=False),
    dict(quota_source=""), dict(overage=True),dict(plan="local"),dict(plan="credit"),
    dict(capability="other"),dict(hard_cap=False)])
def test_ineligible(bad):
    from unity_coder.core.provider_routing import select
    with pytest.raises(ValueError):
        select([route(**bad)],"code")


def test_recheck_at_send(tmp_path):
    from unity_coder.core.provider_routing import bind_route
    seen = []
    client = shared(tmp_path, seen)
    chosen = route(hard_cap=False, dispatch_consent=True)
    current = [chosen]
    bind_route(client, chosen, lambda: current[0], reason="standard code")
    pay(client, "eligible")
    original = client.budget.reserve
    def revoke(*args, **kwargs):
        original(*args, **kwargs)
        current[0] = replace(chosen, quota=0)
    client.budget.reserve = revoke
    with pytest.raises(ValueError):
        pay(client, "denied")
    assert len(seen) == 1 and client.budget.totals() == (5,2)
    assert client.budget.report()["resources"]["calls"]["actual"] == 1
    with pytest.raises(ValueError):
        bind_route(client, replace(chosen,destination="unapproved"), lambda: chosen, reason="drift")
