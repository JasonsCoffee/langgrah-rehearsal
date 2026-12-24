"""Independent small frame and measurement controls for integrated media."""
from hashlib import sha256
from importlib.util import find_spec
import json
from pathlib import Path

import pytest

from unity_coder.adapters.unity.character_preview import issues


def profile():
    p = json.loads((Path(__file__).parent/"fixtures/integrated_media.json").read_bytes())
    p.update(resolution=[40, 24], regions=dict(face=[1, 2, 4, 4], action=[20, 10, 8, 3],
                                             feet=[0, 20, 12, 4]))
    return p


def pins(session="one"):
    p = profile()
    return dict(host="live", build="tree", candidate="rev", session=session, scene=p["scene"],
                resolution=p["resolution"], camera=p["camera"], ortho=p["ortho"], seed=17,
                state="rest", lighting=p["lighting"], render=p["render"], color=p["color"],
                time=0, locale="en")


def frame(change=False):
    value = bytearray(40*24*3)
    if change:
        for y in range(2, 6):
            value[(40*y+1)*3:(40*y+5)*3] = bytes([255])*12
    return bytes(value)


def observation(session, raw):
    return dict(pins(session), digest=sha256(raw).hexdigest(), binding=True, overflow=False,
                occluded=False, interaction=True, glyph=[21, 10, 6, 3], label="Wave")


def test_existing_clean_control():
    data = frame()
    assert not issues(pins("two"), observation("two", data))


def test_local_failure_hidden_by_global_score():
    a, b = frame(), frame(True)
    actual = observation("two", b)
    assert 1-sum(b)/(255*len(b)) > profile()["globalMinSimilarity"]
    assert not issues(pins("two"), actual)
    if find_spec("unity_coder.core.integrated_comparison") is None:
        errors = issues(pins("two"), actual)
    else:
        from unity_coder.core.integrated_comparison import compare
        report = compare(profile(), pins("one"), observation("one", a), a, pins("two"), actual, b)
        assert report["similarity"] > profile()["globalMinSimilarity"]
        assert report["regions"]["face"] == 1
        errors = report["failures"]
    assert "face" in errors


@pytest.mark.parametrize("field", ["build", "host", "session", "candidate", "scene", "locale",
                                   "camera", "resolution", "seed", "render", "lighting",
                                   "time", "digest", "state", "color", "ortho"])
def test_incompatible_is_not_a_regression(field):
    from unity_coder.core.integrated_comparison import compare
    data = frame()
    actual = observation("two", data)
    actual[field] = "foreign"
    with pytest.raises(ValueError):
        compare(profile(), pins(), observation("one", data), data, pins("two"), actual, data)


def test_repeat_and_measured_bounds():
    from unity_coder.core.integrated_comparison import compare
    data = frame()
    def run(**patch):
        return compare(profile(), pins(), observation("one", data), data, pins("two"),
                       observation("two", data) | patch, data)["failures"]
    assert not run()
    assert "overflow" in run(glyph=[15, 10, 16, 3])
    assert "binding" in run(binding=False)
    assert "interaction" in run(interaction=False)
    assert "label" in run(label="Winken")
    with pytest.raises(ValueError):
        compare(profile(), pins(), observation("one", data), data, pins(), observation("one", data), data)
    with pytest.raises(ValueError):
        compare(profile(), pins(), observation("one", data), data, pins("two"),
                observation("two", data), frame(True))


def test_localize_foot_interval_and_reject_gaps():
    from unity_coder.core.integrated_comparison import timeline
    p = profile()
    rows = [dict(time=t, left=0, right=0, root=0, angle=a, event=t == 1)
            for t, a in zip(p["times"], p["angles"])]
    assert timeline(p, rows) == {}
    for row in rows[3:6]:
        row["left"] = -.08
    assert timeline(p, rows) == {"left": [[.75, 1.25, -.08]]}
    for damaged in (rows[:-1], rows[::-1], [dict(rows[0], right=float("nan")), *rows[1:]]):
        with pytest.raises(ValueError):
            timeline(p, damaged)


def test_adapter_normalizes_bytes_before_comparison():
    from unity_coder.adapters.unity.integrated_media import rgb
    raw = bytes(range(12))
    assert rgb(raw, 2, 2, sha256(raw).hexdigest()) == raw[6:] + raw[:6]
    with pytest.raises(ValueError):
        rgb(raw, 2, 2, "foreign")
    with pytest.raises(ValueError):
        rgb(raw, 2, 3, sha256(raw).hexdigest())

def test_authorized_pair_and_mutually_incompatible_conditions():
    from unity_coder.core.integrated_comparison import compare
    data = frame()
    second = dict(pins("two"), candidate="next", build="other")
    def run(**changes):
        expected = second | changes
        return compare(profile(), pins(), observation("one", data), data,
                       expected, observation("two", data) | expected, data)
    assert not run()["failures"]
    for key in ("host", "locale", "state", "time", "resolution"):
        with pytest.raises(ValueError):
            run(**{key: "different"})
    damaged = bytearray(data)
    damaged[1260:1284] = bytes([255])*24
    obs = dict(observation("two", damaged), glyph=[12, 10, 25, 3], overflow=False)
    result = compare(profile(), pins(), observation("one", data), data, pins("two"), obs, damaged)
    assert result["similarity"] > .96 and {"action", "overflow"} <= set(result["failures"])


def test_event_and_audio():
    from unity_coder.core.integrated_comparison import timeline, cue
    p = profile()
    rows = [dict(time=t, left=0, right=0, root=0, angle=a, event=t == 1)
            for t, a in zip(p["times"], p["angles"])]
    for indices in ([], [5], [4, 5]):
        assert "event" in timeline(p, [dict(row, event=i in indices) for i, row in enumerate(rows)])
    assert cue(p, 1, .25)
    assert not cue(p, 1.2, .25)
    assert not cue(p, 1, 0)


def test_artifact_linkage():
    from unity_coder.adapters.unity.integrated_media import linked
    files = dict(png=b"image", raw=frame(), measurements=b"row")
    expected = {k: sha256(v).hexdigest() for k, v in files.items()}
    assert linked(expected, files)
    for key in files:
        assert not linked(expected, files | {key: b"other"})

