"""Opt-in demonstration on original, disposable inputs. No game project is accepted."""
import argparse
from dataclasses import asdict, replace
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
import shutil
from uuid import uuid4
import subprocess
import zlib

from unity_coder.adapters import creative_isolation as sandbox
from unity_coder.adapters.creative_sourcing import Icon, generate, png, validate
from unity_coder.adapters.unity import UnityAdapter
from unity_coder.adapters.unity.creative_tools import invoke, observe
from unity_coder.core.asset_index import Asset, AssetIndex
from unity_coder.core.authority import Denied
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.creative_baselines import Direction, eligible, resolve
from unity_coder.core.creative_tools import Execution, Operation, Receipt, bound
from unity_coder.core.ownership import confined_path
from unity_coder.core.production_scheduling import Job, Schedule
from unity_coder.core.resource_admission import Pool
from unity_coder.core.tool_sessions import Session
from unity_coder.creative_baselines import History
from unity_coder.creative_tools import local_account, perform, source
from unity_coder.production_assets import Library

ROOT = Path(__file__).resolve().parents[1]
FIX = json.loads((ROOT / "tests/fixtures/creative_tools.json").read_bytes())
VERSION = "6000.7.0f1"


def require(ok: bool, reason: str) -> None:
    if not ok:
        raise ValueError(reason)


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def isolation(root: Path) -> None:
    controls = FIX["isolation"]
    canary = root / "protected.txt"
    canary.write_text(controls["protected"])
    before = digest(canary.read_bytes())

    def section(tag: int, payload: bytes) -> bytes:
        return bytes([tag, len(payload)]) + payload

    def module(case: str) -> bytes:
        header = bytes.fromhex("0061736d01000000")
        types = section(1, bytes.fromhex("0160017f017f"))
        if case in {"write", "process", "network"}:
            name = case.encode()
            return header + types + section(2, b"\x01\x04host"+bytes([len(name)])+name+b"\0\0")
        body = bytes.fromhex({"timeout": "03400c000b", "memory": "410140001a",
                              "ok": "410041002d000041016a3a0000"}[case])
        if case == "memory":
            # The guest traps when growth fails. If it succeeds, the probe must fail.
            body = bytes.fromhex("41014000417f460440000b")
        body = b"\x00" + body + bytes.fromhex("20000b")
        return (header + types + section(3, b"\x01\x00") + section(5, b"\x01\x01\x01\x01")
                + section(7, b"\x02\x06memory\x02\x00\x09transform\x00\x00")
                + section(10, bytes([1, len(body)]) + body))

    sample, expected = controls["allowed"]
    require(sandbox.execute(module("ok"), bytes([sample])) == bytes([expected]), "transform")
    for case in controls["denied"]:
        binary = module(case)
        subprocess.run(["node", "-e", "new WebAssembly.Module(require('fs').readFileSync(0))"],
                       input=binary, check=True, timeout=5)
        try:
            sandbox.execute(binary, bytes([sample]), seconds=controls["seconds"])
        except subprocess.TimeoutExpired:
            require(case == "timeout", "unexpected timeout")
        except ValueError:
            require(case != "timeout", "expected termination by deadline")
        else:
            raise ValueError("limit not enforced: " + case)
        print("denied", case, digest(binary))
    require(before == digest(canary.read_bytes()), "protected file changed")
    require(sandbox.route(False, None) == "blocked", "missing isolation")
    print("transform", sample, expected, "protected", before)


