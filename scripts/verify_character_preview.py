"""Local Pip demonstration. Use a fresh private directory for each exploration."""
import argparse
from hashlib import sha256
import json
import os
import re
from pathlib import Path
import shutil

from unity_coder.adapters.blender.character_preview import prepare
from unity_coder.adapters.unity.character_preview import preview, sample_motion
from unity_coder.adapters.unity.creative_tools import invoke
from unity_coder.core.character_preview import compare, manifest, reopen
from unity_coder.core.creative_baselines import Direction, eligible, resolve
from unity_coder.core.ownership import confined_path
from unity_coder.core.presentation import Presentation

SCRIPTS = Path(__file__).resolve().parent/"character_fixture"
PROFILE = SCRIPTS.parents[1]/"tests/fixtures/character_preview.json"


def explore(root: Path) -> None:
    if resolve((), "enamel") or not eligible(None, "explore", limits=(1, 2, 0), demand=(1, 2, 0)):
        raise ValueError("Exploration scope")
    pins = prepare(Path(os.environ["BLENDER_EXE"]), SCRIPTS/"construct.py", PROFILE, root)
    (root/"source.json").write_text(json.dumps(pins))
    if errors := preview(root, SCRIPTS/"Editor/PipStudy.cs"):
        raise ValueError(errors)


def inspect(root: Path) -> None:
    pins = json.loads((root/"source.json").read_bytes())
    if not reopen(root, pins) or (root/"profile.json").read_bytes() != PROFILE.read_bytes():
        raise ValueError("Source changed")
    report = json.loads((root/"import.json").read_bytes())
    model = json.loads((root/"model.json").read_bytes())
    profile = json.loads(PROFILE.read_bytes())
    if errors := compare(model, report, profile):
        raise ValueError(errors)
    pins.update(manifest(root, ["direction.png", "placeholder.png", "import.json",
                               "Study/Assets/Study.unity", "Study/Assets/Pip.prefab",
                               "Study/Assets/Pip.asset", "Study/Assets/Enamel.mat",
                               "Study/Assets/Editor/PipStudy.cs"]))
    with (root/"review.json").open("x") as file:
        json.dump(pins, file, sort_keys=True)
    print(report["vertices"], report["triangles"], report["bounds"], report["rig"])
    print(manifest(root, ["review.json", "direction.png", "placeholder.png"]))


def approved(root: Path) -> str:
    raw = confined_path(root, "review.json").read_bytes()
    revision = sha256(raw).hexdigest()
    pins = json.loads(raw)
    chain = tuple(Direction(scope, revision, ("enamel",))
                  for scope in ("game", "module", "feature", "family"))
    if (os.environ.get("PIP_APPROVED") != revision or not reopen(root, pins)
            or not eligible(resolve(chain, "enamel"), "final")
            or PROFILE.read_bytes() != (root/"profile.json").read_bytes()):
        raise ValueError("Review missing or stale")
    return revision


def calibration(root: Path) -> Path:
    name = os.environ.get("PIP_STAGE", "calibration")
    if not name.isalnum():
        raise ValueError("Invalid stage")
    try:
        stage = confined_path(root, name)
    except (ValueError, OSError, RuntimeError):
        raise ValueError("Invalid stage for conversion.json") from None
    if stage != root.resolve()/name:
        raise ValueError("Aliased stage for conversion.json")
    return stage


def _conversion(root: Path, revision: str, replacement: dict | None = None) -> str:
    """Check the report bytes and their stage-relative dependencies together."""
    stage = calibration(root)
    report = "conversion.json"
    try:
        if replacement is not None:
            pinned = replacement["pins"][f"{stage.name}/{report}"]
        raw = confined_path(stage, report).read_bytes()
        digest = sha256(raw).hexdigest()
        if replacement is not None and pinned != digest:
            raise ValueError
        record = json.loads(raw)
        pins = record["pins"]
        if (record["review"] != revision or record["results"]["corrected"] != []
                or not isinstance(pins, dict) or not pins):
            raise ValueError
        for name, expected in pins.items():
            if not isinstance(expected, str) or not re.fullmatch("[0-9a-f]{64}", expected):
                raise ValueError
            confined_path(stage, name)
    except (ValueError, KeyError, TypeError, OSError, RuntimeError):
        raise ValueError("Invalid or stale calibration report conversion.json") from None

    for name, expected in pins.items():
        if not reopen(stage, {name: expected}):
            raise ValueError(f"Missing or changed calibration evidence: {name}")
    return digest


