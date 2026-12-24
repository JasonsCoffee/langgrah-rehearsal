import pytest
from test_character_preview import PROFILE


def samples():
    return [dict(time=t, angle=a, foot=0, root=0, bone="Arm", event=t == 1)
            for t, a in zip(PROFILE["times"], PROFILE["angles"])]


@pytest.mark.parametrize("channel,bad", [("bone","Missing"), ("root",0.1), ("foot",-0.05),
                                          ("angle",30), ("event",False), ("root",float("nan"))])
def test_fault_time(channel, bad):
    from unity_coder.core.character_motion import faults
    rows = samples()
    assert faults(rows, PROFILE, "rig1", "rig1") == []
    rows[4][channel] = bad
    assert (channel, 1) in faults(rows, PROFILE, "rig1", "rig1")


def test_loop_and_rig():
    from unity_coder.core.character_motion import faults
    rows = samples()
    assert faults(rows, PROFILE, "changed", "rig1")
    assert faults(rows[:-1], PROFILE, "rig1", "rig1")
    rows[-1]["angle"] = 45
    assert ("angle", 2) in faults(rows, PROFILE, "rig1", "rig1")
