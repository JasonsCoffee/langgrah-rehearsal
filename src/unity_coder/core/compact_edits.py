"""Validate replacements on original UTF-8 bytes before exposing any patch."""
from collections.abc import Mapping
from hashlib import sha256

from .model_workers import compact_response
from .ownership import PathRules, portable_path, within


def reconstruct(text: str, sources: Mapping[str, bytes], owned: tuple[str,...],
                stage: str, frozen: tuple[str,...], rules: PathRules,
                ranges: Mapping[str,tuple[int,int]]) -> tuple[dict[str,bytes],str]:
    edits, reason = compact_response(text)
    if stage not in ("green","refactor") or (not edits and stage != "refactor"):
        raise ValueError("Invalid compact stage")
    groups: dict[str,list[tuple[int,int,bytes]]] = {}
    aliases: dict[str,str] = {}
    for edit in edits:
        path = portable_path(edit["path"])
        key = rules.normalise_path(path)
        if (aliases.setdefault(key,path) != path or path not in owned or path not in sources
                or path not in ranges or any(within(path,p,rules) for p in frozen)):
            raise ValueError("Unavailable compact target")
        raw = sources[path]
        start,end = edit["start"],edit["end"]
        low,high = ranges[path]
        if (not 0 <= low <= start <= end <= high <= len(raw)
                or sha256(raw).hexdigest() != edit["source"]
                or sha256(raw[start:end]).hexdigest() != edit["expected"]):
            raise ValueError("Out of scope or stale edit")
        raw[:start].decode()
        raw[start:end].decode()
        raw[end:].decode()
        batch = groups.setdefault(path,[])
        if batch and (start < batch[-1][1] or start == batch[-1][0]):
            raise ValueError("Unordered, ambiguous or overlapping edits")
        batch.append((start,end,edit["replacement"].encode()))
    result = {}
    for path, batch in groups.items():
        data = bytearray(sources[path])
        for start,end,replacement in reversed(batch):
            data[start:end] = replacement
        result[path] = bytes(data)
    return result, reason
