"""Blocking checks on pinned RGB samples and motion in physical units."""
from hashlib import sha256
from math import isfinite


def number(value: object) -> bool:
    return type(value) in (float, int) and isfinite(value)


def cue(profile: dict, onset: float, duration: float) -> bool:
    return (number(onset) and number(duration)
            and abs(onset-profile["event"]) <= profile["maxCueError"]
            and abs(duration-profile["cueSeconds"]) <= profile["maxDurationError"])


def timeline(profile: dict, rows: list[dict]) -> dict:
    failures = {}
    markers = []
    previous = set()
    for row, expected, angle in zip(rows, profile["times"], profile["angles"], strict=True):
        if (not all(number(row.get(k)) for k in ("time", "left", "right", "root", "angle"))
                or abs(row["time"]-expected) > profile["maxTimeError"]
                or type(row.get("event")) is not bool):
            raise ValueError("Unaligned sample")
        t = row["time"]
        if row["event"]:
            markers.append(t)
        current = set()
        for key, limit, base in (("left", "maxContactMetres", 0), ("right", "maxContactMetres", 0),
                                 ("root", "maxRootMetres", 0), ("angle", "maxAngleError", angle)):
            deviation = row[key]-base
            if abs(deviation) <= profile[limit]:
                continue
            current.add(key)
            if key in previous:
                last = failures[key][-1]
                last[1] = t
                last[2] = max(last[2], deviation, key=abs)
            else:
                failures.setdefault(key, []).append([t, t, deviation])
        previous = current
    if len(markers) != 1 or abs(markers[0]-profile["event"]) > profile["maxCueError"]:
        failures["event"] = markers
    return failures


def _check(profile: dict, pins: dict, row: dict, data: bytes) -> None:
    for key in ("host", "build", "candidate", "session", "state", "locale", "time", "scene",
                "resolution", "camera", "ortho", "lighting", "seed", "render", "color"):
        if key not in pins or row.get(key) != pins[key] or pins[key] != profile.get(key, pins[key]):
            raise ValueError("Incompatible " + key)
    w, h = profile["resolution"]
    if (pins["host"] not in profile["hosts"] or pins["locale"] not in profile["locales"]
            or pins["time"] not in profile["times"] or len(data) != w*h*3
            or row.get("digest") != sha256(data).hexdigest()):
        raise ValueError("Frame or profile mismatch")


def compare(profile: dict, reference: dict, before: dict, original: bytes,
            candidate: dict, after: dict, observed: bytes) -> dict:
    _check(profile, reference, before, original)
    _check(profile, candidate, after, observed)
    if (candidate["session"] == reference["session"] or reference.keys() != candidate.keys()
            or any(candidate[k] != v for k, v in reference.items()
                   if k not in {"session", "build", "candidate"})):
        raise ValueError("Incompatible pair")
    diff = bytes(abs(a-b) for a, b in zip(original, observed, strict=True))
    similarity = 1-sum(diff)/(255*len(diff))
    regions = {}
    failed = []
    width, height = profile["resolution"]
    for name, (x, y, w, h) in profile["regions"].items():
        if min(w, h) <= 0 or min(x, y) < 0 or x+w > width or y+h > height:
            raise ValueError("Invalid region")
        offsets = (3*(j*width+i) for j in range(y, y+h) for i in range(x, x+w))
        regions[name] = sum(max(diff[i:i+3]) > profile["pixelThreshold"] for i in offsets)/(w*h)
        if regions[name] > profile["maxChangedFraction"][name]:
            failed.append(name)
    coverage = 1-regions["face"]
    if coverage < profile["minFaceCoverage"]:
        failed.append("coverage")
    x, y, w, h = profile["regions"]["action"]
    glyph = after.get("glyph", [])
    if len(glyph) != 4 or not all(map(number, glyph)):
        raise ValueError("Invalid glyph")
    a, b, c, d = glyph
    slack = profile["textSlackPx"]
    if min(c, d) <= 0 or max(x-a, y-b, a+c-x-w, b+d-y-h) > slack:
        failed.append("overflow")
    for key in ("binding", "interaction"):
        if after.get(key) is not True:
            failed.append(key)
    if after.get("label") != profile["labels"][candidate["locale"]]:
        failed.append("label")
    if similarity < profile["globalMinSimilarity"]:
        failed.append("global")
    return dict(similarity=similarity, coverage=coverage, regions=regions, failures=failed,
                originals=[before["digest"], after["digest"]], sessions=[reference["session"],
                candidate["session"]], thresholds=profile["maxChangedFraction"])
