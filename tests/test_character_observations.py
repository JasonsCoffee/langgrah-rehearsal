import pytest


@pytest.mark.parametrize("key,value", [
    ("build","wrong"), ("session","foreign"), ("locale","de"), ("camera","other"),
    ("seed",3), ("binding",False), ("overflow",True), ("occluded",True),
    ("interaction",False), ("time",1.2)])
def test_capture_conditions(key, value):
    from unity_coder.adapters.unity.character_preview import issues
    pins = dict(build="a", session="one", locale="en", camera="view", seed=17, time=1,
                scene="stage", resolution=[960,600], lighting="studio", render="default", state="greet")
    actual = dict(pins, binding=True, overflow=False, occluded=False, interaction=True)
    assert not issues(pins, actual)
    actual[key] = value
    assert key in issues(pins, actual)


def test_missing_pins():
    from unity_coder.adapters.unity.character_preview import issues
    assert issues({}, {})
