from dataclasses import replace
import pytest
from asset_fixture import library
from test_creative_tools import operation


def test_existing_inventory(library):
    lib = library.open()
    assert lib.select("icon", "desktop").action == "reuse"
    assert lib.select("icon", "mobile").action == "adapt"
    assert lib.select("badge", "mobile").action == "missing"


def test_source_control(library):
    from unity_coder.creative_tools import source
    lib = library.open()
    calls = []
    for target, action in [("desktop", "reuse"), ("mobile", "adapt")]:
        selection = source(lib, "icon", target, lambda: calls.append(1))
        assert (selection.id, selection.action) == ("icon", action)
    assert not calls
    assert source(lib, "badge", "mobile", lambda: "generated") == "generated"


@pytest.mark.parametrize("name", ["first", "second"])
def test_provider_limits(name):
    from unity_coder.adapters.creative_sourcing import Icon, validate
    op = replace(operation(), provider=name)
    pixels = bytes([0, 0, 0, 0, 10, 20, 30, 255] * 2)
    item = Icon(name, "original", "rgba8", 2, 2, (0, 0, 2, 2), pixels)
    assert validate(op, item, (2, 2), item.slice, lambda x: True) == pixels
    for change in (dict(provider="other"), dict(rights=""), dict(width=3),
                   dict(format="rgb"), dict(slice=(1, 1, 2, 2)), dict(pixels=bytes(16))):
        with pytest.raises(ValueError):
            validate(op, replace(item, **change), (2, 2), item.slice, lambda x: True)
    with pytest.raises(ValueError):
        validate(op, item, (2, 2), item.slice, lambda x: False)