def _replacement(root: Path) -> dict:
    stage = calibration(root)
    try:
        raw = confined_path(stage, "replacement.json").read_bytes()
        if sha256(raw).hexdigest() != os.environ.get("PIP_REPLACEMENT"):
            raise ValueError
        record = json.loads(raw)
        if not isinstance(record, dict):
            raise ValueError
    except (OSError, ValueError, RuntimeError):
        raise ValueError("Invalid or stale replacement.json") from None
    _conversion(root, approved(root), record)
    if not reopen(root, record["pins"]):
        raise ValueError("Stale replacement inputs")
    return record


def source(root: Path) -> None:
    revision = approved(root)
    stage = calibration(root)
    stage.mkdir()
    project = stage/"Study"
    for folder in ("Assets", "Packages", "ProjectSettings"):
        shutil.copytree(root/"Study"/folder, project/folder)
    editor = project/"Assets/Editor"
    if (editor/"PipStudy.cs").read_bytes() != (SCRIPTS/"Editor/PipStudy.cs").read_bytes():
        raise ValueError("Importer drift")
    script = editor/"PipStudy.cs"
    script.write_text(script.read_text().replace("static Model Inspect", "public static Model Inspect"))
    shutil.copyfile(SCRIPTS/"Editor/CreativeFixture.cs", editor/"CreativeFixture.cs")
    invoke(project, "batch", stage/"batch.log")
    model = json.loads((root/"model.json").read_bytes())
    cfg = json.loads(PROFILE.read_bytes())
    results = {}
    for key in ("material", "texture", "shader", "binding", "positions", "corrected"):
        errors = compare(model, json.loads((stage/(key+".json")).read_bytes()), cfg)
        if (key == "corrected" and errors) or (key != "corrected" and key not in errors):
            raise ValueError((key, errors))
        results[key] = errors
    if approved(root) != revision:
        raise ValueError("Review changed")
    files = [p.name for p in stage.iterdir() if p.suffix in (".png", ".json")]
    report = dict(review=revision, results=results, pins=manifest(stage, files))
    (stage/"conversion.json").write_text(json.dumps(report, sort_keys=True))
    print(results, manifest(stage, ["conversion.json"]))


def motion(root: Path) -> None:
    stage = calibration(root)
    _conversion(root, approved(root))
    rig = manifest(root, ["model.json"])["model.json"]
    cfg = json.loads(PROFILE.read_bytes())
    expected = json.loads((root/"review.json").read_bytes())["model.json"]
    results = sample_motion(stage, cfg, rig, expected)
    (stage/"motion.json").write_text(json.dumps(dict(rig=rig, results=results)))
    print(results, manifest(stage, ["motion.json"]))


def media(root: Path) -> None:
    from unity_coder.adapters.character_media import cue, playback, produce

    revision = approved(root)
    stage = calibration(root)
    motion(root)
    folder = stage/"sound"
    folder.mkdir()
    project = folder/"Study"
    for name in ("Assets", "Packages", "ProjectSettings"):
        shutil.copytree(root/"Study"/name, project/name)
    assets = project/"Assets"
    cfg = json.loads(PROFILE.read_bytes())
    grants = {("local-tone", "pcm16"), ("blender", "png"), ("blender", "pip-1")}
    pins = json.loads((root/"review.json").read_bytes())

    def allowed(provider: str, fmt: str) -> bool:
        return (provider, fmt) in grants and approved(root) == revision

    for fmt, name in (("png", "palette.png"), ("pip-1", "model.json")):
        produce("blender", fmt, cfg, allowed, lambda: (assets/"Resources"/name).read_bytes(),
                lambda data: sha256(data).hexdigest() == pins[name])
    data = produce("local-tone", "pcm16", cfg, allowed, lambda: cue(cfg),
                   lambda raw: raw == cue(cfg))
    (assets/"Resources/cue.wav").write_bytes(data)
    shutil.copyfile(SCRIPTS/"PipCue.cs", assets/"PipCue.cs")
    shutil.copyfile(SCRIPTS/"Editor/SoundProbe.cs", assets/"Editor/CreativeFixture.cs")
    _conversion(root, revision)
    invoke(project, "live", folder/"audio.log")
    result = json.loads((folder/"live.txt").read_bytes())
    print(result)
    if not playback(data, cfg, result["onset"], result["duration"], result["peak"]):
        raise ValueError("Audio output outside limits")
    print(manifest(folder, ["Study/Assets/Resources/cue.wav", "live.txt"]))


