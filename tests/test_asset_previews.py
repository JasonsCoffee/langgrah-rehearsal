from dataclasses import replace

import pytest
from asset_fixture import digest, library


def test_progressive_previews_and_reopen(library):
    f = library
    host = f.open()
    assert "model" in host.search("model") and not f.rendered
    ids = ("model", "icon")
    sheet = host.preview("sheet", ids)
    assert sheet.labels == tuple((i, f.assets()[i].revision) for i in ids)
    assert sheet.data and all(i.encode() in sheet.data for i in ids)
    assert host.preview("detail", ("model",)).data.startswith(b"detail")
    assert host.preview("native", ("model",)).data.startswith(b"native")
    assert [v[1] for v in f.rendered if v[0] in ("native", "detail")] == [("model",), ("model",)]
    count = len(f.rendered)
    assert host.stats.renders == count and count > 0
    fresh = f.open()
    assert fresh.search("model") == host.search("model")
    assert fresh.preview("sheet", ids) == sheet
    fresh.preview("detail", ("model",))
    assert fresh.stats.hits >= 2 and fresh.stats.renders == 0 and len(f.rendered) == count
    assert not f.host.pool.used() and f.host.trace


@pytest.mark.parametrize("field", ["camera", "renderer", "content", "imported", "dependency"])
def test_selective_refresh(library, field):
    from unity_coder.core.asset_previews import View
    rows = library.assets()
    a = library.open(rows)
    view = View()
    icon = a.preview("detail", ("icon",))
    old = a.preview("detail", ("material",))
    sheet = a.preview("sheet", ("material", "icon"))
    if field in ("camera", "renderer"):
        view = replace(view, **{field: "new"})
    elif field == "dependency":
        rows["texture"] = replace(rows["texture"], content=digest("repaint"))
        rows["material"] = replace(rows["material"], needs=(("texture", rows["texture"].revision),))
    else:
        rows["material"] = replace(rows["material"], **{field: digest("changed")})
    b = library.open(rows)
    assert b.preview("detail", ("icon",)) == icon and b.stats.renders == 0
    assert b.preview("detail", ("material",), view).key != old.key
    assert b.preview("sheet", ("material", "icon"), view).key != sheet.key
    assert b.stats.renders >= 2


def test_damage_and_interrupt(library):
    f = library
    host = f.open()
    original = host.preview("detail", ("model",))
    path = next(f.root.rglob(original.key + ".bin"))
    path.write_bytes(b"bad")
    f.interrupt = True
    with pytest.raises(InterruptedError):
        host.preview("detail", ("model",))
    assert f.hashes() == f.original and len(f.rendered) == 2
    assert not path.exists() or path.read_bytes() != original.data


def test_cached_access_is_current(library):
    f = library
    host = f.open()
    host.preview("sheet", ("model", "icon"))
    f.denied.add("icon")
    with pytest.raises(ValueError):
        host.preview("sheet", ("model", "icon"))
    assert "icon" not in host.search("")
    f.held.add("texture")
    with pytest.raises(ValueError):
        host.preview("detail", ("material",))
    assert host.stats.denials >= 2 and not f.packets
