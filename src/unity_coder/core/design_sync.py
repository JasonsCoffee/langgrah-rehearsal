"""Report affected planning and evidence links without mutating execution state."""
from collections.abc import Mapping, Sequence
from dataclasses import dataclass

from .design_decisions import Model
from .design_intent import Intent, Item, extract
from .design_sources import Record


@dataclass(frozen=True)
class Impact:
    added: frozenset[str]
    edited: frozenset[str]
    removed: frozenset[str]
    ambiguous: frozenset[str]
    uncertain: bool
    effects: dict[str, tuple[str, ...]]


def _baseline(view: Model) -> Mapping[str, Item]:
    """Keep the last reliable content without restoring any decision or grant."""
    if view.complete and not view.ambiguous:
        return view.items

    known: dict[str, Item] = {}
    images: dict[str, Record] = {}
    document = None
    for record in view.history:
        if record.kind == "image":
            images[record.key] = record
        elif record.key == view.source.key:
            # Close the preceding observation with its own media pins before
            # advancing to the next document. The last view is already loaded.
            if document is not None:
                prior = extract((*images.values(), document), document.key)
                if prior.scope != view.scope:
                    raise ValueError("Different historical design scope")
                _observe(known, prior)
            document = record
    _observe(known, view)
    return known


def _observe(known: dict[str, Item], observation: Intent) -> None:
    if observation.complete and "" not in observation.ambiguous:
        # Named duplicates protect only their own identities from removal.
        for key in known.keys() - observation.items.keys() - observation.ambiguous:
            del known[key]
    known.update(observation.items)


def _identity(view: Model, key: str, item: Item) -> tuple:
    # Only content can come from history. Use the actual authority at each endpoint.
    decision = view.decisions.get(key)
    return (item.meaning, decision.digest if decision else None,
            key in view.approved, key in view.conflicts)


def compare(old: Model, new: Model, links: Mapping[str, Sequence[str]]) -> Impact:
    """Every known leaf has an explicit empty edge list. Missing rows widen review."""
    if old.scope != new.scope or old.source.key != new.source.key:
        raise ValueError("Different design baselines")
    baseline = _baseline(old)
    before, after = baseline.keys(), new.items.keys()
    ambiguous = new.ambiguous
    added = frozenset(after - before)
    edited = frozenset(k for k in before & after
                       if _identity(old, k, baseline[k]) != _identity(new, k, new.items[k]))
    removed = frozenset(before - after - ambiguous) if new.complete and "" not in ambiguous else frozenset()
    uncertain = bool(ambiguous) or not new.complete
    effects: dict[str, set[str]] = {}
    changes = added | edited | removed | (ambiguous - old.ambiguous)
    for start in sorted(changes):
        seen = set()
        pending = [start]
        while pending:
            node = pending.pop()
            if node in seen:
                continue
            seen.add(node)
            if node not in links:
                uncertain = True
                continue
            for target in links[node]:
                effects.setdefault(target, set()).add(start)
                pending.append(target)
    if uncertain and (changes or old.source != new.source):
        for target in set(links).union(*links.values()) - before - after:
            effects.setdefault(target, set()).add("uncertain dependency")
    return Impact(added, edited, removed, ambiguous, uncertain,
                  {k: tuple(sorted(v)) for k, v in sorted(effects.items())})
