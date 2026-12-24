"""Portable source and measured, corner-expanded import checks."""
from collections.abc import Mapping, Sequence
from hashlib import sha256
import math
from pathlib import Path

from .ownership import confined_path


def manifest(root: Path, paths: Sequence[str]) -> dict[str, str]:
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("Missing or repeated component")
    result = {}
    for name in paths:
        raw = confined_path(root, name).read_bytes()
        if not raw:
            raise ValueError("Empty component " + name)
        result[name] = sha256(raw).hexdigest()
    return result


def reopen(root: Path, pins: Mapping[str, str]) -> bool:
    try:
        return manifest(root, tuple(pins)) == pins
    except (ValueError, OSError):
        return False


def _valid(model: dict, profile: dict) -> set[str]:
    defects = set()
    for key in ("material", "texture"):
        if not isinstance(model.get(key), str) or not model[key].strip():
            defects.add(key)
    if model.get("binding") is not True:
        defects.add("binding")
    if model.get("shader") != profile["shader"]:
        defects.add("shader")
    n, t = model.get("vertices"), model.get("triangles")
    if type(n) is not int or n < 3 or type(t) is not int or t < 1:
        return defects | {"vertices", "triangles"}
    bones = model.get("rig")
    if (not isinstance(bones, list) or not bones or not all(isinstance(b, str) and b for b in bones)
            or len(set(bones)) != len(bones)):
        return defects | {"rig"}
    sizes = dict(uv=2*n, normals=3*n, weights=n, positions=3*n, indices=3*t,
                 parents=len(bones), rest=3*len(bones), bounds=6)
    for key, size in sizes.items():
        a = model.get(key)
        if (not isinstance(a, list) or len(a) != size
                or any(type(x) not in (int, float) or not math.isfinite(x) for x in a)):
            defects.add(key)
    if defects.intersection(sizes):
        return defects
    for key, limit in (("indices", n), ("weights", len(bones))):
        if any(type(i) is not int or not 0 <= i < limit for i in model[key]):
            defects.add(key)
    if any(type(p) is not int or not (p == -1 if i == 0 else 0 <= p < i)
           for i, p in enumerate(model["parents"])):
        defects.add("parents")
    if any(abs(math.hypot(*model["normals"][i:i+3])-1) > profile["normalTolerance"]
           for i in range(0, n*3, 3)):
        defects.add("normals")
    expected = [fn(model["positions"][i::3]) for fn in (min, max) for i in range(3)]
    if any(abs(a-b) > profile["boundsTolerance"] for a, b in zip(expected, model["bounds"])):
        defects.add("bounds")
    return defects


def compare(source: dict, imported: dict, profile: dict) -> list[str]:
    """Both measurements use the same axes, triangle order and rigid skin convention."""
    errors = _valid(source, profile) | _valid(imported, profile)
    for key in ("vertices", "triangles", "indices", "weights", "parents", "rig",
                "texture", "shader", "binding", "material"):
        if source.get(key) != imported.get(key):
            errors.add(key)
    for key, tolerance in (("positions", "boundsTolerance"), ("uv", "uvTolerance"),
                           ("normals", "normalTolerance"), ("bounds", "boundsTolerance"),
                           ("rest", "boundsTolerance")):
        if key in errors:
            continue
        left, right = source.get(key), imported.get(key)
        if (not isinstance(left, list) or not isinstance(right, list) or len(left) != len(right)
                or any(abs(a-b) > profile[tolerance] for a, b in zip(left, right))):
            errors.add(key)
    return sorted(errors)
