import pytest

from control_fixture import (CHANGE, FIRST, SECOND, ask, bundle, cli_request, expansion,
                             inventory, local, project, rig, workspace)


def test_exact_scope_replay_and_reconciliation(rig):
    exe = rig.executor
    exe.budget.reserve("open", FIRST, 40, 10, role="coder")
    request = dict(unit=FIRST, operation="pause-one")
    assert ask(rig, "pause", **request)["state"] == "paused"
    assert ask(rig, "pause", **request)["state"] == "paused"
    assert rig.effects == [("pause", FIRST)]
    assert rig.services.authority.status(SECOND) == "pause"
    assert ask(rig, "cancel", **request)["state"] == "blocked"
    rig.settled = False
    assert ask(rig, "resume", unit=FIRST, operation="r1")["state"] == "blocked"
    assert rig.services.authority.status(FIRST) == "pause"
    assert exe.budget.totals() == (40, 10)
    exe.budget.reconcile("open", 30, 8)
    rig.settled = True
    assert ask(rig, "resume", unit=FIRST, operation="r2")["state"] != "blocked"
    assert exe.budget.totals() == (30, 8) and rig.services.authority.status(SECOND) == "active"


@pytest.mark.parametrize("action", ["scope", "cancel"])
def test_terminal_steering(rig, action):
    rig.decision = expansion()
    assert ask(rig, action, unit=SECOND, operation="stop")["state"] != "blocked"
    assert rig.services.authority.status(FIRST) == "active"
    assert ask(rig, "resume", unit=SECOND, operation="retry")["state"] == "blocked"
    assert rig.services.authority.status(SECOND) == action
    ask(rig, "cancel", operation="all")
    assert rig.services.authority.status("*") == "cancel"
    assert ask(rig, "start", operation="new")["state"] == "blocked"
    assert not rig.workers.calls


def test_wrong_actor_identity_or_effect(rig):
    rig.authorized = False
    for client in (ask, cli_request):
        assert client(rig, "pause", operation="stop")["state"] == "blocked"
        assert client(rig, "contract")["state"] == "blocked"
    rig.authorized = True
    for field in ("run", "revision", "candidate"):
        assert ask(rig, "start", operation="bad", **{field: "stale"})["state"] == "blocked"
    for op in ("accept", "transfer", "merge", "push", "release"):
        assert ask(rig, op, operation="forbidden")["state"] == "blocked"
    assert not rig.effects and not rig.workers.calls
