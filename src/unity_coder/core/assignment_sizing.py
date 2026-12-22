"""Pure preflight for host-owned limits and recorded attempt history."""
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Assessment:
    limits: tuple[str, ...]
    split: tuple[str, ...]
    candidate: str | None
    usage: tuple[int, int]
    demand: dict[str, int]

    @property
    def requires_approval(self) -> bool:
        return bool(self.limits)

    def dispatch(self, send: Callable[[], T]) -> T:
        if self.limits:
            raise ValueError(f"Replan or request authorization: {self.limits}")
        return send()


def _amount(n: int) -> int:
    if type(n) is not int or n < 0:
        raise ValueError("Invalid sizing input")
    return n


def assess(unit: dict, policy: dict, *, history: Sequence[dict] = ()) -> Assessment:
    """History is ordered, scoped to this assignment and retained by the host."""
    parts = tuple(unit["responsibilities"])
    if not parts or not all(isinstance(s, str) and s.strip() for s in parts):
        raise ValueError("Missing responsibility")
    demand = dict(unit["demand"], responsibilities=len(parts), dependencies=len(unit["needs"]))
    dimensions = {"input", "output", "tools", "verification", "risk", "repair",
                  "dependencies", "responsibilities"}
    if demand.keys() != dimensions:
        raise ValueError("Incomplete demand")
    caps = policy["limits"]
    limits = {key for key in dimensions if _amount(demand[key]) > _amount(caps[key])}
    if demand["output"] > 50_000:
        limits.add("output")
    usage = (sum(_amount(row["input"]) for row in history),
             sum(_amount(row["output"]) for row in history))
    for name, used in zip(("input", "output"), usage):
        if used + demand[name] > _amount(policy["allowances"][name]):
            limits.add(name)
    if len(history) + 1 + policy["allowances"]["review"] > policy["allowances"]["calls"]:
        limits.add("calls")
    bound = _amount(policy["attempts"])
    if not bound:
        raise ValueError("Missing attempt bound")
    recent = history[-bound:]
    candidate = history[-1]["candidate"] if history else None
    if len(recent) == bound and (
        all(r["outcome"] == "truncated" for r in recent)
        or all(r["outcome"] in ("stalled", "truncated", "failed") for r in recent)
        and all(r["candidate"] == candidate for r in recent)
    ):
        limits.add("no-progress")
    alternative = parts if len(parts) > 1 else (
        f"Extract a separately checked interface for {parts[0]}",
        f"Implement {parts[0]} against that interface",
    )
    return Assessment(tuple(sorted(limits)), alternative if limits else (), candidate, usage, demand)
