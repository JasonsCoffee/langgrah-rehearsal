"""Narrow local provider boundary and mono greeting cue."""
from collections.abc import Callable
from io import BytesIO
import math
import struct
import wave


def produce(provider: str, fmt: str, profile: dict, allowed: Callable[[str, str], bool],
            create: Callable[[], bytes], validate: Callable[[bytes], bool]) -> bytes:
    if not provider or fmt not in profile["formats"] or allowed(provider, fmt) is not True:
        raise ValueError("Unapproved provider or format")
    data = create()
    if not isinstance(data, bytes) or not data or validate(data) is not True:
        raise ValueError("Incompatible result")
    return data


def cue(profile: dict) -> bytes:
    rate = profile["rate"]
    frames = round(profile["duration"] * rate)
    out = BytesIO()
    with wave.open(out, "wb") as writer:
        writer.setparams((1, 2, rate, frames, "NONE", ""))
        for i in range(frames):
            phase = math.tau * 660 * i / rate
            tone = math.sin(phase) + .4 * math.sin(1.5 * phase)
            fade = min(1, i / 180, (frames-i) / 500)
            writer.writeframesraw(struct.pack("<h", round(6500 * tone * fade)))
    return out.getvalue()


def playback(data: bytes, profile: dict, onset: float, duration: float, peak: float) -> bool:
    tolerance = profile["timingTolerance"]
    return (data == cue(profile) and 0 < peak <= 1
            and abs(onset-profile["event"]) <= tolerance
            and abs(duration-profile["duration"]) <= tolerance)
