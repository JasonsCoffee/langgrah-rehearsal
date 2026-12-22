"""Immutable verification requirements and candidate-specific blocking verdicts."""
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from hashlib import sha256
import json


@dataclass(frozen=True)
class FrozenChecks:
    raw: bytes
    digest: str


@dataclass(frozen=True)
class Verdict:
    passed: bool
    final: bool
    blocked: tuple[str, ...]
    inconclusive: tuple[str, ...]


def freeze(checks: list[dict], policy: dict) -> FrozenChecks:
    identities = [policy.get(k) for k in ("reviewer", "author", "test_author", "model", "review_model")]
    if (not all(isinstance(s, str) and s.strip() for s in identities)
            or identities[0] in identities[1:3] or identities[3] == identities[4]):
        raise ValueError("Independent verification review required")
    ids = set()
    levels = set()
    for row in checks:
        if any(not isinstance(row.get(k), str) or not row[k].strip()
               for k in ("id", "scenario", "rubric", "capture", "evidence")):
            raise ValueError("Missing check provenance")
        name = row["id"]
        if (name in ids or type(row.get("level")) is not int
                or type(row.get("threshold")) not in (int, float)
                or type(row.get("manual")) is not bool or not isinstance(row.get("features"), list)
                or not row["features"] or not all(isinstance(f, str) and f for f in row["features"])):
            raise ValueError(f"Invalid verification obligation {name}")
        reason = row.get("exclude")
        if not isinstance(reason, str) or (reason and (
            not reason.strip() or policy.get("exclusions", {}).get(name) != reason
        )):
            raise ValueError(f"Exclusion lacks authority: {name}")
        levels.add(row["level"])
        ids.add(name)
    if levels != set(range(1, 8)) or not {"human-behavior", "human-visual"} <= {
        row["id"] for row in checks if row["level"] == 7
    }:
        raise ValueError("Every verification level needs an explicit disposition")
    normalized = [dict(row, features=sorted(set(row["features"]))) for row in checks]
    raw = json.dumps(sorted(normalized, key=lambda row: row["id"]), ensure_ascii=False,
                     allow_nan=False, sort_keys=True, separators=(",", ":")).encode()
    return FrozenChecks(raw, sha256(raw).hexdigest())


def evaluate(plan: FrozenChecks, evidence: Iterable[dict], candidate: str,
             trusted: Callable[[dict], bool], *, expected: str,
             impacted: set[str] | None = None, placeholder: bool = False) -> Verdict:
    """The host validates the full receipt, reviewer, grant, plan binding and evidence."""
    if not candidate or expected != plan.digest or sha256(plan.raw).hexdigest() != expected:
        return Verdict(False, False, ("binding",), ())
    checks = {row["id"]: row for row in json.loads(plan.raw)}
    required = set(checks) if impacted is None else set(impacted)
    if not required or not required <= checks.keys():
        return Verdict(False, False, ("scope",), ())
    records: dict[str, list[dict]] = {k: [] for k in required}
    blocked, uncertain = set(), set()
    for row in evidence:
        key = row.get("id")
        if not isinstance(key, str) or key not in required:
            blocked.add("unexpected")
            continue
        if (row.get("candidate") != candidate or not isinstance(row.get("evidence"), str)
                or not row["evidence"].strip() or not row.get("actor")
                or type(row.get("manual")) is not bool or trusted(dict(row)) is not True):
            blocked.add(key)
            continue
        records[key].append(row)
    for key, group in records.items():
        check = checks[key]
        regular = [r.get("verdict") for r in group if not r["manual"]]
        manual = [r.get("verdict") for r in group if r["manual"]]
        if "INCONCLUSIVE" in regular:
            uncertain.add(key)
        wanted = "NOT_APPLICABLE" if check["exclude"] else "PASS"
        if (regular == ["INCONCLUSIVE"] and check["manual"] and manual == ["PASS"]
                and wanted == "PASS" and check["level"] != 7):
            continue
        if regular != [wanted] or manual:
            blocked.add(key)
    if placeholder and impacted is None:
        blocked.add("placeholder")
    return Verdict(not blocked, impacted is None and not blocked,
                   tuple(sorted(blocked)), tuple(sorted(uncertain)))
