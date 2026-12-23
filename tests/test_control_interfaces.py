import pytest

from control_fixture import (CHANGE, FIRST, SECOND, ask, bundle, cli_request, expansion,
                             inventory, local, project, rig, workspace)
from control_worker import reconnect


@pytest.mark.parametrize("rig", ["spec-driven", "superpowers"], indirect=True)
def test_handoff(rig):
    first, other, fresh = ((ask, cli_request, "architect") if rig.schema == "spec-driven"
                           else (cli_request, ask, "cli"))
    rig.host.free["memory"] = 6
    start = first(rig, "start", operation="begin")
    assert start["state"] == "waiting" and "memory" in start["reason"]
    assert other(rig, "status")["pending"] == start["pending"]
    paused = other(rig, "pause", operation="pause")
    assert paused["state"] == "paused"
    assert reconnect(rig, fresh, "status") == first(rig, "status")
    assert not rig.workers.calls
    rig.host.free["memory"] = 10
    final = reconnect(rig, fresh, "resume", operation="continue")
    assert final["state"] == "waiting" and final["actor"] == "human"
    assert final["next_action"] == "review" and final["candidate"]
    assert first(rig, "status") == other(rig, "status") == final
    assert len(rig.workers.calls) == 4 and len(rig.verified) == 3
    assert rig.effects.count("dispatch") == 2
    assert not rig.host.models and not rig.host.pool.used()
    assert (rig.repo / "user.txt").read_bytes() == b"uncommitted"


def test_single_scope_decision(rig):
    summary = ask(rig, "plan")
    assert summary["decision"] is None
    assert all(summary["plan"][key] for key in ("inventory", "exclusions", "creative",
                                               "dependencies", "risks", "estimates", "destinations"))
    rig.decision = expansion()
    view = ask(rig, "scope", operation="layout", unit=SECOND)
    decision = view["decision"]
    assert decision["id"] and decision["cost"] == {"calls": 2}
    assert view["usage"]["resources"]["calls"]["remaining"] == 12
    assert decision == reconnect(rig, "cli", "plan")["decision"]
    assert rig.effects == [("scope", SECOND)]
    assert rig.services.authority.status(SECOND) == "scope"
    assert rig.services.authority.status(FIRST) == "active"
    assert ask(rig, "contract")["contract"]["units"]
