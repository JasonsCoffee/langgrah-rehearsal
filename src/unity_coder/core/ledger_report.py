"""Derive redacted balances from one guarded snapshot. No provider calls."""
from collections.abc import Mapping
from .execution_ledger import RESOURCES, balances, requires_review, roles, usage, unit_usage


def _describe(row: dict, demand: tuple | None = None) -> None:
    cap = row["allowance"]
    row["percent"] = 100 * row["remaining"] / cap if cap else None
    if demand is not None:
        row["forecast"] = list(demand)
        row["shortfalls"] = [None if n is None else max(0, n-row["spendable"]) for n in demand]


def _local(cap: dict, calls: list[dict]) -> dict:
    result = {}
    for r in RESOURCES:
        row = dict(allowance=cap[r], ceiling=cap[r], protected=0, actual=0, active=0, unknown=0)
        for call in calls:
            kind, amounts = usage(call)
            row[kind] += amounts[r]
        row["remaining"] = row["spendable"] = cap[r]-row["actual"]-row["active"]-row["unknown"]
        _describe(row)
        result[r] = row
    return result


def report(book: dict, run_id: str, *,
           forecast: Mapping[str, tuple[int, int, int | None]] | None = None,
           assumptions: str = "", accepted_features: int | None = None,
           provider_quota: int | None = None, reset_time: str | None = None,
           telemetry: Mapping[str, int | float] | None = None) -> dict:
    if run_id not in book["runs"]:
        raise ValueError("Feature reporting requires shared enrollment")
    if accepted_features is not None and (type(accepted_features) is not int or accepted_features < 0):
        raise ValueError("Invalid acceptance count")
    if provider_quota is not None and (type(provider_quota) is not int or not 0 <= provider_quota <= 100):
        raise ValueError("Invalid subscription percentage")
    for resource, demand in (forecast or {}).items():
        if (resource not in RESOURCES or len(demand) != 3
                or any(type(n) is not int or n < 0 for n in demand[:2])
                or demand[0] > demand[1] or (demand[2] is not None
                and (type(demand[2]) is not int or demand[2] < demand[1]))):
            raise ValueError("Expected ordered resource estimates")
    run = book["runs"][run_id]
    levels = {key: balances(book,key) for key in run["path"]}
    for rows in levels.values():
        for resource, row in rows.items():
            _describe(row, (forecast or {}).get(resource))
    feature = run["path"][3]
    resources = levels[feature]
    entries = []
    for name, peer in sorted(book["runs"].items()):
        if feature != peer["path"][3]:
            continue
        state = peer["state"]
        for op, call in sorted(state["calls"].items()):
            contract = state["cycles"][str(call["version"])]["sha256"]
            kind, amounts = usage(call)
            entries.append(dict(run=name, operation=op, feature=feature, contract=contract,
                                version=call["version"], stage=call["stage"], attempt=call["attempt"],
                                unit=call["unit"], role=call["role"],
                                outcome="rejected" if "rejection" in call else call.get("outcome",kind),
                                status=kind, amounts=amounts, request=_local(peer["request"],[call])))
    version = len(run["state"]["cycles"])
    for unit, lineage in run["state"]["cycles"][str(version)]["lineages"].items():
        if set(lineage).intersection(run["units"]):
            cap, calls = unit_usage(run, unit)
            levels["unit/"+unit] = _local(cap,calls)
    metrics = dict.fromkeys(("cache","reasoning","repeated_context","media","compute","charges",
                             "elapsed","interventions","first_pass","revisions","escaped_defects"))
    if telemetry:
        import math
        if set(telemetry)-metrics.keys() or any(type(n) not in (int,float) or not math.isfinite(n)
                                                or n < 0 for n in telemetry.values()):
            raise ValueError("Invalid telemetry")
        metrics.update(telemetry)
    cost = {r:row["actual"]/accepted_features for r,row in resources.items()} if accepted_features else None
    review = {r:sum(e["amounts"][r] for e in entries if e["role"]=="judge" and e["status"]=="actual")
              for r in RESOURCES}
    metrics["review_share"] = {r:review[r]/row["actual"] if row["actual"] else None
                               for r,row in resources.items()}
    extra = {}
    if book.get("handoffs"):
        extra.update(handoffs=book["handoffs"], roles=roles(book))
    return dict(version=version, resources=resources, levels=levels, entries=entries, **extra,
                provider_quota=provider_quota, reset_time=reset_time, assumptions=assumptions,
                accepted_features=accepted_features, metrics=metrics, cost_per_feature=cost,
                waiting=requires_review(run["state"]))


def simulate_successor(snapshot: dict, *, previous: int, successor: int, reason: str,
                       allocation: int, parent_remaining: int) -> dict:
    """Offline input-token illustration only. No grant or persistence interface."""
    if (any(type(n) is not int or n < 1 for n in (previous,successor,allocation,parent_remaining))
            or reason != "revised_spec" or successor != previous+1
            or snapshot["version"] != successor or allocation > parent_remaining):
        raise ValueError("Invalid simulated successor")
    row = snapshot["resources"]["input"]
    available = allocation - row["unknown"] - row["active"] - row["protected"]
    if available < 0:
        raise ValueError("Insufficient simulated allowance")
    return dict(window=successor, available=available, cumulative=row["actual"],
                unknown=row["unknown"], coder_ceiling=50000)