def generators(root: Path, candidate: str) -> None:
    index = AssetIndex(root, ("fixture", "creative", "local"), UnityAdapter())
    original = root / "original.rgba"
    original.write_bytes(bytes([255, 255, 255, 255]))
    icon = Asset("original", "original", original.name, digest(original.read_bytes()),
                 digest(b"rgba8"), "icon", "small", "original", ("reuse",), True,
                 (("size", "1"),))
    generation = index.update([icon, replace(icon, id="restricted", native="other",
                                             path="other.rgba", rights=())])
    pool = Pool(root, lambda: {"slots": 1}, {})
    schedule = Schedule(pool, "fixture", candidate, lambda uid, *_: Job(uid, {"slots": 1}),
                        lambda job: None, lambda key: None, lambda job: None)
    ledger = BudgetLedger(root, "fixture", input_limit=1, output_limit=1,
                          max_cycles=1, max_added_units=1)
    ledger.begin_cycle(1, candidate, {"icon": ("icon",)})
    pins = set()
    def permit(req):
        return (req.destination == "local" and
                (req.resource in pins if req.operation == "work"
                 else req.operation in {"metadata", "reuse"} and req.unit == "original"))
    lib = Library(index, generation, permit, lambda a: a == icon, schedule,
                  lambda *_: b"", lambda *_: False, authorization_revision=lambda: ("demo", 1))
    choice = source(lib, "icon", "small", lambda: require(False, "generation on hit"))
    require(choice.action == "reuse" and choice.id == "original", "reuse")
    print("original reused, zero calls. No adaptation rights for large variant")
    require(eligible(None, "explore", limits=tuple(FIX["review"]["limits"]),
                     demand=(2, 120, 0)), "exploration limit")
    for name, color in [("python", (72, 220, 179)), ("node", (255, 179, 72))]:
        op = Operation("icon", "generate", root.name, candidate, "synthetic", VERSION,
                       digest(bytes(color)), "64x64-rgba", "exploration", name, "local", 1)
        pins.add(op.pin)
        item = source(lib, "icon", "large", lambda: perform(
            lib, op, local_account(ledger), lambda: generate(name, color)))
        pins.clear()
        (root / (name + ".json")).write_text(json.dumps(asdict(op)))
        (root / "Study/Assets" / (name + ".png")).write_bytes(png(item))
    print("local token usage", ledger.totals())


def consume(root: Path, op: Operation, records: tuple[Execution, ...]) -> bytes:
    """Return only the bytes checked against the host's current output record."""
    data = confined_path(root, op.outputs).read_bytes()
    raw = json.loads(confined_path(root, op.outputs + ".receipt").read_bytes())
    receipt = Receipt(actual=Operation(**raw.pop("actual")), **raw)
    require(bound(op, receipt, data, records), "unbound observation")
    return data


OUTPUTS = {"offline": ("offline.json",), "batch": ("batch.txt", "python.rgba", "node.rgba"),
           "live": ("live.txt", "Study/Assets/Study.unity"), "player": ("prior.png", "preview.png")}


def ledger_path(root: Path) -> Path:
    # Operator-provisioned directory, never supplied by the submitting worker.
    folder = Path(os.environ["CREATIVE_RECORDS"]).resolve(strict=True)
    require(folder.is_dir() and root != folder and root not in folder.parents
            and folder not in root.parents and ROOT not in (folder, *folder.parents),
            "use separate private host storage")
    return confined_path(folder, root.name + ".json")


def read_output(root: Path, mode: str, name: str) -> tuple[Operation, bytes]:
    require(name in OUTPUTS[mode], "unexpected output role")
    book = json.loads(ledger_path(root).read_bytes())
    require(book["schema"] == 1 and book["root"] == str(root), "different execution root")
    entries = [row for row in book["outputs"] if row["request"]["outputs"] == name]
    require(len(entries) == 1, "missing or ambiguous output")
    row = entries[0]
    request = Operation(**row["request"])
    require(request.mode == mode and request.project == root.name and request.inputs == book["inputs"]
            and request.candidate == book["candidate"] and request.session == book["launches"][mode]
            and request.environment == (platform.python_version() if mode == "offline" else VERSION),
            "inactive observation")
    fields = row["execution"]
    fact = Execution(actual=Operation(**fields.pop("actual")), **fields)
    require(fact.version == request.environment, "unsupported tool version")
    return request, consume(root, request, (fact,))


def replay(root: Path) -> None:
    for mode, names in OUTPUTS.items():
        for name in names:
            request, data = read_output(root, mode, name)
            print(mode, request.session, name, digest(data))


