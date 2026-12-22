"""Eligibility for a new operation, never fallback after dispatch."""
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING

from .authority import Denied
from .execution_ledger import digest

if TYPE_CHECKING:
    from .model_calls import ModelCalls


@dataclass(frozen=True)
class Route:
    role: str
    model: str
    destination: str
    capability: str
    rank: int
    quota: int | None
    plan: str
    quota_source: str = ""
    hard_cap: bool = False
    dispatch_consent: bool = False
    approved: bool = True
    overage: bool = False
    effort: str = ""
    access: bool = True
    risk_allowed: bool = True


def select(routes: Sequence[Route], capability: str, *, role: str = "coder",
           tool_ready: bool = False, minimum: int = 1, reason: str = "",
           coder: str = "", effort: str | None = None) -> Route | None:
    if tool_ready is True:
        return None
    if role not in ("coder", "judge") or not capability or type(minimum) is not int or minimum < 1:
        raise Denied("Unknown route requirements")
    eligible = [r for r in routes if r.role == role and r.capability == capability
                and (effort is None or r.effort == effort)
                and r.model and r.destination and (role != "judge" or (coder and r.model != coder))
                and r.plan == "subscription" and r.overage is False and r.approved is True
                and r.access is True and r.risk_allowed is True
                and (r.hard_cap is True or r.dispatch_consent is True)
                and type(r.rank) is int and r.rank >= minimum
                and type(r.quota) is int and 0 < r.quota <= 100 and r.quota_source.strip()]
    chosen = min(eligible, key=lambda r: r.rank, default=None)
    if not chosen or (chosen.rank > 1 and not reason.strip()):
        raise Denied("No justified eligible subscription")
    return chosen


def bind_route(client: "ModelCalls", chosen: Route, current: Callable[[], Route], *,
               reason: str, coder: str = "") -> None:
    """Install a host observation for both admission and the final send check."""
    def check(limit: int) -> dict:
        try:
            observed = current()
            config = client.client.config
            if (client.authority is None or not reason.strip() or observed != chosen
                    or config.model != chosen.model or client.client.destination() != chosen.destination
                    or (chosen.role == "coder" and limit > 50000)):
                raise Denied("Subscription identity, consent or capacity changed")
            select([observed], chosen.capability, role=config.role, effort=config.effort,
                   reason=reason, coder=coder)
            return dict(format_version=1, model=chosen.model, destination=digest(chosen.destination),
                        role=config.role, effort=config.effort, rank=chosen.rank, reason=reason,
                        quota=chosen.quota, source=chosen.quota_source, capability=chosen.capability,
                        hard_cap=chosen.hard_cap, dispatch_consent=chosen.dispatch_consent)
        except Exception:
            raise Denied("Revalidate the approved subscription") from None

    check(0)
    client.route = check
