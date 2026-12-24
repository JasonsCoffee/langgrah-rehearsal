"""Engine-independent checks for a host-bound review."""
from collections.abc import Callable
from contextlib import AbstractContextManager
from dataclasses import dataclass
import json
import math
from pathlib import Path

import re
from typing import TYPE_CHECKING

from .storage import atomic_write, file_guard

if TYPE_CHECKING:
    from .asset_index import Asset
    from .contracts import Contract


def capacity(report: dict) -> dict:
    return {**report["resources"], "provider_quota": report["provider_quota"]}


def compatible(left: dict | None, right: dict | None) -> bool:
    if not left or not right:
        return False
    return (all(row.get("candidate") and re.fullmatch("[a-f0-9]{64}", row.get("digest") or "")
                for row in (left, right))
            and all(left.get(k) is not None and left[k] == right.get(k)
                    for k in ("asset", "host", "locale", "size", "time", "state", "camera"))
            and isinstance(left["time"], (int, float)) and math.isfinite(left["time"]))


def gaps(policy: dict, trace: dict) -> list[str]:
    missing = []
    steps = ("preview", "confirm", "alternative", "cancel", "restart")
    for h in policy["hosts"]:
        for lang in policy["locales"]:
            key = h+lang
            rows = trace.get(key, [])
            if len(rows) != len(steps):
                missing.append(key+" incomplete")
            missing.extend(key+" "+name for name, ok in zip(steps, rows) if ok is not True)
    return missing


def route(graph: dict[str, list[str]], changed: set[str], integrate: set[str],
          verify: set[str]) -> dict[str, str]:
    from graphlib import TopologicalSorter
    if not (changed | integrate | verify) <= graph.keys():
        raise ValueError("Unknown consumer")
    plan = {}
    for unit in TopologicalSorter(graph).static_order():
        if unit not in graph:
            raise ValueError("Missing input")
        if unit not in changed and all(plan[x] == "preserve" for x in graph[unit]):
            plan[unit] = "preserve"
        else:
            plan[unit] = "verify" if unit in verify else "integrate" if unit in integrate else "revise"
    return plan


def affected_work(contract: "Contract", previous: dict[str, "Asset"], current: dict[str, "Asset"],
                  consumers: dict[str, set[str]], changed: set[str]) -> dict[str, str]:
    """Include both asset dependencies and participants in shared contract tests."""
    from .asset_index import closure, impact
    from .integration import invalidate_dependents
    direct = set(changed)
    reasons = impact(previous, current)
    for key in previous.keys() | current.keys():
        if key in current and closure(current, key)[1]:
            raise ValueError("Resolve uncertain dependency before reuse")
        if key in reasons:
            if not consumers.get(key):
                raise ValueError("Resolve consumer ownership before reuse")
            direct.update(consumers[key])
    active = {unit.id: unit.id for unit in contract.units if unit.status == "active"}
    kept = invalidate_dependents(contract, tuple(sorted(direct)), active)
    return {unit: "unchanged" if unit in kept else "direct change" if unit in direct
            else "dependency or shared test" for unit in active}


def framing(policy: dict, before: dict, after: dict) -> list[str]:
    errors = []
    for row in (before, after):
        if (not math.isfinite(row["height"]) or row["height"] <= 0
                or not row["margin"] >= policy["marginPixels"] or not math.isfinite(row["margin"])
                or len(row["contact"]) != 2
                or any(not abs(v) <= policy["contactMetres"] for v in row["contact"])):
            errors.append("bounds or contact")
    if errors:
        return errors
    lo, hi = policy["gain"]
    if not lo-1e-9 <= after["height"]/before["height"]-1 <= hi+1e-9:
        errors.append("height")
    for key in ("left", "right"):
        if (len(before[key]) != 2 or len(after[key]) != 2
                or not math.dist(before[key], after[key]) <= policy["footPixels"]):
            errors.append(key)
    return errors


@dataclass(frozen=True)
class Eligibility:
    scope: dict
    ready: bool


class Decisions:
    """Only the host resolves identities and determines eligibility."""
    def __init__(self, root: Path, current: Callable[[], dict | Eligibility],
                 authenticate: Callable[[str], str | None]):
        self.root, self.current, self.authenticate = root, current, authenticate

    def guard(self) -> AbstractContextManager[None]:
        """Eligibility publishers and decisions must use this same per-run guard."""
        return file_guard(self.root, "review.guard")

    def _matches(self, scope: dict, approval: bool) -> bool:
        state = self.current()
        if isinstance(state, Eligibility):
            return state.scope == scope and (not approval or state.ready is True)
        # Compatibility for scope-only callers. Operational hosts supply Eligibility.
        return state == scope

    def history(self) -> list[dict]:
        path = self.root/"decisions.json"
        return json.loads(path.read_bytes()) if path.exists() else []

    def complete(self, scope: dict) -> bool:
        with self.guard():
            actions = {r["action"] for r in self.history() if r["scope"] == scope}
            return ({"behavior", "visual"} <= actions
                    and not actions.intersection({"reject", "request_changes"})
                    and self._matches(scope, True))

    def record(self, scope: dict, action: str, operation: str, note: str, ready: bool) -> dict:
        if (action not in {"behavior","visual","defer","reject","request_changes"}
                or not re.fullmatch("[A-Za-z0-9_-]{1,96}", operation)
                or not isinstance(note, str) or len(note) > 400
                or any(not scope.get(k) for k in ("run","revision","candidate","evidence","policy","reference"))):
            raise ValueError("Invalid scope")
        approval = action in {"behavior", "visual"}
        with self.guard():
            actor = self.authenticate(action)
            if not actor or not self._matches(scope, approval):
                raise ValueError("Refresh review authority")
            if approval:
                if ready is not True:
                    raise ValueError("Outstanding mandatory evidence")
            elif not note.strip():
                raise ValueError("Explain the limitation or direction")
            rows = self.history()
            entry = dict(scope=scope.copy(), actor=actor, operation=operation, action=action, note=note)
            def revalidate() -> None:
                if not self._matches(scope, approval) or self.authenticate(action) != actor:
                    raise ValueError("Stale decision")

            for row in rows:
                if row["operation"] == operation:
                    if entry == row:
                        revalidate()
                        return row
                    raise ValueError("Conflicting operation")
                if row["scope"] == scope and row["action"] in ("request_changes","reject"):
                    raise ValueError("Direction closed")
            revalidate()
            atomic_write(self.root, "decisions.json", json.dumps(rows+[entry], sort_keys=True).encode())
            return entry
