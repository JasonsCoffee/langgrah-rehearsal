import pytest
from test_character_preview import PROFILE


@pytest.mark.parametrize("name", ["a","b"])
def test_provider(name):
    from unity_coder.adapters.character_media import produce
    seen = []
    def create():
        seen.append(name)
        return b"data"
    for fmt, allowed in [("unknown", True), ("png", False)]:
        with pytest.raises(ValueError):
            produce(name, fmt, PROFILE, lambda *_: allowed, create, bool)
    assert not seen
    with pytest.raises(ValueError):
        produce(name, "png", PROFILE, lambda *_: True, create, lambda _: False)
    assert produce(name, "png", PROFILE, lambda p, f: p == name, create, bool) == b"data"


def test_actual_cue():
    from unity_coder.adapters.character_media import cue, playback
    data = cue(PROFILE)
    assert data.startswith(b"RIFF")
    assert playback(data, PROFILE, 1, .25, .1)
    for args in [(1,.25,0), (1,.1,.1), (1.2,.25,.1), (1,.25,float("nan"))]:
        assert not playback(data, PROFILE, *args)
    assert not playback(data[:32], PROFILE, 1, .25, .1)
