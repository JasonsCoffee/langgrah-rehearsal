"""Private integrated study. Supply host grants outside the checkout."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
from uuid import UUID, uuid4

import verify_character_preview as prior
from unity_coder.adapters.unity import UnityAdapter
from unity_coder.adapters.unity.creative_tools import invoke
from unity_coder.character_integration import integrate
from unity_coder.core.authority import Authority, Request
from unity_coder.core.production_artifacts import Artifact, Registry
from unity_coder.core.resource_admission import Pool

FIX = Path(__file__).resolve().parent/"integrated_fixture"
PROFILE = FIX.parents[1]/"tests/fixtures/integrated_media.json"


def digest(raw: bytes) -> str:
    return sha256(raw).hexdigest()


def put(path: Path, data: dict) -> str:
    raw = json.dumps(data, sort_keys=True, allow_nan=False).encode()
    with path.open("xb") as handle:
        handle.write(raw)
    return digest(raw)


def tree(directory: Path) -> dict:
    return {p.relative_to(directory).as_posix(): digest(p.read_bytes())
            for p in sorted(directory.rglob("*")) if p.is_file()}


def source(project: Path) -> bytes:
    return json.dumps({k: tree(project/k) for k in ("Assets", "Packages", "ProjectSettings")},
                      sort_keys=True).encode()


def stage(root: Path, target: Path, original: Path, pool: Pool, faulty: bool,
          fixtures: Path = FIX, prefab: bytes | None = None) -> None:
    project = target/"Study"
    target.mkdir()
    key = UnityAdapter().normalise_path("Study/Assets/Study.unity")
    handoff = os.environ["PIP_HANDOFF"]
    allowed = {("host", "initialize"), ("host", "publish"), ("integrator", "bind"),
               ("host", "bind"), ("integrator", "consume")}
    registry = Registry(target, key, lambda req: (req.unit, req.operation) in allowed,
                        lambda item: item.evidence == handoff)
    registry.initialize()
    raw = (original/"handoff.json").read_bytes()
    item = Artifact("baseline", "host", digest(raw), "pip-1", (), ("audit",), ("private",), handoff)
    pin = registry.publish(item, raw)

    def write(_, data):
        if digest(data) != handoff:
            raise ValueError("Baseline changed")
        for name in ("Assets", "Packages", "ProjectSettings"):
            shutil.copytree(original/"Study"/name, project/name)
        assets = project/"Assets"
        if prefab is not None:
            (assets/"Pip.prefab").write_bytes(prefab)
        panel = assets/"PipPanel.cs"
        text = panel.read_text().split("    IEnumerator Start()")[0]
        text = text.replace("public class PipPanel", "public partial class PipPanel")
        text = text.replace("602,402,234,46", "602,450,234,38")
        text = text[:text.index("        if(!automated && Input")] + text[text.index("        if(!running) return;"):]
        panel.write_text(text+"}\n")
        for file in ("Journey.cs", "Measure.cs"):
            code = (fixtures/file).read_text()
            if not faulty:
                code = code.replace("trial=int.Parse(args[4]);", "trial=0;")
            (assets/file).write_text(code)
        (target/"build").mkdir()
        invoke(project, "build", target/"build.log")
        return source(project)

    def verify(data):
        return (data == source(project) and (project/"Assets/Study.unity").read_bytes()
                == (original/"Study/Assets/Study.unity").read_bytes())

    identity = integrate(registry, pool, key, pin,
                         lambda p: p == pin and prior.candidate(root) == original_id(),
                         write, verify)
    record = dict(candidate=identity, player=prior.build_identity(target/"build"), live=identity,
                  profile=digest(PROFILE.read_bytes()), handoff=handoff, faulty=faulty,
                  scene=digest((project/"Assets/Study.unity").read_bytes()))
    print(record, put(target/"host.json", record), flush=True)


def original_id() -> str:
    return json.loads(PROFILE.read_bytes())["reference"]["candidate"]


def confirm(target: Path, host_pin: str = '') -> dict:
    raw = (target/"host.json").read_bytes()
    cfg = json.loads(raw)
    if (digest(raw) != (host_pin or os.environ["MEDIA_HOST"]) or cfg["profile"] != digest(PROFILE.read_bytes())
            or cfg["handoff"] != os.environ["PIP_HANDOFF"]
            or cfg["candidate"] != digest(source(target/"Study"))
            or cfg["player"] != prior.build_identity(target/"build")):
        raise ValueError("Changed host")
    return cfg


def run(target: Path, host: str, operation: str, trial: int, lang: int, store: str) -> tuple[str, str]:
    cfg = confirm(target)
    if trial and not cfg["faulty"]:
        raise ValueError("Trial disabled")
    session = uuid4().hex
    output = target/session
    output.mkdir()
    launch = target/"execute.txt"
    done = target/(host+".txt")
    if done.exists():
        raise ValueError("Reconcile pending launch")
    with launch.open("x") as file:
        file.write("\n".join([cfg[host], cfg["candidate"], session, operation, str(trial), str(lang), store]))
    log = output/"host.log"
    if host == "live":
        invoke(target/"Study", "live", log)
        lines = log.read_text(errors="replace").splitlines()
        ids = {json.loads(line[6:])["processId"] for line in lines
               if line.startswith('##utp:{"type":"EditorInfo"')}
        if len(ids) != 1 or not any(str(target/"Study") in line for line in lines):
            raise ValueError("Ambiguous Editor")
        pid = ids.pop()
    else:
        proc = subprocess.Popen([target/"build/Preview.exe", "-screen-fullscreen", "0",
                                 "-screen-width", "960", "-screen-height", "600", "-logFile", log])
        if proc.wait(timeout=120):
            raise ValueError("Player failed")
        pid = proc.pid
    if done.read_text() != session or int((output/"pid.txt").read_text()) != pid:
        raise ValueError("Unbound launch")
    done.rename(output/"done.txt")
    launch.rename(output/"request.txt")
    if (output/"error.txt").exists():
        raise ValueError((output/"error.txt").read_text())
    confirm(target)
    record = dict(schema=1, session=session, host=host, pid=pid, files=tree(output),
                  candidate=cfg["candidate"], build=cfg[host], operation=operation,
                  trial=trial, lang=lang, store=store)
    seal = put(target/(session+".json"), record)
    print(host, operation, session, seal, flush=True)
    return session, seal


def replay(target: Path, session: str, seal: str, host_pin: str = "") -> dict:
    cfg = confirm(target, host_pin)
    if UUID(session).hex != session:
        raise ValueError("Invalid session")
    raw = (target/(session+".json")).read_bytes()
    row = json.loads(raw)
    if (digest(raw) != seal or row["schema"] != 1 or row["session"] != session
            or row["candidate"] != cfg["candidate"] or row["build"] != cfg[row["host"]]
            or row["files"] != tree(target/session)):
        raise ValueError("Stale session")
    return row


def pointer(path: Path, rectangles: list[list[int]]) -> None:
    events = (path/"events.txt").read_text().splitlines()
    last = -1
    for i, (line, rect) in enumerate(zip(events, rectangles, strict=True), 1):
        seq, px, py, frame = map(float, line.replace(",", ".").split())
        x, y, w, h = rect
        if not (seq == i and frame > last and x <= px < x+w and y <= py < y+h):
            raise ValueError("Inconclusive pointer")
        last = frame


def journey(target: Path, host: str, profile: dict) -> dict:
    from unity_coder.core.integrated_journey import journeys
    cfg = confirm(target)
    launches, rows, receipts = {}, [], []
    for index, lang in enumerate(profile["locales"]):
        store = uuid4().hex
        state = target/(store+".txt")
        if state.exists():
            raise ValueError("Occupied store")
        sessions = []
        for op in ("journey", "restart"):
            session, seal = run(target, host, op, 0, index, store)
            receipt = replay(target, session, seal)
            sessions.append(session)
            receipts.append([session, seal])
            folder = target/session
            if state.read_text() != "wave":
                raise ValueError("Wrong stored state")
            if op == "journey":
                pointer(folder, [profile["controls"][k] for k in ("preview", "confirm", "preview", "cancel")])
            for i in (range(4) if op == "journey" else [4]):
                raw = json.loads((folder/f"{i}.json").read_bytes())
                if (raw["pid"] != receipt["pid"] or raw["session"] != session
                        or raw["locale"] != lang or raw["stored"] != ("rest" if i == 0 else "wave")
                        or raw["clicks"] != (i+1 if i < 4 else 0)):
                    raise ValueError("Input or persistence mismatch")
                rows.append(dict(host=host, locale=lang, session=session, pid=raw["pid"], run=sessions[0],
                                 store=store, event=session+str(i), method="pointer", delivered=True,
                                 candidate=receipt["candidate"], build=receipt["build"], initial="rest",
                                 step=profile["journey"]["steps"][i], pending=raw["pending"] or None,
                                 display=raw["display"], confirmed=raw["confirmed"]))
        launches[host+lang] = dict(run=sessions[0], store=store, sessions=sessions,
                                   events=[sessions[int(i == 4)]+str(i) for i in range(5)])
    failures = journeys(dict(profile, hosts=[host], launches=launches), cfg["candidate"], cfg, rows)
    return dict(failures=failures, rows=rows, launches=launches, receipts=receipts)


def timing(target: Path, host: str, profile: dict, trial: int, size_index: int = 0) -> dict:
    from unity_coder.core.integrated_journey import measured
    if trial not in (0, 5):
        raise ValueError("Wrong timing workload")
    cfg = confirm(target)
    session, seal = run(target, host, "performance", trial, size_index, uuid4().hex)
    row = replay(target, session, seal)
    raw = json.loads((target/session/"timing.json").read_bytes())
    policy = profile["performance"]
    if ([raw["width"], raw["height"]] != profile["resolution"] or raw["shadows"] or raw["msaa"]
            or row["trial"] != trial or row["operation"] != "performance"
            or any(name.endswith((".png", ".rgb")) for name in row["files"])):
        raise ValueError("Invalid performance configuration")
    expected = dict(policy, session=session, host=host, build=cfg[host], candidate=cfg["candidate"],
                    capture=False, trial="stall" if trial else "normal")
    samples = raw["samples"]
    actual = expected | {key: raw[key] for key in ("device", "api", "fps", "vsync", "warmup")}
    actual["samples"] = [samples[:policy["frames"]], samples[policy["frames"]:]]
    return dict(measured(policy, expected, actual), conditions=expected, receipts=[[session, seal]])


def compare_runs(reference: Path, target: Path, control: dict, run_record: dict,
                 profile: dict, destination: Path, *, repeat: bool) -> dict:
    """Admit only independently replayed runs. Never use trial labels for detection."""
    from unity_coder.adapters.unity.integrated_media import sample
    from unity_coder.core.integrated_comparison import compare, timeline, cue
    if (control["host"] != run_record["host"] or control["session"] == run_record["session"]
            or (repeat and control["build"] != run_record["build"])):
        raise ValueError("Incompatible controls")
    destination.mkdir()
    reports = {}
    rects = [profile["controls"]["preview"] for _ in profile["locales"]]
    for folder, row in ((reference, control), (target, run_record)):
        pointer(folder/row["session"], rects)
    for locale in profile["locales"]:
        frames, measurements = [], []
        for index in range(len(profile["times"])):
            before = sample(reference, control, profile, locale, index)
            after = sample(target, run_record, profile, locale, index)
            outcome = compare(profile, *before, *after)
            if repeat and outcome["similarity"] < profile["repeatMinSimilarity"]:
                outcome["failures"].append("repeat")
            if before[2] != after[2]:
                diff = bytes(abs(a-b) for a,b in zip(before[2], after[2], strict=True))
                name = locale+str(index)+".ppm"
                w, h = profile["resolution"]
                raw = f"P6\n{w} {h}\n255\n".encode()+diff
                (destination/name).write_bytes(raw)
                outcome["difference"] = [name, digest(raw)]
            frames.append(outcome)
            measurements.append(after[1])
        motion = timeline(profile, measurements)
        audio = measurements[-1]["audio"]
        sound = cue(profile, audio["onset"], audio["duration"]) and audio["peak"] > 0
        reports[locale] = dict(frames=frames, motion=motion, sound=sound,
                               passed=sound and not motion and not any(f["failures"] for f in frames))
    return dict(schema=1, reference=control["session"], session=run_record["session"],
                candidate=run_record["candidate"], build=run_record["build"], host=run_record["host"],
                locales=reports, passed=all(item["passed"] for item in reports.values()))


def score(target: Path, args: argparse.Namespace) -> None:
    private = target.parent
    reference = private/args.reference
    if not args.reference.isalnum() or reference.resolve().parent != private:
        raise ValueError("Invalid reference")
    expected = os.environ["MEDIA_REFERENCE"]
    if not args.control or not args.receipt or args.control[1] != expected:
        raise ValueError("Owner reference required")
    control = replay(reference, *args.control, host_pin=os.environ["MEDIA_REFERENCE_HOST"])
    if control["trial"] != 0:
        raise ValueError("Reference cannot be a fault trial")
    actual = replay(target, *args.receipt)
    destination = private/uuid4().hex
    result = compare_runs(reference, target, control, actual, json.loads(PROFILE.read_bytes()),
                          destination, repeat=reference == target and actual["trial"] == 0)
    replay(reference, *args.control, host_pin=os.environ["MEDIA_REFERENCE_HOST"])
    replay(target, *args.receipt)
    print(destination.name, put(destination/"report.json", result), result["passed"])


def review_packet(authority: Authority, request: Request, evidence: dict[str, str],
                  private: Path, candidates: tuple[str, str], rubric: dict, expected: str) -> str:
    """The caller supplies an enrolled mandate and a separately approved disclosure list."""
    from unity_coder.core.authority import Material
    from unity_coder.core.ownership import confined_path
    if (request.role != "judge" or request.operation != "send" or not evidence
            or len(set(candidates)) != 2 or not all(candidates)
            or any(digest(confined_path(private, k).read_bytes()) != v for k, v in evidence.items())):
        raise ValueError("Review inputs unavailable")
    payload = dict(criteria=rubric, candidate=candidates, evidence=evidence,
                   spec="Rank both. Report mandatory failures independently of preference.")
    parts = []
    for key, value in payload.items():
        text = json.dumps({key: value}, sort_keys=True)+"\n"
        parts.append(Material(key, text, digest(text.encode()), True))
    packet = authority.packet(request, parts)
    if digest(packet.encode()) != expected:
        raise ValueError("Changed disclosure scope")
    authority.require(request, operation_id="final", identity=expected, consume=True)
    return packet


def decision_report(target: Path, scope: dict, votes: dict, checks: dict[str, bool],
                    evidence: dict[str, str], recommendation: bool) -> dict:
    """Reopen current inputs. The host authenticates owner votes outside candidate control."""
    from unity_coder.core.integrated_review import accepted
    from unity_coder.core.ownership import confined_path
    cfg = confirm(target)
    policy = json.loads(PROFILE.read_bytes())["rubric"]
    current = digest(json.dumps(evidence, sort_keys=True).encode())
    if (not evidence or scope["candidate"] != cfg["candidate"] or scope["evidence"] != current
            or scope["rubric"] != digest(json.dumps(policy, sort_keys=True).encode())
            or any(digest(confined_path(target.parent, k).read_bytes()) != v for k, v in evidence.items())):
        raise ValueError("Stale decision evidence")
    qualified = (recommendation is True and set(checks) == set(policy["mandatory"])
                 and all(v is True for v in checks.values()))
    completed = qualified and accepted(dict(scope, eligible=qualified), votes, "complete")
    return dict(eligible=qualified, completed=completed, delivery=False)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(required=True, dest="op")
    for op in ("preflight", "stage", "capture", "replay", "score", "journey", "performance"):
        sub = commands.add_parser(op)
        sub.add_argument("name")
        sub.add_argument("--host", choices=["live", "player"], default="player")
        sub.add_argument("--faulty", action="store_true")
        sub.add_argument("--trial", type=int, choices=range(6), default=0)
        sub.add_argument("--receipt", nargs=2)
        if op == "score":
            sub.add_argument("--control", nargs=2, required=True)
            sub.add_argument("--reference", required=True)
    args = parser.parse_args()
    root = Path(os.environ["PREVIEW_PRIVATE"]).resolve()
    private = Path(os.environ["MEDIA_PRIVATE"]).resolve()
    if (os.environ.get("MEDIA_GRANT") != "pip-local-v1" or not args.name.isalnum()
            or private.parent != root.parent or private == root or private.name != "im1"):
        raise ValueError("Private grant required")
    prior.audit(root)
    original = prior.successor(root)
    if (prior.candidate(root) != original_id()
            or json.loads(PROFILE.read_bytes())["reference"]["handoff"] != os.environ["PIP_HANDOFF"]):
        raise ValueError("Original changed")
    private.mkdir(exist_ok=True)
    target = private/args.name
    if target.resolve().parent != private:
        raise ValueError("Foreign target")
    pool = Pool(private, lambda: {"slots": 1}, {})
    if args.op == "stage":
        stage(root, target, original, pool, args.faulty)
    elif args.op == "score":
        score(target, args)
    elif args.op == "replay":
        print(replay(target, *args.receipt)["session"])
    elif args.op != "preflight":
        claim = pool.acquire("media", {"slots": 1}, ("Study/Assets/Study.unity",))
        try:
            profile = json.loads(PROFILE.read_bytes())
            if args.op == "capture":
                if args.trial == 5:
                    raise ValueError("Wrong capture trial")
                run(target, args.host, args.op, args.trial, 0, uuid4().hex)
            else:
                report = (journey(target, args.host, profile) if args.op == "journey"
                          else timing(target, args.host, profile, args.trial))
                path = target/(args.op+"-"+uuid4().hex+".json")
                print(path.name, put(path, report), report.get("failures"), report.get("p95"))
        finally:
            pool.release(claim)


if __name__ == "__main__":
    main()
