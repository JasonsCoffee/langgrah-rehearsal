"""Lease-free views over existing, host-owned production evidence."""
from datetime import datetime, timezone
import json

from . import execution_ledger as ledger
from .architect_boundary import ArchitectBoundary
from .ledger_report import report
from .ownership import confined_path
from .production_controls import Binding, Blocked
from .transitions import classify


def _usage(binding: Binding, quota: int | None) -> dict:
    b = binding.boundary
    book = ledger._decode(confined_path(b.state_root, ledger.PATH).read_bytes())
    state = book["runs"][b.run_id]["state"]
    projection = json.loads(confined_path(b.state_root, b.prefix + "/budget.json").read_bytes())
    if ("pending" in book or ledger.digest(state) != ledger.digest(projection)
            or state["cycles"][str(len(state["cycles"]))]["sha256"] != b.contract.sha256
            or len(state["cycles"]) != b.contract.contract_version):
        raise Blocked("Reconcile the ledger and run projection before continuing.")
    summary = report(book, b.run_id, provider_quota=quota)
    return {key: summary[key] for key in ("resources", "waiting", "provider_quota")}


def _snapshot(binding: Binding) -> dict:
    b = binding.boundary
    root, contract = b.state_root, b.contract
    boundary = ArchitectBoundary(b.planning_root, root, b.run_id, contract, b.context, read_only=True)
    observation = boundary.observe()
    progress = observation["progress"] or {}
    result = observation["result"] or {}
    checkpoint = confined_path(root, b.prefix + f"/executor-v{contract.contract_version}.json")
    pending, wait = None, None
    if checkpoint.is_file():
        state = json.loads(checkpoint.read_bytes())
        if classify(state, checkpoint.parent, b.run_id, contract) != "current":
            raise Blocked("Check checkpoint identity and reconcile execution evidence.")
        pending = state["pending"]
        path = confined_path(root, b.prefix + f"/executor-v{contract.contract_version}.json.waiting")
        if pending and path.is_file():
            record = json.loads(path.read_bytes())
            if record["operation"] == pending:
                if (record["run"], record["revision"], record["stage"]) != (
                        b.run_id, contract.sha256, state["stage"]):
                    raise Blocked("Restore the matching scheduling receipt.")
                wait = record
    elif result:
        raise Blocked("Restore the checkpoint for this result.")
    gate = binding.authority
    policy = gate._read()
    stops = {u.id: gate._status(policy, u.id) for u in contract.units}
    stops = {uid: reason for uid, reason in stops.items() if reason != "active"}
    facts = binding.readiness()
    usage = _usage(binding, facts.get("quota"))
    usage["quota_source"] = facts.get("quota_source") if usage["provider_quota"] is not None else None
    candidate = result.get("candidate_revision") or progress.get("active_verification")
    view = dict(run=b.run_id, revision=contract.sha256, version=contract.contract_version,
                change=b.context.change, schema=b.context.schema, candidate=candidate,
                pending=pending, stage=progress.get("stage"), sequence=progress.get("sequence"),
                units=progress.get("units", {}), attempts=progress.get("attempts", {}),
                blocked_units=stops, usage=usage, evidence=result.get("evidence_refs", []))
    activity = binding.running()
    stale = False
    if progress:
        heartbeat = datetime.fromisoformat(progress["heartbeat_utc"])
        age = (datetime.now(timezone.utc) - heartbeat).total_seconds()
        stale = not -5 <= age <= 60

    def show(status: str, action: str, actor: str, reason: str) -> dict:
        return dict(view, state=status, next_action=action, actor=actor, reason=reason)

    if result and not pending:
        action = observation["next_action"]
        if result["outcome"] == "awaiting_human_review" and action == "wait":
            return show("waiting", "review", "human", "Review the exact candidate and evidence.")
        if result["outcome"] == "operational":
            return show("waiting", "reconcile", "host", "Reconcile the operational stop.")
        return show("ended" if action == "ended" else "waiting", action, "host", result["outcome"])
    if "cancel" in stops.values() and policy["stops"].get("*") == "cancel":
        return show("cancelled", "reconcile", "host", "Stop new work and account for outstanding effects.")
    if "scope" in stops.values():
        return show("waiting", "revise", "human", "Resolve changed scope and renew affected authority.")
    if "pause" in stops.values():
        return show("paused", "resume", "human", "Reconcile paused work before continuing.")
    if usage["waiting"]:
        return show("waiting", "reconcile", "host", "Resolve outstanding usage evidence.")
    if wait:
        return show("waiting", "wait", wait["actor"], wait["reason"])
    if stale or (pending and not activity):
        return show("waiting", "reconcile", "host", "Check worker activity and pending receipts.")
    if activity:
        return show("running", "observe", "host", "Worker is active.")
    return show("ready", "resume" if checkpoint.is_file() else "start", "host", "Check current authority.")


def review_snapshot(binding: Binding, candidate: str) -> dict:
    """Read the host's approved projection across a stable observation interval."""
    from .playable_review import capacity
    for _ in range(3):
        view = _snapshot(binding)
        if candidate and candidate != view.get("candidate"):
            raise Blocked("Refresh the selected review revision.")
        def details() -> dict:
            if binding.review is None:
                return dict(history=[], pending=[], assets=[], available=False)
            return binding.review(dict(view))
        review = details()
        if review == details() and view == _snapshot(binding):
            return dict(view, review=review, capacity=capacity(view["usage"]))
    raise Blocked("Refresh the changed review evidence.")


def observe(binding: Binding) -> dict:
    """Retry concurrent publication without acquiring locks or writing a projection."""
    for _ in range(3):
        first = _snapshot(binding)
        if first == _snapshot(binding):
            return first
    raise Blocked("Progress changed during observation. Refresh the run.")


def contract_view(binding: Binding) -> dict:
    c = binding.boundary.contract
    return dict(version=c.contract_version, revision=c.sha256, module=c.module,
                units=[dict(id=u.id, role=u.role, needs=list(u.depends_on), owns=list(u.owns),
                            acceptance=list(u.acceptance)) for u in c.units])
