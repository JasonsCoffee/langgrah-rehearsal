"""Evaluate a sampled greeting against the frozen rig and timeline."""
from collections.abc import Sequence
from math import isfinite


def faults(samples: Sequence[dict], profile: dict, rig: str, expected: str) -> list[tuple[str, float]]:
    if not expected or rig != expected:
        return [("rig", 0)]
    times = profile["times"]
    if len(samples) != len(times) or not times or len(profile["angles"]) != len(times):
        return [("samples", 0)]
    errors = []
    for row, t, angle in zip(samples, times, profile["angles"], strict=True):
        if row.get("bone") != "Arm":
            errors.append(("bone", t))
        if row.get("event") is not (t == profile["event"]):
            errors.append(("event", t))
        for channel, target, limit in (
            ("time", t, profile["timingTolerance"]), ("foot", 0, profile["contact"]),
            ("root", 0, profile["displacement"]), ("angle", angle, profile["angleTolerance"]),
        ):
            value = row.get(channel)
            if type(value) not in (float, int) or not isfinite(value) or abs(value-target) > limit:
                errors.append((channel, t))
    return errors
