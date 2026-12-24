"""Frozen launch effect and incomplete journey cases. No actual process."""
import pytest


def test_launch_once(tmp_path):
    from unity_coder.adapters.unity.playable_review import launch, identity
    build = tmp_path/"build"
    build.mkdir()
    (build/"Preview.exe").write_bytes(b"player")
    dep = build/"data"
    dep.write_bytes(b"scene")
    pin = identity(build)
    calls = []
    def start(exe):
        assert exe == build/"Preview.exe"
        calls.append(exe)
        return 37
    def run(key, allowed=True, candidate="current", begin=start):
        return launch(tmp_path, build, pin, candidate, key, lambda: allowed, begin)
    assert run("op") == run("op")
    assert run("op")["pid"] == 37 and len(calls) == 1
    with pytest.raises(ValueError):
        run("op", candidate="other")
    with pytest.raises(ValueError):
        run("denied", False)
    dep.write_bytes(b"foreign")
    with pytest.raises(ValueError):
        run("drift")
    assert len(calls) == 1


def test_uncertain_launch_stays_held(tmp_path):
    from unity_coder.adapters.unity.playable_review import launch, identity
    build = tmp_path/"build"
    build.mkdir()
    (build/"Preview.exe").write_bytes(b"player")
    calls = []
    def uncertain(exe):
        calls.append(exe)
        raise OSError("lost receipt")
    for _ in range(2):
        with pytest.raises((ValueError, OSError)):
            launch(tmp_path, build, identity(build), "c", "op", lambda: True, uncertain)
    assert len(calls) == 1


def test_unverified_steps_visible():
    from unity_coder.core.playable_review import gaps
    policy = dict(hosts=["live","player"], locales=["en","de"])
    trace = {h+lang: [True]*5 for h in policy["hosts"] for lang in policy["locales"]}
    assert not gaps(policy, trace)
    trace["liveen"][3] = None
    del trace["playerde"]
    problems = str(gaps(policy, trace))
    assert "liveen" in problems and "cancel" in problems and "playerde" in problems
