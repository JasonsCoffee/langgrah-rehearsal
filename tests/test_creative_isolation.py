import pytest


def test_isolation_routes():
    from unity_coder.adapters.creative_isolation import route
    assert route(True, None) == "native"
    assert route(False, None) == "blocked"
    controls = {"file", "process", "network", "time", "memory"}
    for key in controls:
        assert route(False, controls - {key}) == "blocked"
    assert route(False, controls) == "isolated"


@pytest.mark.parametrize("code", ["write", "process", "network", "memory", "timeout"])
def test_withhold(code):
    from unity_coder.adapters.creative_isolation import export
    with pytest.raises(ValueError):
        export(code, b"partial", 7)
    with pytest.raises(ValueError):
        export("ok", b"x", 2)
    assert export("ok", b"x", 1) == b"x"
