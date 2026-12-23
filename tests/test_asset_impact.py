from dataclasses import replace

from asset_fixture import digest, library


def test_impact(library):
    from unity_coder.core.asset_index import impact
    original = library.assets()
    changed = original.copy()
    changed["texture"] = replace(original["texture"], content=digest("new"))
    result = impact(original, changed)
    assert set(result) == {"texture", "material", "prefab", "scene", "reference"}
    for key, reason in result.items():
        assert "texture" in reason and original["texture"].revision in reason
        assert changed["texture"].revision in reason
    assert original["icon"] == changed["icon"]
    del changed["texture"]
    assert set(impact(original, changed)) == set(result)


def test_uncertain_missing_and_cycle(library):
    from unity_coder.core.asset_index import impact, problems
    rows = library.assets()
    assert "uncertain" in str(problems(rows, "dynamic"))
    assert "missing" in str(problems(rows, "broken"))
    assert not problems(rows, "model")
    loop = rows | {"texture": replace(rows["texture"], needs=(("scene", rows["scene"].revision),))}
    assert problems(loop, "scene")
    assert "reference" in impact(rows, loop)
    assert "model" not in impact(rows, loop)
