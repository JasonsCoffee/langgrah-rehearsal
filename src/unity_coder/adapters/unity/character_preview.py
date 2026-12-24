"""Host-side checks and a disposable, fixture-specific Unity import."""
import json
from pathlib import Path
import shutil
import subprocess

from unity_coder.core.character_preview import compare, reopen


def issues(pins: dict, actual: dict) -> list[str]:
    keys = "build session locale camera seed time scene resolution lighting render state".split()
    errors = [k for k in keys if pins.get(k) in (None, "") or actual.get(k) != pins[k]]
    for key, expected in dict(binding=True, overflow=False, occluded=False, interaction=True).items():
        if actual.get(key) is not expected:
            errors.append(key)
    return errors


def preview(root: Path, script: Path) -> list[str]:
    pins = json.loads((root/"source.json").read_bytes())
    if not reopen(root, pins):
        raise ValueError("Unresolved source")
    project = root/"Study"
    project.mkdir()
    for name in ("Assets/Resources", "Assets/Editor", "Packages", "ProjectSettings"):
        (project/name).mkdir(parents=True)
    for file in ("model.json", "palette.png", "profile.json"):
        shutil.copyfile(root/file, project/"Assets/Resources"/file)
    shutil.copyfile(script, project/"Assets/Editor/PipStudy.cs")
    (project/"ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.7.0f1\n")
    modules = "imageconversion screencapture animation audio imgui physics jsonserialize"
    deps = {"com.unity.modules."+key: "1.0.0" for key in modules.split()}
    (project/"Packages/manifest.json").write_text(json.dumps({"dependencies": deps}))
    subprocess.run(["unity", "--non-interactive", "run", project, "--no-tail",
                    "--log-file", root/"study.log", "--timeout", "540",
                    "--", "-executeMethod", "PipStudy.Preview"], check=True, timeout=600)
    return compare(json.loads((root/"model.json").read_bytes()),
                   json.loads((root/"import.json").read_bytes()),
                   json.loads((root/"profile.json").read_bytes()))


def controls(profile: dict) -> dict[str, str]:
    """Bind one caption to each supported locale in the frozen order."""
    captions = dict(zip(profile["locales"], profile["labels"], strict=True))
    if (tuple(captions) != ("en", "de") or len(profile["labels"]) != len(captions)
            or any(not isinstance(v, str) or not v.strip() for v in captions.values())):
        raise ValueError("Missing or duplicate localized action")
    return captions


def check_capture(profile: dict, build: str, session: str, scene: str, locale: str,
                  state: str, actual: dict, *, loop: bool = False) -> list[str]:
    """The host chooses the expected action and state before reading the observation."""
    captions = controls(profile)
    if locale not in captions or state not in profile["poses"]:
        raise ValueError("Unsupported preview state")
    pins = {key: profile[key] for key in ("resolution", "lighting", "render", "seed")}
    pins.update(build=build, session=session, locale=locale, scene=scene, state=state,
                camera=profile["camera"], time=profile["event"] if state == "greet" else 0)
    if loop:
        pins["time"] = profile["times"][-1]
    # JsonUtility serializes single-precision camera settings with extra decimal digits.
    import struct
    def single(value: float) -> bytes:
        return struct.pack("!f", value)

    observed = actual.get("camera")
    if (isinstance(observed, list) and len(observed) == len(profile["camera"])
            and all(type(v) in (int, float) and single(v) == single(ref)
                    for v, ref in zip(observed, profile["camera"]))):
        pins["camera"] = observed
    errors = issues(pins, actual)
    if actual.get("label") != captions[locale]:
        errors.append("label")
    if type(actual.get("ortho")) not in (int, float) or single(actual["ortho"]) != single(profile["ortho"]):
        errors.append("ortho")
    return errors


def sample_motion(stage: Path, profile: dict, rig: str, expected: str) -> dict:
    from unity_coder.core.character_motion import faults

    results = {}
    for key in ("bone", "root", "foot", "wave"):
        rows = [json.loads((stage/f"{key}{i}.json").read_bytes()) for i in range(len(profile["times"]))]
        errors = faults(rows, profile, rig, expected)
        if errors != ([] if key == "wave" else [(key, 1)]):
            raise ValueError((key, errors))
        results[key] = errors
    return results
