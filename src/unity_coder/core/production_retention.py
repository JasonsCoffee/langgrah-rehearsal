"""Portable production inventory and conservative retention decisions."""
from collections import Counter
from hashlib import sha256
import json
import re


def encode(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def identity(value: object) -> str:
    return sha256(encode(value)).hexdigest()


def check_digest(value: str) -> None:
    if not isinstance(value, str) or not re.fullmatch("[0-9a-f]{64}", value):
        raise ValueError("Invalid retention digest")


def closure(records: dict, revision: str) -> set[str]:
    pending = [revision]
    seen = set()
    while pending:
        key = pending.pop()
        if key not in records:
            raise ValueError("Unresolved production reference")
        if key not in seen:
            seen.add(key)
            pending.extend(records[key]["refs"])
    return seen


def tiers(state: dict) -> dict[str, str]:
    records = state["records"]
    permanent, historical = set(), set()
    for event in state["decisions"].values():
        dependencies = closure(records, event["revision"])
        if event["accepted"]:
            permanent.update(dependencies)
        else:
            historical.add(event["revision"])
    return {key: "permanent" if key in permanent else "historical" if key in historical
            else "operational" for key in records}


def classify(kind: str, owned: bool, revision_tier: str) -> str:
    if kind in {"ledger", "approval", "baseline"}:
        return "permanent"
    if kind in {"checkpoint", "reservation", "hold"}:
        return "operational"
    if kind == "scratch" and owned and revision_tier == "operational":
        return "disposable"
    return revision_tier


def usage(rows: list[dict]) -> dict:
    """Logical attribution can overlap. Count each physical location once."""
    seen = set()
    totals = Counter()
    groups: dict[str, dict[str, int]] = {}
    for row in rows:
        size = row["size"]
        totals["logical"] += size
        group = groups.setdefault(row["revision"], {})
        group[row["tier"]] = group.get(row["tier"], 0) + size
        if row["physical_id"] is None:
            totals["unknown"] += 1
        elif row["physical_id"] in seen:
            totals["shared"] += size
        else:
            seen.add(row["physical_id"])
            totals["physical"] += size
            totals["eligible" if not row["reason"] else "protected"] += size
    return {key: totals[key] for key in
            ("logical", "physical", "shared", "protected", "eligible", "unknown")} | {"groups": groups}
