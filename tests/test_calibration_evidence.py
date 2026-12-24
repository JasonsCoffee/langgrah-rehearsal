"""Offline W1 controls. Build the pin chain locally without a creative tool."""
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

from unity_coder.adapters.character_media import cue
from unity_coder.adapters.unity import creative_tools

spec = importlib.util.spec_from_file_location(
    "preview_runner", Path(__file__).parents[1] / "scripts/verify_character_preview.py")
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)


def put(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    data = value if isinstance(value, bytes) else json.dumps(value).encode()
    path.write_bytes(data)
    return sha256(data).hexdigest()


def snapshot(folder):
    return {p.relative_to(folder): p.read_bytes() for p in folder.rglob("*") if p.is_file()}


@pytest.fixture
def study(tmp_path, monkeypatch):
    root = tmp_path.resolve()
    stage = root / "stage"
    monkeypatch.setenv("PIP_STAGE", "stage")
    monkeypatch.setenv("PIP_RUN", "run")
    monkeypatch.setattr(runner, "invoke", lambda *_: pytest.fail("unexpected tool"))
    profile = runner.PROFILE.read_bytes()
    cfg = json.loads(profile)
    review = put(root / "review.json", {
        "model.json": put(root / "model.json", b"model"),
        "profile.json": put(root / "profile.json", profile),
    })
    monkeypatch.setenv("PIP_APPROVED", review)
    for name in ("direction.png", "placeholder.png", "Study/Assets/Study.unity",
                 "Study/Assets/Pip.prefab", "Study/Packages/manifest.json",
                 "Study/ProjectSettings/ProjectVersion.txt"):
        put(root / name, b"fixture")
    (root / "Study/Assets/Editor").mkdir()
    (root / "Study/Assets/Resources").mkdir()
    frame = put(stage / "wave4.png", b"frame")
    row = put(stage / "wave4.json", {"angle": 130})
    put(stage / "conversion.json", dict(review=review, results={"corrected": []},
                                        pins={"wave4.png": frame, "wave4.json": row}))
    put(stage / "motion.json", dict(rig=sha256(b"model").hexdigest(), results={"wave": []}))
    put(stage / "sound/live.txt", dict(onset=1, duration=.25, peak=.1))
    put(stage / "sound/Study/Assets/Resources/cue.wav", cue(cfg))
    runner.plan(root)
    monkeypatch.setenv("PIP_REPLACEMENT", sha256((stage / "replacement.json").read_bytes()).hexdigest())
    return root


@pytest.fixture
def candidate(study):
    target = runner.successor(study)
    key = "Study/Assets/Resources/cue.wav"
    digest = put(target / key, cue(json.loads(runner.PROFILE.read_bytes())))
    identity = put(target / "candidate.json", {key: digest})
    put(target / "candidate.sha256", identity.encode())
    return study


@pytest.fixture
def observations(candidate):
    target = runner.successor(candidate)
    cfg = json.loads(runner.PROFILE.read_bytes())
    for name in ("references.txt", "build.log", "assembly.log", "build/Preview.exe"):
        put(target / name, b"fixture")
    put(target / "pid.txt", b"42")
    for mode in ("live", "player"):
        live = mode == "live"
        build = runner.candidate(candidate) if live else runner.build_identity(target / "build")
        origin = target / ("Study/Assets" if live else "build/Preview_Data")
        put(target / (mode+".launch"), f"{build}\n{mode}".encode())
        put(target / (mode+".txt"), b"complete")
        log = 'BatchMode: 0\n' + str(target / "Study") + '\n##utp:{"type":"EditorInfo","processId":42}'
        put(target / (mode+".log"), log.encode())
        for name in ("binding", "overflow", "occlusion", "0rest", "0greet", "0loop",
                     "1rest", "1greet", "1loop"):
            en = name == "binding" or name.startswith("0")
            t = 1 if name.endswith("greet") else 2 if name.endswith("loop") else 0
            row = {k: cfg[k] for k in ("resolution", "lighting", "render", "seed", "camera", "ortho")}
            row.update(build=build, session=mode, mode=mode, pid=42, origin=str(origin),
                       version="6000.7.0f1", scene="Assets/Study.unity", locale="en" if en else "de",
                       label="Too long" if name == "overflow" else "Wave" if en else "Winken",
                       time=t, state="greet" if t == 1 else "rest", angle=130 if t == 1 else 0,
                       binding=name != "binding", interaction=name != "binding",
                       overflow=name == "overflow", occluded=name == "occlusion",
                       audio=dict(onset=1, duration=.25, peak=.1))
            put(target / f"{mode}-{name}.json", row)
            put(target / f"{mode}-{name}.png", b"\x89PNG\r\n\x1a\n"+bytes(8)+b"\0\0\x03\xc0\0\0\x02X")
    return candidate


def test_intact_replay(observations, monkeypatch):
    runner.audit(observations, fresh=True)
    book = runner.successor(observations) / "handoff.json"
    monkeypatch.setenv("PIP_HANDOFF", sha256(book.read_bytes()).hexdigest())
    before = snapshot(observations)
    runner.audit(observations)
    assert snapshot(observations) == before


def test_restored_file(observations, monkeypatch):
    root = observations
    runner.audit(root, fresh=True)
    book = runner.successor(root) / "handoff.json"
    monkeypatch.setenv("PIP_HANDOFF", sha256(book.read_bytes()).hexdigest())
    before = snapshot(root)
    runner.audit(root)
    assert snapshot(root) == before
    frame = root / "stage/wave4.png"
    frame.unlink()
    with pytest.raises(ValueError, match="wave4.png"):
        runner.audit(root)
    put(frame, b"frame")
    runner.audit(root)
    assert snapshot(root) == before


@pytest.mark.parametrize("kind", ["missing", "changed", "unreadable"])
def test_candidate_nested_drift(candidate, monkeypatch, kind):
    key = "wave4.json" if kind == "changed" else "wave4.png"
    path = candidate / "stage" / key
    if kind == "missing":
        path.unlink()
    elif kind == "changed":
        put(path, {"angle": 0})
    else:
        read = Path.read_bytes
        def deny(p):
            if p == path:
                raise PermissionError(str(path))
            return read(p)
        monkeypatch.setattr(Path, "read_bytes", deny)
    with pytest.raises(ValueError, match=key) as error:
        runner.candidate(candidate)
    assert str(candidate) not in str(error.value)


@pytest.mark.parametrize("fault", ["empty", "escape", "invalid", "review", "absent", "failed", "unpinned"])
def test_candidate_invalid_record(candidate, monkeypatch, fault):
    stage = candidate / "stage"
    report = stage / "conversion.json"
    obj = json.loads(report.read_bytes())
    if fault == "review":
        obj["review"] = "other"
    elif fault == "absent":
        del obj["pins"]
    elif fault == "failed":
        obj["results"]["corrected"] = ["rig"]
    else:
        obj["pins"] = {"empty": {}, "escape": {"../private": "a"*64},
                       "invalid": ["wave4.png"], "unpinned": obj["pins"]}[fault]
    record = stage / "replacement.json"
    data = json.loads(record.read_bytes())
    digest = put(report, obj)
    if fault == "unpinned":
        del data["pins"]["stage/conversion.json"]
    else:
        data["pins"]["stage/conversion.json"] = digest
    monkeypatch.setenv("PIP_REPLACEMENT", put(record, data))
    read = Path.read_bytes
    def guard(p):
        if p.resolve() == candidate / "private":
            pytest.fail("outside read")
        return read(p)
    monkeypatch.setattr(Path, "read_bytes", guard)
    with pytest.raises(ValueError, match="conversion.json"):
        runner.candidate(candidate)


def test_staging_after_plan(study):
    (study / "stage/wave4.png").unlink()
    with pytest.raises(ValueError):
        runner.assemble(study)
    assert not runner.successor(study).exists()


def test_drift_under_claim(study, monkeypatch):
    from unity_coder import character_integration
    original = character_integration.integrate
    def interrupt(*args):
        put(study / "stage/wave4.json", b"late drift")
        return original(*args)
    monkeypatch.setattr(character_integration, "integrate", interrupt)
    with pytest.raises(ValueError):
        runner.assemble(study)
    assert not (runner.successor(study) / "Study").exists()


@pytest.mark.parametrize("mode", ["live", "player"])
def test_no_launch_after_drift(candidate, mode):
    put(candidate / "stage/wave4.png", b"drift")
    before = snapshot(candidate)
    with pytest.raises(ValueError, match="wave4.png"):
        runner.exercise(candidate, mode)
    assert snapshot(candidate) == before


def test_build_drift_blocks_player(candidate, monkeypatch):
    def build(project, mode, log):
        assert mode == "build"
        put(project.parent / "build/Preview.exe", b"built")
        put(candidate / "stage/wave4.png", b"drift")
    monkeypatch.setattr(runner, "invoke", build)
    monkeypatch.setattr(subprocess, "Popen", lambda *_: pytest.fail("player launched"))
    with pytest.raises(ValueError, match="wave4.png"):
        runner.exercise(candidate, "player")
    target = runner.successor(candidate)
    assert (target / "build/Preview.exe").read_bytes() == b"built"
    assert not (target / "player.launch").exists()


def test_drift_before_handoff(observations, monkeypatch):
    original = creative_tools.observe
    def observe(*args, **kwargs):
        receipt = original(*args, **kwargs)
        if args[0].outputs == "player-1loop.png":
            put(observations / "stage/wave4.json", b"changed")
        return receipt
    monkeypatch.setattr(creative_tools, "observe", observe)
    with pytest.raises(ValueError, match="wave4.json"):
        runner.audit(observations, fresh=True)
    assert not (runner.successor(observations) / "handoff.json").exists()
