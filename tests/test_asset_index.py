from dataclasses import replace

import pytest
from asset_fixture import digest, library


def test_move_identical_bytes_and_rebuild(library):
    f = library
    rows = f.assets()
    idx = f.index()
    first = idx.update(rows.values())
    other = f.index("accepted")
    approved = other.update(rows.values())
    sibling = f.index("sibling")
    baseline = sibling.update(rows.values())
    original = rows["model"]
    rows["model"] = replace(original, path="moved/model")
    del rows["icon"]
    gen = idx.update(rows.values())
    assert gen != first
    with pytest.raises(ValueError):
        idx.read(first)
    result = f.index().read(gen)
    assert result == rows and result["model"].revision == original.revision
    assert result["model"].native != result["restricted"].native
    assert result["model"].rights != result["restricted"].rights
    assert other.read(approved) == sibling.read(baseline) == f.assets()
    rebuilt = f.index(base=f.root / "fresh")
    assert rebuilt.update(reversed(list(rows.values()))) == gen
    assert rebuilt.read(gen) == rows and not idx.read(gen, "icon")
    assert idx.read(gen, "moved") == {"model": rows["model"]}
    assert f.hashes() == f.original


@pytest.mark.parametrize("field", ["native", "path", "id", "content", "escape"])
def test_reject_conflict_without_replacing_snapshot(library, field):
    rows = library.assets()
    idx = library.index()
    gen = idx.update(rows.values())
    bad = dict(native=rows["model"].native, path="MODEL", id="model",
               content="stale", escape="../unsafe")[field]
    key = "path" if field == "escape" else field
    rows["icon"] = replace(rows["icon"], **{key: bad})
    with pytest.raises(ValueError):
        idx.update(rows.values())
    assert idx.read(gen) == library.assets()


def test_native_evidence(library):
    from unity_coder.adapters.unity.asset_inventory import observed_key
    f = library
    pin = digest("model")
    guid = pin[:32]
    args = (f.game, "model", pin, "encoded", guid)
    with pytest.raises(ValueError):
        observed_key(*args)
    with pytest.raises(ValueError):
        observed_key(*args, serialized="other")
    assert observed_key(*args, serialized="encoded") == guid
    assert observed_key(*args, serialized="encoded", subasset="42") != guid
    (f.game / "model").write_bytes(b"changed")
    with pytest.raises(ValueError):
        observed_key(*args, serialized="encoded")
