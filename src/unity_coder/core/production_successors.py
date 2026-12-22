"""Impact reports and authorized, leased successor rehearsal."""
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass
import json
import re

from .budget import BudgetLedger
from .contract_compiler import Bundle, Compiler, canonical, digest
from .cycles import transition_cycle
from .journal import run_prefix
from .ledger_report import simulate_successor
from .lifecycle import RunLease
from .ownership import confined_path
from .storage import atomic_write


def classify(change: str) -> str:
    if change in ("wrong-value", "implementation"):
        return "repair"
    if change in ("terminated", "interrupted"):
        return "recovery"
    if change in ("tests", "ownership", "interfaces", "requirements", "policy", "environment"):
        return "revision"
    raise ValueError("Unknown change needs Architect review")


@dataclass(frozen=True)
class Disposition:
    action: str
    reason: str
    prior: str | None
    current: str | None


def _bound(bundle: Bundle) -> dict:
    raw = json.loads(bundle.raw)
    plan = json.loads(bundle.plan)
    predecessor = bundle.previous.sha256 if bundle.previous else None
    if (plan["format_version"] != 1 or raw["format_version"] != 1
            or raw.get("previous_contract_sha256") != predecessor
            or digest(bundle.plan).encode() not in bundle.spec or digest(bundle.spec) != raw["spec_sha256"]
            or raw["contract_version"] != plan["contract_version"]):
        raise ValueError("Inconsistent production evidence")
    return plan


def compatibility(prior: Bundle, current: Bundle, previous_hashes: Mapping[str, str],
                  current_hashes: Mapping[str, str], *, unknown: Iterable[str] = ()) -> dict[str, Disposition]:
    """Input hashes are trusted observations of materialized outputs, never approvals."""
    if not current.previous or current.previous.sha256 != digest(prior.raw):
        raise ValueError("Stale predecessor")
    old, new = _bound(prior), _bound(current)
    jobs = new["units"]
    if (new["contract_version"] != old["contract_version"] + 1
            or old["project"] != new["project"] or old["module"] != new["module"]):
        raise ValueError("Incompatible revision")
    uncertain = set(unknown)
    if uncertain - jobs.keys():
        uncertain.update(jobs)
    common = ("references", "specialists", "policy", "context", "check_digest", "sources")
    changed = [name for name in common if old[name] != new[name]]
    reasons = {}
    for key, unit in jobs.items():
        prev = old["units"].get(key)
        pin = previous_hashes.get(key)
        if key in uncertain or not pin or not re.fullmatch("[a-f0-9]{64}", pin):
            reasons[key] = "unproven inputs or dependency"
        elif pin != current_hashes.get(key):
            reasons[key] = "output missing or changed"
        elif changed:
            reasons[key] = "changed " + ", ".join(changed)
        elif unit != prev:
            reasons[key] = "assignment or interface changed"
        elif any(old["trace"].get(f) != new["trace"][f]
                 or old["journeys"].get(f) != new["journeys"][f] for f in unit["features"]):
            reasons[key] = "journey or criterion changed"
    # Frozen test changes invalidate the results they previously certified.
    if any(jobs[k]["scope"] == "test" for k in reasons):
        for key in jobs:
            reasons.setdefault(key, "verification inputs changed")
    report = {}
    for group in new["frontiers"]:
        for key in group:
            unit = jobs[key]
            affected = sorted(set(unit["needs"]).intersection(reasons))
            if affected:
                reasons.setdefault(key, "affected dependencies " + ", ".join(affected))
            action = "preserve"
            if unit["scope"] == "test" and reasons:
                reasons.setdefault(key, "renew evidence for changed candidate")
                action = "recheck"
            elif key in reasons:
                action = "reintegrate" if unit["package"] == "integration" else "revise"
            report[key] = Disposition(action, reasons.get(key, "compatible pins and output"),
                                      previous_hashes.get(key), current_hashes.get(key))
    return report


def window_key(bundle: Bundle, run: str, allocation: int, parent: int) -> str:
    return digest(canonical([bundle.digest, run, allocation, parent]))


def activate(host: Compiler, bundle: Bundle, budget: BudgetLedger, lease: RunLease,
             workers_reconciled: Callable[[], bool], *, allocation: int, parent: int) -> dict:
    """Commit the real offline transition. Only illustrate the proposed allowance."""
    previous = bundle.previous
    if previous is None:
        raise ValueError("No previous contract")
    lease.assert_held()
    if lease.run_id != budget.run or lease.root.resolve() != budget.root.resolve():
        raise ValueError("Successor lease does not match ledger")
    key = window_key(bundle, budget.run, allocation, parent)
    if host.authorize("window", key) is not True:
        raise ValueError("Unapproved successor window")
    current = host.admit(bundle)
    version = current.contract_version
    receipt = run_prefix(budget.run) + f"/windows/v{version}.json"
    target = confined_path(budget.root, receipt)
    # Validate current evidence before consulting the simulation receipt.
    snapshot = budget.report()
    if snapshot["version"] not in (previous.contract_version, version):
        raise ValueError("Stale ledger")
    if target.exists():
        saved = json.loads(target.read_bytes())
        if saved["binding"] != key:
            raise ValueError("Different successor grant")
        window = saved["simulation"]
        if (saved.get("checksum") != digest(canonical([key, window]))
                or window.get("window") != version):
            raise ValueError("Damaged simulation receipt")
    else:
        if parent > snapshot["resources"]["input"]["remaining"]:
            raise ValueError("Unbacked parent allocation")
        window = simulate_successor(dict(snapshot, version=version),
                                    previous=previous.contract_version, successor=version,
                                    reason="revised_spec", allocation=allocation,
                                    parent_remaining=parent)
    transition_cycle(host.root, budget.root, budget.run, previous, current, host.context,
                     budget, lease, workers_reconciled=workers_reconciled)
    if not target.exists():
        record = dict(binding=key, simulation=window, checksum=digest(canonical([key, window])))
        atomic_write(budget.root, receipt, canonical(record))
    return window