def capture(root: Path, mode: str, launch: str, snapshot: bytes) -> tuple[Session, str, str, dict[str, str]]:
    project = root / "Study"
    assets = project / "Assets"
    if mode == "offline":
        (root / "offline.json").write_bytes(snapshot)
        identity = (assets / "Resources/Identity.txt").read_text()
        session = Session("framework", root.name, launch, digest(snapshot), identity)
        return session, "offline", platform.python_version(), {"offline.json": digest(snapshot)}

    (assets / "Resources/Launch.txt").write_text(launch)
    if mode == "player":
        (root / "build").mkdir()
        invoke(project, "build", root / "build.log")
        player = subprocess.Popen([str(root / "build/Preview.exe"), "-screen-fullscreen", "0",
                                   "-screen-width", "800", "-screen-height", "480",
                                   "-logFile", str(root / "player.log")])
        require(player.wait(timeout=120) == 0, "player exit")
    else:
        invoke(project, mode, root / (mode+".log"))

    report = (root / (mode+".txt")).read_bytes()
    origin, version, pid, identity, observed, actual_mode, *details = report.decode("utf-8-sig").splitlines()
    expected = root / "build/Preview_Data" if mode == "player" else assets
    require(Path(origin).resolve() == expected and int(pid) > 0 and version == VERSION
            and observed == launch and actual_mode == mode, "foreign execution")
    if mode == "player":
        require(int(pid) == player.pid and len(details) == 2, "foreign player")
        hashes = dict(zip(OUTPUTS["player"], (value.lower() for value in details), strict=True))
    else:
        log = (root / (mode+".log")).read_text(encoding="utf8", errors="replace")
        require(("BatchMode: " + ("1" if mode == "batch" else "0")) in log
                and str(project) in log, "wrong editor mode or project")
        require(details == (["two sprites imported"] if mode == "batch" else ["Study scene saved"]),
                "incomplete editor result")
        hashes = {mode+".txt": digest(report)}
        for output in OUTPUTS[mode][1:]:
            hashes[output] = digest(confined_path(root, output).read_bytes())
    return Session("framework", root.name, observed, pid, identity), actual_mode, version, hashes


def observation(root: Path) -> None:
    require(not ledger_path(root).exists() and not any(root.iterdir()), "fresh observation required")
    project = root / "Study"
    assets = project / "Assets"
    for folder in ("Assets/Editor", "Assets/Resources", "ProjectSettings", "Packages"):
        (project / folder).mkdir(parents=True)
    for name in ("Editor/CreativeFixture.cs", "Preview.cs"):
        shutil.copyfile(ROOT / "scripts/creative_fixture" / name, assets / name)
    (project / "ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: " + VERSION + "\n")
    deps = {"com.unity.modules." + k: "1.0.0" for k in ["imageconversion", "screencapture"]}
    (project / "Packages/manifest.json").write_text(json.dumps({"dependencies": deps}))
    candidate = digest((assets / "Preview.cs").read_bytes() +
                       (assets / "Editor/CreativeFixture.cs").read_bytes() + root.name.encode())
    (assets / "Resources/Identity.txt").write_text(candidate)
    generators(root, candidate)
    snapshot = {p.relative_to(project).as_posix(): digest(p.read_bytes())
                for p in project.rglob("*") if p.is_file()}
    evidence = json.dumps(snapshot, sort_keys=True).encode()
    pin = digest(evidence)
    launches = {key: uuid4().hex for key in OUTPUTS}
    rows = []
    for mode in FIX["observation"]["modes"]:
        print("start", mode, flush=True)
        version = platform.python_version() if mode == "offline" else VERSION
        requests = {name: Operation("icon", mode, root.name, candidate, launches[mode], version,
                                    pin, name, "exploration", "fixture", "local", 1)
                    for name in OUTPUTS[mode]}
        actual, observed_mode, observed_version, hashes = capture(root, mode, launches[mode], evidence)
        expected = Session("framework", root.name, launches[mode], actual.process, candidate)
        require(hashes.keys() == requests.keys(), "incomplete outputs")
        for name, fingerprint in hashes.items():
            request = requests[name]
            completed = Operation("icon", observed_mode, actual.project, actual.revision,
                                  actual.identity, observed_version, pin, name,
                                  "exploration", "fixture", "local", 1)
            fact = Execution(completed, actual.process, observed_version, fingerprint, "ok")
            data = confined_path(root, name).read_bytes()
            result = observe(request, expected, actual, data, observed_version, name, records=(fact,))
            with confined_path(root, name + ".receipt").open("x") as stream:
                json.dump(asdict(result), stream)
            rows.append({"request": asdict(request), "execution": asdict(fact)})
            try:
                observe(request, expected, replace(actual, identity="foreign"), data,
                        observed_version, name, records=(fact,))
            except ValueError:
                print("verified", mode, actual.process, name, result.digest, "foreign rejected", flush=True)
            else:
                raise ValueError("foreign capture accepted")
    with ledger_path(root).open("x") as stream:
        json.dump(dict(schema=1, root=str(root), inputs=pin, candidate=candidate,
                       launches=launches, outputs=rows), stream)
    replay(root)