def plan(root: Path, *, check: bool = False) -> Presentation | None:
    """Freeze the proposed replacement without modifying the scene."""
    from unity_coder.adapters.character_media import playback
    from unity_coder.core.contracts import ArtifactRef
    from unity_coder.core.presentation import ArtistAsset

    revision = approved(root)
    stage = calibration(root)
    cfg = json.loads(PROFILE.read_bytes())
    sound = stage/"sound"
    audio = json.loads((sound/"live.txt").read_bytes())
    cue_file = sound/"Study/Assets/Resources/cue.wav"
    if not playback(cue_file.read_bytes(), cfg, audio["onset"], audio["duration"], audio["peak"]):
        raise ValueError("Unqualified sound")
    digest = _conversion(root, revision)
    timeline = json.loads((stage/"motion.json").read_bytes())
    if (timeline["results"]["wave"]
            or timeline["rig"] != sha256((root/"model.json").read_bytes()).hexdigest()):
        raise ValueError("Unqualified replacement")
    files = ["review.json", "direction.png", "placeholder.png"]
    files.extend(p.relative_to(root).as_posix() for p in sorted((root/"Study/Assets").rglob("*"))
                 if p.is_file())
    files.extend(f"{stage.name}/{name}" for name in ("conversion.json", "motion.json",
                 "sound/live.txt", "sound/Study/Assets/Resources/cue.wav"))
    pins = manifest(root, files)
    if pins[f"{stage.name}/conversion.json"] != digest:
        raise ValueError("Changed conversion.json")
    scene = "Study/Assets/Study.unity"
    prefab = "Study/Assets/Pip.prefab"
    asset = ArtistAsset("Pip", prefab, "Greeting", "direction.png", (960, 600), False,
                        ("en", "de"), ("pip-1",), (scene,), ("verified wave and cue",))
    baseline = Presentation(revision, tuple(ArtifactRef(k, v) for k, v in pins.items()),
                            (), (scene,), (), (asset,), (prefab,), "Retain Presenter and inactive capsule")
    baseline.validate(root)
    try:
        baseline.replacement("Pip", separate_change=True, references_preserved=True,
                             compatible=True, reviewed=False)
    except ValueError:
        pass
    else:
        raise ValueError("Unapproved replacement allowed")
    if check:
        return baseline
    with (stage/"replacement.json").open("x") as out:
        json.dump(dict(identity=baseline.identity, pins=pins), out, sort_keys=True)
    print(baseline.identity, manifest(stage, ["replacement.json"]))


def successor(root: Path) -> Path:
    name = os.environ["PIP_RUN"]
    if not name.isalnum():
        raise ValueError("Invalid successor")
    return calibration(root)/name


