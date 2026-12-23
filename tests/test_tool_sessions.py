from dataclasses import replace

import pytest

from scheduling_fixture import Host


@pytest.mark.parametrize("change,reason", [
    (dict(name=""), "missing"), (dict(version=(1, 9)), "version"),
    (dict(commands=()), "command"), (dict(permissions=()), "permission"),
    (dict(mode="batch"), "mode"), (dict(expires=0), "stale"),
])
def test_discovery_is_operation_scoped(tmp_path, change, reason):
    from unity_coder.core.resource_admission import Deferred

    host = Host(tmp_path)
    host.tool = replace(host.tool, **change)
    scheduler = host.schedule()
    with pytest.raises(Deferred, match=reason):
        with scheduler.reserve(("V",), "verify", "rev", "probe"):
            pytest.fail("unavailable operation reached verifier")
    assert scheduler.choose(("A",), "green", "rev")[0] == ("A",)


@pytest.mark.parametrize("owner", ["human", "shared", "unknown"])
def test_protected_session(tmp_path, owner):
    from unity_coder.core.resource_admission import Deferred

    host = Host(tmp_path)
    user = tmp_path / "dirty"
    user.write_bytes(b"unsaved")
    session = host.session = replace(host.session, owner=owner)
    for action in ("close", "restart"):
        assert not session.permits(action, session, {action})
    with pytest.raises(Deferred) as error:
        with host.schedule().reserve(("V",), "verify", "rev", "verify1"):
            pytest.fail("protected")
    assert all(key in str(error.value) for key in ("editor", "project", "rev", owner))
    assert session == host.session and user.read_bytes() == b"unsaved"
    assert not host.pool.used()


def test_project_lock_and_cancel(tmp_path):
    from unity_coder.core.resource_admission import Deferred

    host = Host(tmp_path)
    host.free["memory"] = 20
    session = host.session
    assert session.permits("restart", session, {"restart"})
    assert not session.permits("close", session, {"restart"})
    assert not session.permits("close", replace(session, process="reused"), {"close"})
    with host.schedule().reserve(("V",), "verify", "rev", "first") as check:
        check()
        host.session = replace(session, identity="other")
        with pytest.raises(Deferred, match="project"):
            with host.schedule("peer").reserve(("V",), "verify", "rev", "other"):
                pytest.fail("concurrent project access")
        with pytest.raises(Deferred):
            check()
    assert not host.pool.used()


def test_uncertain_timeout_keeps_lock(tmp_path):
    from unity_coder.core.resource_admission import Deferred

    host = Host(tmp_path)
    with pytest.raises(TimeoutError):
        with host.schedule().reserve(("V",), "verify", "rev", "op") as check:
            check()
            raise TimeoutError
    assert host.peer.used()["slots"] == 1
    with pytest.raises(Deferred):
        with host.schedule().reserve(("V",), "verify", "rev", "op"):
            pytest.fail("replayed")

def test_managed_identity_requires_action_grant():
    from unity_coder.core.tool_sessions import Session
    current = Session("framework", "project", "one", "pid@start", "rev")
    assert not current.permits("close", current, set())
    assert current.permits("close", current, {"close"})
    assert not current.permits("restart", replace(current, revision="old"), {"restart"})
