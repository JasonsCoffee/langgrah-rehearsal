from dataclasses import replace

import pytest


def test_inheritance():
    from unity_coder.core.creative_baselines import Direction, resolve
    scopes = ("game", "module", "feature", "family")
    chain = tuple(Direction(s, s+"1", ("blue", "mint")) for s in scopes)
    assert resolve(chain, "mint") == tuple(d.revision for d in chain)
    assert resolve(chain, "red") is None
    assert resolve(chain[:-1], "mint") is None
    assert resolve((*chain[:-1], replace(chain[-1], allowed=("red",))), "red") is None


def test_inheritance_exploration():
    from unity_coder.core.creative_baselines import eligible
    assert eligible(None, "placeholder", independent=True)
    assert not eligible(None, "placeholder")
    assert eligible(None, "explore", limits=(2, 20, 3), demand=(2, 10, 0))
    for bad in [(3, 10, 0), (1, 25, 0), (1, 10, 4), (-1, 10, 1)]:
        assert not eligible(None, "explore", limits=(2, 20, 3), demand=bad)
    assert not eligible(None, "final")


def test_exact_review_and_recovery(tmp_path):
    from unity_coder.creative_baselines import History
    from unity_coder.core.authority import Denied
    checks = {"hud": ["icon"], "menu": ["hud"], "audio": []}
    def history():
        return History(tmp_path, lambda token, pin: "owner" if token == "yes:"+pin else None,
                       lambda: checks)
    h = history()
    h.source("icon", b"design")
    def plan(data):
        return h.plan("icon", data, "candidate", ("game1",), ("mint",))
    a = plan(b"first")
    with pytest.raises(Denied):
        h.approve(a, "worker")
    h.approve(a, "yes:"+a.pin)
    with pytest.raises(Denied):
        h.promote(a, "yes:"+a.pin)
    h.promote(a, "yes:"+a.promotion)
    b = plan(b"next")
    with pytest.raises(Denied):
        h.approve(b, "yes:"+a.pin)
    h.approve(b, "yes:"+b.pin)
    with pytest.raises(Denied):
        h.promote(b, "worker")
    checks["other"] = ["menu"]
    with pytest.raises(Denied):
        h.promote(b, "yes:"+b.promotion)
    assert history().comparison("icon", 0) == (b"design", b"first")
    b = plan(b"next")
    h.approve(b, "yes:"+b.pin)
    assert h.promote(b, "yes:"+b.promotion) == ("hud", "menu", "other")
    assert history().comparison("icon", 0) == (b"design", b"first")
    assert history().comparison("icon", 1) == (b"design", b"next")
    assert history().state()["stale"] == ["hud", "menu", "other"]
    checks["unknown"] = None
    assert set(plan(b"third").affected) == set(checks)
