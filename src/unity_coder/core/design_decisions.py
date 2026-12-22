"""Replay authenticated Harness history without conferring runtime authority."""
from dataclasses import dataclass

from .design_intent import Intent, extract
from .design_sources import Record


@dataclass(frozen=True)
class Model(Intent):
    history: tuple[Record, ...]
    decisions: dict[str, Record]
    approved: frozenset[str]
    excluded: frozenset[str]
    deferred: frozenset[str]
    conflicts: dict[str, tuple[Record, Record]]
    held: dict[str, str]


def _holds(view: Intent, approved: set[str], conflicts: dict) -> dict[str, str]:
    held = {key: "ambiguous identity" for key in view.ambiguous}
    held.update({key: "conflicting evidence" for key in conflicts})
    remaining = set(approved) - held.keys()
    ready = set()
    while remaining:
        unblocked = {k for k in remaining if ready.issuperset(view.items[k].needs)}
        if not unblocked:
            break
        ready.update(unblocked)
        remaining -= unblocked
    for key in sorted(remaining):
        held[key] = "unavailable or cyclic dependency: " + ", ".join(
            n for n in view.items[key].needs if n not in ready)
    return held


def reconcile(history: tuple[Record, ...], key: str) -> Model:
    """Consume a complete trusted Register.history(), never unverified observations."""
    view = None
    decisions = {}
    actions = {}
    bound = set()
    for index, record in enumerate(history):
        if record.kind == "decision":
            fields = record.fields()
            if fields["source"] != key:
                continue
            if view is None or fields["scope"] != view.scope:
                raise ValueError("Decision crosses design scope")
            for anchor, action in fields["actions"].items():
                decisions[anchor] = record
                actions[anchor] = action
                bound.add(anchor)
        elif record.key == key or (record.kind == "image" and view is not None):
            current = extract(history[:index + 1], key)
            if view is not None and current.scope != view.scope:
                raise ValueError("Changed design scope")
            if view is not None:
                bound = {a for a in bound if a in view.items and a in current.items
                         and view.items[a].meaning == current.items[a].meaning}
            view = current
    if view is None:
        raise ValueError("Missing design document")

    approved = set()
    excluded = {k for k, action in actions.items() if action in ("exclude", "confirm-exclusion")}
    deferred = {k for k, action in actions.items() if action == "defer"}
    conflicts = {}
    for anchor, item in view.items.items():
        action = actions.get(anchor)
        if item.category == "excluded" or action in ("exclude", "confirm-exclusion"):
            excluded.add(anchor)
        elif item.category == "deferred" or action == "defer":
            deferred.add(anchor)
        elif action == "approve" and anchor in bound:
            approved.add(anchor)
        if ((action in ("exclude", "confirm-exclusion") and item.category == "explicit"
             and (action == "exclude" or anchor not in bound))
                or (action == "approve" and item.category in ("excluded", "deferred"))):
            conflicts[anchor] = (item.source, decisions[anchor])
    held = _holds(view, approved, conflicts)
    if not view.complete:
        for anchor in decisions.keys() - view.items.keys():
            held.setdefault(anchor, "missing from partial source")
    return Model(view.items, view.ambiguous, view.complete, view.source, view.scope,
                 history, decisions, frozenset(approved), frozenset(excluded),
                 frozenset(deferred), conflicts, held)
