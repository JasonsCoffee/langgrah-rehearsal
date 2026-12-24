"""Host-specific capture validation for the disposable study."""
from hashlib import sha256
import json
from pathlib import Path
from struct import unpack

from ...core.creative_tools import Execution, Operation
from ...core.tool_sessions import Session
from .creative_tools import observe


def linked(expected: dict[str, str], files: dict[str, bytes]) -> bool:
    return (set(expected) == {"png", "raw", "measurements"}
            and expected == {k: sha256(v).hexdigest() for k, v in files.items()})


def rgb(raw: bytes, width: int, height: int, digest: str) -> bytes:
    stride = width*3
    if min(width, height) <= 0 or len(raw) != stride*height or sha256(raw).hexdigest() != digest:
        raise ValueError("Invalid RGB frame")
    return b"".join(raw[i:i+stride] for i in range(len(raw)-stride, -1, -stride))


def sample(target: Path, run: dict, policy: dict, locale: str, index: int) -> tuple[dict, dict, bytes]:
    """Reconstruct a frame only from an already reopened session manifest."""
    stem = locale+str(index)
    host, session, revision = run["host"], run["session"], run["candidate"]
    names = dict(png=stem+".png", raw=stem+".rgb", measurements=stem+".json")
    pins = {k: run["files"][name] for k, name in names.items()}
    files = {k: (target/session/name).read_bytes() for k, name in names.items()}
    if not linked(pins, files) or run["operation"] != "capture":
        raise ValueError("Invalid capture files")
    row = json.loads(files["measurements"])
    origin = target/("Study/Assets" if host == "live" else "build/Preview_Data")
    if (Path(row["origin"]).resolve() != origin or row["version"] != "6000.7.0f1"
            or row["device"] != policy["performance"]["device"] or row["api"] != policy["performance"]["api"]
            or row["pid"] != run["pid"] or files["png"][:8] != b"\x89PNG\r\n\x1a\n"
            or unpack(">II", files["png"][16:24]) != tuple(policy["resolution"])):
        raise ValueError("Foreign render")
    expected = Session("framework", target.name, session, str(run["pid"]), revision)
    actual = Session("framework", target.name, row["session"], str(row["pid"]), row["candidate"])
    for key, name in names.items():
        request = Operation("Pip", host, target.name, revision, session, "6000.7.0f1", run["build"],
                            name, policy["reference"]["handoff"], "Unity", "private", 1)
        fact = Execution(request, str(row["pid"]), row["version"], pins[key], "ok")
        observe(request, expected, actual, files[key], row["version"], name, records=(fact,))
    raw = rgb(files["raw"], *policy["resolution"], pins["raw"])
    t = policy["times"][index]
    identity = {k: run[k] for k in ("candidate", "build", "host", "session")}
    identity.update({k: policy[k] for k in ("scene", "camera", "ortho", "seed", "resolution",
                                            "color", "lighting", "render")})
    identity.update(locale=locale, time=t, state="rest" if t in (0, 2) else "greet")
    row.update(digest=sha256(raw).hexdigest(), camera=[round(v, 5) for v in row["camera"]],
               ortho=round(row["ortho"], 5))
    if any(row.get(k) != v for k, v in identity.items()):
        raise ValueError("Unexpected frame conditions")
    return identity, row, raw
