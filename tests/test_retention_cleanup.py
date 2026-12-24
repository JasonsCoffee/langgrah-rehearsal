import os
import pytest

from test_production_retention import host, snapshot


def test_preview_read_only_and_reclaim(tmp_path):
    s = host(tmp_path)
    s.scratch("a", "preview", b"sample")
    before = snapshot(tmp_path)
    report = s.preview()
    assert report == host(tmp_path).preview() and before == snapshot(tmp_path)
    assert report["eligible"] == 6 and report["protected"] == 0
    receipt = s.execute(report["plan"])
    assert receipt["removed"] == ["preview"] and receipt["bytes"] == 6
    assert not (tmp_path/"preview").exists()
    assert host(tmp_path).execute(report["plan"]) == receipt


@pytest.mark.parametrize("fault", ["authority","reference","uncertain","edit","link","race","plan"])
def test_retention_stale_plan(tmp_path, fault):
    used = [False]
    allowed = [True]
    s = host(tmp_path, lambda *_: allowed[0], lambda _: used[0])
    s.scratch("r", "preview", b"sample")
    pin = s.preview()["plan"]
    if fault == "authority":
        allowed[0] = False
    elif fault == "reference":
        used[0] = True
    elif fault == "uncertain":
        used[0] = None
    elif fault == "edit":
        (tmp_path/"preview").write_bytes(b"human")
    elif fault == "link":
        os.link(tmp_path/"preview", tmp_path/"alias")
    elif fault == "race":
        (tmp_path/"candidate").write_bytes(b"active")
        host(tmp_path, run="b").register("c", {"candidate":"candidate"}, "worker", refs=("r",))
    else:
        pin = "0"*64
    with pytest.raises(ValueError):
        s.execute(pin)
    assert (tmp_path/"preview").read_bytes() == (b"human" if fault == "edit" else b"sample")


def test_retention_partial_cleanup(tmp_path, monkeypatch):
    from pathlib import Path
    s = host(tmp_path)
    for name in ("one","two"):
        s.scratch(name, name, b"test")
    plan = s.preview()["plan"]
    unlink = Path.unlink
    calls = []
    def crash(path, *a, **kw):
        if path.name in ("one","two"):
            calls.append(path)
            if len(calls) == 2:
                raise InterruptedError
        return unlink(path, *a, **kw)
    with monkeypatch.context() as scoped:
        scoped.setattr(Path, "unlink", crash)
        with pytest.raises((ValueError, InterruptedError)):
            s.execute(plan)
    assert not calls[0].exists() and calls[1].exists()
    with pytest.raises(ValueError):
        host(tmp_path).execute(plan)
    assert calls[1].exists() and host(tmp_path).preview()["eligible"] == 0