def assemble(root: Path) -> None:
    from unity_coder.adapters.unity import UnityAdapter
    from unity_coder.character_integration import integrate
    from unity_coder.core.production_artifacts import Artifact, Registry
    from unity_coder.core.resource_admission import Pool

    stage = calibration(root)
    target = successor(root)
    record = _replacement(root)
    baseline = plan(root, check=True)
    data = (stage/"replacement.json").read_bytes()
    digest = sha256(data).hexdigest()
    if (baseline is None or digest != os.environ.get("PIP_REPLACEMENT") or baseline.identity != record["identity"]
            or not reopen(root, record["pins"]) or target.exists()):
        raise ValueError("Missing replacement authority, drift or occupied target")
    baseline.replacement("Pip", separate_change=True, references_preserved=True,
                         compatible=True, reviewed=True)
    target.mkdir()
    project = target/"Study"
    scene = "Assets/Study.unity"
    key = UnityAdapter().normalise_path("Study/"+scene)
    pool = Pool(root, lambda: {"slots": 1}, {})
    grant = {("host", "initialize"), ("host", "publish"), ("integrator", "bind"),
             ("host", "bind"), ("integrator", "consume")}
    registry = Registry(target, key, lambda r: (r.unit, r.operation) in grant,
                        lambda a: a.evidence == digest and reopen(root, record["pins"]))
    registry.initialize()

    def publish(name, raw, dependencies):
        item = Artifact(name, "host", sha256(raw).hexdigest(), "pip-1", dependencies,
                        ("conversion", "motion", "playback"), ("private only",), digest)
        return registry.publish(item, raw)

    components = tuple(publish(k, (stage/k).read_bytes(), ())
                       for k in ("conversion.json", "motion.json", "sound/live.txt"))
    bundle = publish("replacement", data, components)

    def allowed(pin):
        baseline.validate(root)
        return pin == bundle and _replacement(root) == record

    def write(item, content):
        if content != data:
            raise ValueError("Wrong package")
        for name in ("Assets", "Packages", "ProjectSettings"):
            shutil.copytree(root/"Study"/name, project/name)
        if not reopen(target, {k:v for k,v in record["pins"].items() if k.startswith("Study/")}):
            raise ValueError("Copied asset drift")
        assets = project/"Assets"
        for file in ("PipPanel.cs", "PipCue.cs"):
            shutil.copyfile(SCRIPTS/file, assets/file)
        shutil.copyfile(SCRIPTS/"Editor/Assemble.cs", assets/"Editor/CreativeFixture.cs")
        shutil.copyfile(stage/"sound/Study/Assets/Resources/cue.wav", assets/"Resources/cue.wav")
        _replacement(root)
        invoke(project, "batch", target/"assembly.log")
        _replacement(root)
        refs = (target/"references.txt").read_text(encoding="utf-8-sig").splitlines()
        if len(set(refs)) != 3 or any(not s.startswith("GlobalObjectId_V1-") for s in refs):
            raise ValueError("Missing reference evidence")
        files = sorted(p.relative_to(target).as_posix() for p in assets.rglob("*") if p.is_file())
        raw = json.dumps(manifest(target, files+["references.txt", "Study/Packages/manifest.json"]),
                          sort_keys=True).encode()
        (target/"candidate.json").write_bytes(raw)
        return raw

    def verify(raw):
        pins = json.loads(raw)
        return (reopen(target, pins) and pins["Study/"+scene] != record["pins"]["Study/"+scene]
                and all(pins[k] == v for k, v in record["pins"].items()
                        if k.startswith("Study/Assets/") and k != "Study/"+scene))

    identity = integrate(registry, pool, key, bundle, allowed, write, verify)
    (target/"candidate.sha256").write_text(identity)
    print(identity)


def candidate(root: Path) -> str:
    target = successor(root)
    _replacement(root)
    identity = manifest(target, ["candidate.json"])["candidate.json"]
    if ((target/"candidate.sha256").read_text() != identity
            or not reopen(target, json.loads((target/"candidate.json").read_bytes()))):
        raise ValueError("Stale candidate or replacement")
    return identity