def sourcing(root: Path) -> None:
    fixture = FIX["sourcing"]
    batch, _ = read_output(root, "batch", "batch.txt")
    _, raw = read_output(root, "offline", "offline.json")
    require(batch.inputs == digest(raw), "stale batch")
    snapshot = json.loads(raw)
    for name, color in [("python", (72, 220, 179)), ("node", (255, 179, 72))]:
        op = Operation(**json.loads((root / (name+".json")).read_bytes()))
        path = root / "Study/Assets" / (name+".png")
        data = path.read_bytes()
        require(digest(data) == snapshot["Assets/"+name+".png"] and op.inputs == digest(bytes(color))
                and op.project == root.name and op.candidate == batch.candidate
                and op.provider == name and op.destination == "local", "changed source")
        # Fixture encoders emit one unfiltered RGBA8 image data chunk.
        size = int.from_bytes(data[33:37], "big")
        rows = zlib.decompress(data[41:41+size])
        require(len(rows) == 64*257 and not any(rows[::257]), "unexpected scanlines")
        pixels = b"".join(rows[i+1:i+257] for i in range(0, len(rows), 257))
        item = Icon(name, "original", "rgba8", 64, 64, (0, 0, 64, 64), pixels)
        require(png(item) == data and all(pixels[i:i+3] == bytes(color)
                                         for i in range(0, len(pixels), 4)), "pixel mismatch")
        _, alpha = read_output(root, "batch", name+".rgba")
        top_first = b"".join(alpha[i:i+64] for i in reversed(range(0, len(alpha), 64)))
        validate(op, item, tuple(fixture["size"]), tuple(fixture["slice"]),
                 lambda x: x.pixels[3::4] == top_first)
        print(name, item.rights, item.format, item.slice, digest(path.read_bytes()), "import verified")


def review(root: Path, promotion: bool, prior: bool) -> None:
    chain = tuple(Direction(scope, scope+"1", ("mint",))
                  for scope in ("game", "module", "feature", "family"))
    print("inherited", resolve(chain, "mint"), "amber", resolve(chain, "amber"),
          "placeholder", eligible(None, "placeholder", independent=True))
    capture, data = read_output(root, "player", "prior.png" if prior else "preview.png")
    # Decisions are supplied by the trusted operator, never by the guest or renderer.
    def decision(token: str, key: str) -> str | None:
        return "owner" if token and token == key else None
    graph = {"hud": ["icon"], "menu": ["hud"], "audio": []}
    history = History(root, decision, lambda: graph)
    history.source("icon", (root / "original.rgba").read_bytes())
    revisions = history.state()["renders"].get("icon", [])
    require(len(revisions) == (0 if prior else 1), "unexpected comparison history")
    variations = ("mint",) if prior else ("mint", "amber")
    proposal = history.plan("icon", data, capture.candidate,
                            ("game1", "module1", "feature1", "family1"), variations)
    print("scope", proposal.scope, "variation", variations,
          "impact", proposal.affected, "promotion", proposal.promotion)
    print("direction", proposal.pin, "preview", digest(data))
    if promotion:
        try:
            history.promote(proposal, "worker")
        except Denied:
            print("worker refused")
        else:
            raise ValueError("worker promotion")
        require(proposal.pin in history.state()["approvals"], "direction pending")
        print("impact", proposal.affected, "promotion", proposal.promotion)
        token = os.getenv("CREATIVE_PROMOTION")
        if token:
            history.promote(proposal, token)
            print("stale", history.state()["stale"])
    elif os.getenv("CREATIVE_DIRECTION"):
        history.approve(proposal, os.environ["CREATIVE_DIRECTION"])
        print("direction recorded")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=["replay", "isolation", "observation", "sourcing", "review"])
    parser.add_argument("--promotion", action="store_true")
    parser.add_argument("--prior", action="store_true", help="review initial mint-only capture")
    args = parser.parse_args()
    folder = Path(os.environ["CREATIVE_PRIVATE"]).resolve()
    require(ROOT not in (folder, *folder.parents) and folder.is_dir(), "use an external folder")
    if args.case == "replay":
        replay(folder)
    elif args.case == "review":
        review(folder, args.promotion, args.prior)
    elif args.case == "observation":
        require(not any(k in os.environ for k in ("CREATIVE_PROMOTION", "CREATIVE_DIRECTION")),
                "Keep review inputs out of tool environments")
        observation(folder)
    elif args.case == "isolation":
        isolation(folder)
    else:
        sourcing(folder)
