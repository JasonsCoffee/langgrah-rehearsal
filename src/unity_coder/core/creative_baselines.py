"""Creative direction is conjunctive across applicable scopes."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Direction:
    scope: str
    revision: str
    allowed: tuple[str, ...]


def resolve(chain: tuple[Direction, ...], style: str) -> tuple[str, ...] | None:
    if tuple(item.scope for item in chain) != ("game", "module", "feature", "family"):
        return None
    if style and all(item.revision and style in item.allowed for item in chain):
        return tuple(item.revision for item in chain)
    return None


def eligible(approval: tuple[str, ...] | None, purpose: str, *, independent: bool = False,
             limits: tuple[int, ...] = (), demand: tuple[int, ...] = ()) -> bool:
    if purpose == "placeholder":
        return independent is True
    if purpose == "explore":
        return (len(limits) == len(demand) == 3
                and all(type(i) is int for i in (*limits, *demand))
                and all(0 <= x <= y for x, y in zip(demand, limits))
                and min(demand[:2]) > 0)
    return purpose == "final" and bool(approval) and all(approval)


def affected_checks(scope: str, consumers: dict[str, list[str] | None]) -> tuple[str, ...]:
    if None in consumers.values():
        return tuple(sorted(consumers))
    seen = {scope}
    while True:
        added = {k for k, edges in consumers.items() if seen.intersection(edges or ())} - seen
        if not added:
            return tuple(sorted(seen - {scope}))
        seen.update(added)