def build_identity(directory: Path) -> str:
    """Include scene data, managed assemblies and runtime dependencies."""
    digest = sha256()
    files = sorted(path for path in directory.rglob("*") if path.is_file())
    if not files or not (directory/"Preview.exe").is_file():
        raise ValueError("Missing build")
    for path in files:
        digest.update(path.relative_to(directory).as_posix().encode()+b"\0"+sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def exercise(root: Path, mode: str) -> None:
    import subprocess
    from uuid import uuid4

    target = successor(root)
    project = target/"Study"
    identity = candidate(root)
    launch = uuid4().hex
    if list(target.glob(mode+"-*")) or (target/(mode+".txt")).exists():
        raise ValueError("Occupied capture folder")
    if mode == "player":
        (target/"build").mkdir()
        invoke(project, "build", target/"build.log")
        exe = target/"build/Preview.exe"
        build = build_identity(target/"build")
    else:
        build = identity
    if candidate(root) != identity:
        raise ValueError("Candidate changed before launch")
    with (target/(mode+".launch")).open("x") as file:
        file.write(build+"\n"+launch+"\n")
    if mode == "player":
        proc = subprocess.Popen([exe, "-screen-fullscreen", "0", "-screen-width", "960",
                                 "-screen-height", "600", "-logFile", target/"player.log"])
        (target/"pid.txt").write_text(str(proc.pid))
        if proc.wait(timeout=120):
            raise ValueError("Player failed")
    else:
        invoke(project, "live", target/"live.log")
    if (target/(mode+".txt")).read_text() != "complete" or candidate(root) != identity:
        raise ValueError("Incomplete exercise")
    print(mode, identity, build, launch, flush=True)


def scene(root: Path) -> None:
    for mode in ("live", "player"):
        exercise(root, mode)
    audit(root, fresh=True)


def audit(root: Path, *, fresh: bool = False) -> None:
    """Bind completed local exercises to immutable host receipts and replay them."""
    from dataclasses import asdict
    from unity_coder.adapters.character_media import playback
    from unity_coder.adapters.unity.character_preview import check_capture
    from unity_coder.adapters.unity.creative_tools import observe
    from unity_coder.core.creative_tools import Execution, Operation
    from unity_coder.core.tool_sessions import Session

    target = successor(root)
    identity = candidate(root)
    cfg = json.loads(PROFILE.read_bytes())
    cue = (target/"Study/Assets/Resources/cue.wav").read_bytes()
    book = target/"handoff.json"
    if fresh and book.exists():
        raise ValueError("Occupied handoff")
    if not fresh:
        raw_book = book.read_bytes()
        if sha256(raw_book).hexdigest() != os.environ.get("PIP_HANDOFF"):
            raise ValueError("Handoff does not match the host record")
        prior = json.loads(raw_book)
        if prior["candidate"] != identity or not reopen(target, prior["files"]):
            raise ValueError("Stale evidence")
    files = ["candidate.json", "candidate.sha256", "references.txt", "pid.txt"]
    receipts = []
    sessions = set()
    failures = {"binding": ["binding", "interaction"], "overflow": ["overflow", "label"],
                "occlusion": ["occluded"]}
    for mode in ("live", "player"):
        editor = mode == "live"
        origin = target/("Study/Assets" if editor else "build/Preview_Data")
        build, launch = (target/(mode+".launch")).read_text().splitlines()
        expected = identity if editor else build_identity(target/"build")
        if not editor:
            print("Full player build", expected)
        # Replay a pinned early fixture only after its entire build tree has been checked.
        if not fresh and not editor and build != expected:
            retained = {name for name in prior["files"] if name.startswith("build/")}
            current = {p.relative_to(target).as_posix() for p in (target/"build").rglob("*") if p.is_file()}
            if not retained or retained != current:
                raise ValueError("Incomplete legacy build evidence")
            expected = sha256((target/"build/Preview.exe").read_bytes()+
                              (origin/"globalgamemanagers").read_bytes()).hexdigest()
        if build != expected or launch in sessions or (target/(mode+".txt")).read_text() != "complete":
            raise ValueError("Incompatible launch")
        sessions.add(launch)
        log = (target/(mode+".log")).read_text(encoding="utf8", errors="replace")
        if editor and ("BatchMode: 0" not in log or str(target/"Study") not in log):
            raise ValueError("Wrong Editor")
        files.extend(mode+s for s in (".launch", ".log", ".txt"))
        if editor:
            processes = {json.loads(line[6:])["processId"] for line in log.splitlines()
                         if line.startswith('##utp:{"type":"EditorInfo"')}
            if len(processes) != 1:
                raise ValueError("Ambiguous Editor process")
            pid = processes.pop()
        else:
            pid = int((target/"pid.txt").read_text())
        for name in (*failures, "0rest", "0greet", "0loop", "1rest", "1greet", "1loop"):
            stem = mode+"-"+name
            row = json.loads((target/(stem+".json")).read_bytes())
            if (Path(row["origin"]).resolve() != origin or row["mode"] != mode
                    or pid <= 0 or row["pid"] != pid or row["version"] != "6000.7.0f1"):
                raise ValueError("Foreign process")
            locale = "en" if name == "binding" or name.startswith("0") else "de"
            state = "greet" if name.endswith("greet") else "rest"
            loop = name.endswith("loop")
            errors = check_capture(cfg, build, launch, "Assets/Study.unity", locale, state, row, loop=loop)
            if errors != failures.get(name, []):
                raise ValueError((stem, errors))
            index = cfg["times"].index(row["time"])
            if abs(row["angle"]-cfg["angles"][index]) > cfg["angleTolerance"]:
                raise ValueError("Invalid pose")
            if loop:
                audio = row["audio"]
                if not playback(cue, cfg, audio["onset"], audio["duration"], audio["peak"]):
                    raise ValueError((stem, audio))
                print(stem, audio)
            session = Session("framework", target.name, launch, str(pid), identity)
            actual = Session("framework", target.name, row["session"], str(row["pid"]), identity)
            for ext in (".json", ".png"):
                output = stem+ext
                raw = (target/output).read_bytes()
                if ext == ".png" and (not raw.startswith(b"\x89PNG\r\n\x1a\n")
                        or raw[16:24] != b"\x00\x00\x03\xc0\x00\x00\x02\x58"):
                    raise ValueError("Invalid capture")
                op = Operation("Pip", mode, target.name, identity, launch, "6000.7.0f1", build,
                               output, os.environ["PIP_REPLACEMENT"], "Unity", "private", 1)
                fact = Execution(op, str(pid), row["version"], sha256(raw).hexdigest(), "ok")
                receipt = observe(op, session, actual, raw, row["version"], output, records=(fact,))
                receipts.append(asdict(receipt))
                files.append(output)
    files.extend(["build.log", "assembly.log"])
    files.extend(p.relative_to(target).as_posix() for p in sorted((target/"build").rglob("*")) if p.is_file())
    result = dict(schema=1, candidate=identity, review=approved(root), replacement=os.environ["PIP_REPLACEMENT"],
                  receipts=receipts, files=manifest(target, files), faults=failures,
                  regions=dict(button=[602,320,234,62], face=[203,129,208,129]),
                  times=cfg["times"], event=cfg["event"], duration=cfg["duration"])
    if candidate(root) != identity:
        raise ValueError("Candidate changed during audit")
    if not fresh:
        if prior != result:
            raise ValueError("Replay differs")
    else:
        with book.open("x") as stream:
            json.dump(result, stream, sort_keys=True)
    pins = manifest(target, ["handoff.json"])
    if fresh:
        register_preview(root, target, result, pins["handoff.json"])
    print(identity, pins)


def register_preview(root: Path, target: Path, content: dict, digest: str) -> None:
    """Register a new production handoff. Historical audit never calls this."""
    from unity_coder.adapters.unity import UnityAdapter
    from unity_coder.production_retention import Store

    stage = calibration(root)
    if (json.loads(confined_path(target, "handoff.json").read_bytes()) !=
            json.loads(json.dumps(content)) or content["review"] != approved(root)
            or content["replacement"] != os.environ["PIP_REPLACEMENT"]):
        raise ValueError("Mismatched publication record")
    prefix = target.relative_to(root).as_posix()
    store = Store(root, "character-preview", target.name, UnityAdapter(),
                  lambda action, subject: action == "register" and subject == digest,
                  lambda _: None, actor="preview-host")
    expected = {"review.json": approved(root),
                f"{stage.name}/replacement.json": content["replacement"],
                f"{prefix}/candidate.json": content["candidate"],
                f"{prefix}/handoff.json": digest}
    for folder, pins in (
        (root, json.loads((root/"review.json").read_bytes())),
        (root, _replacement(root)["pins"]),
        (stage, json.loads((stage/"conversion.json").read_bytes())["pins"]),
        (target, json.loads((target/"candidate.json").read_bytes())),
        (target, content["files"]),
    ):
        for name, checksum in pins.items():
            key = (folder/name).relative_to(root).as_posix()
            if expected.setdefault(key, checksum) != checksum:
                raise ValueError("Conflicting preview provenance")
    if not reopen(root, expected):
        raise ValueError("Stale handoff dependencies")
    store.register(digest, {k: "evidence" for k in expected}, "preview", expected=expected)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=["explore", "inspect", "source", "motion", "media", "plan", "assemble", "scene", "audit"])
    args = parser.parse_args()
    root = Path(os.environ["PREVIEW_PRIVATE"]).resolve()
    available = {"explore": explore, "inspect": inspect, "source": source, "motion": motion, "media": media, "plan": plan, "assemble": assemble, "scene": scene, "audit": audit}
    available[args.operation](root)


if __name__ == "__main__":
    main()
