from copy import deepcopy
import json
from pathlib import Path

import pytest

PROFILE = json.loads((Path(__file__).parent / "fixtures/character_preview.json").read_bytes())


def sample():
    return dict(bounds=[0, 0, 0, 1, 1, 0], vertices=3, triangles=1,
                uv=[0, 0, 1, 0, 0, 1], normals=[0, 0, 1]*3,
                rig=["Root", "Arm"], parents=[-1, 0], weights=[0, 1, 1],
                rest=[0, 0, 0, 0, 1, 0], material="palette", texture="abc",
                shader="Standard", binding=True, positions=[0,0,0,1,0,0,0,1,0], indices=[0,1,2])


def test_reopen_and_drift(tmp_path):
    from unity_coder.core import character_preview as preview
    paths = ("source.blend", "build.py", "model.json", "palette.png")
    for name in paths:
        (tmp_path/name).write_text(name)
    record = preview.manifest(tmp_path, paths)
    assert preview.reopen(tmp_path, record)
    (tmp_path/paths[0]).write_bytes(b"changed")
    assert not preview.reopen(tmp_path, record)
    with pytest.raises(ValueError):
        preview.manifest(tmp_path, ("../escape",))


@pytest.mark.parametrize("field", ["positions", "indices", "bounds", "uv", "normals",
                                   "rig", "parents", "weights", "rest", "texture",
                                   "material", "shader", "binding"])
def test_conversion(field):
    from unity_coder.core.character_preview import compare
    before = sample()
    after = deepcopy(before)
    assert not compare(before, after, PROFILE)
    if isinstance(after[field], list):
        after[field][0] = "bad" if field == "rig" else 3
    else:
        after[field] = False if field == "binding" else ""
    assert field in compare(before, after, PROFILE)


def test_invalid_even_when_equal():
    from unity_coder.core.character_preview import compare
    for key, value in [("shader","Other"), ("texture",""), ("binding",False),
                       ("weights",[0, 40, 1]), ("normals",[float("nan")]*9)]:
        bad = dict(sample(), **{key:value})
        assert compare(bad, bad, PROFILE)
