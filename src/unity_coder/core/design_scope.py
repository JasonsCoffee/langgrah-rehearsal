"""Read-only inventory and scope proposal for Architect review."""
from collections.abc import Iterable

from .design_decisions import Model


def _assets(model: Model, anchor: str) -> list[str]:
    pending = [anchor]
    seen = set()
    while pending:
        key = pending.pop()
        if key in model.items and key not in seen:
            seen.add(key)
            pending.extend(model.items[key].needs)
    return sorted(k for k in seen if model.items[k].type == "asset" or model.items[k].media)


def propose(model: Model, requested: Iterable[str] = ()) -> dict:
    inventory = {}
    eligible = []
    questions = set(model.held)
    for key, item in sorted(model.items.items(), key=lambda pair: (pair[1].priority, pair[0])):
        if key in model.held:
            status = "held"
        elif key in model.excluded:
            status = "excluded"
        elif key in model.deferred:
            status = "deferred"
        elif key in model.approved:
            status = "approved"
            if item.type == "feature":
                eligible.append(key)
        else:
            status = "pending"
            questions.add(key)
        decision = model.decisions.get(key)
        inventory[key] = dict(status=status, reason=model.held.get(key, status),
                              text=item.text, type=item.type, category=item.category,
                              priority=item.priority, needs=list(item.needs),
                              assets=_assets(model, key), source=item.source.digest,
                              locator=item.source.locator, revision=item.source.rev,
                              media=item.media.digest if item.media else None,
                              decision=decision.digest if decision else None)
    return dict(scope=model.scope, inventory=inventory, eligible=eligible,
                complete=model.complete, holds=dict(sorted(model.held.items())),
                open=sorted(questions), excluded=sorted(model.excluded),
                discrepancies=sorted(set(requested) - set(eligible)))
