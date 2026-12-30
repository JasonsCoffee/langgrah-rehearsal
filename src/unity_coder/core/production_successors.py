"""Impact reports and authorized, leased successor rehearsal."""
from collections.abc import Callable, Iterable, Mapping
from dataclasses import asdict, dataclass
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
from .tdd import BehaviorEvidence, validate_behavior
from .verification import VerificationResult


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


@dataclass(frozen=True)
class ReuseScope:
    """Trusted host resolves the predecessor and authenticates the entire comparison."""
    prior: Bundle
    parent: str
    evidence: VerificationResult
    unit: str
    consumer: str
    checks: tuple[str, ...]
    revision: str
    authorize: Callable[[dict], bool]
    downstream: bool = False
    replacements: Mapping[str, tuple[tuple[str, str], ...]] | None = None


def _limited(before: dict, after: dict, allowed: set[str]) -> None:
    if any(before.get(k) != after.get(k) for k in (before.keys() | after.keys()) - allowed):
        raise ValueError("Unattributed successor difference")


_REFERENCE_PATHS = {
    "presentation_ref": "presentation.json",
    "coding_profile_ref": "coding-profile.json",
    "environment_ref": "environment.json",
}


def _producer_references(plan: dict) -> dict:
    refs = plan.get("references")
    if not isinstance(refs, dict) or refs.keys() != _REFERENCE_PATHS.keys():
        raise ValueError("Unexpected downstream reference set")
    for key, path in _REFERENCE_PATHS.items():
        ref = refs[key]
        if (not isinstance(ref, dict) or ref.keys() != {"path", "sha256"}
                or ref["path"] != path or not isinstance(ref["sha256"], str)
                or not re.fullmatch("[0-9a-f]{64}", ref["sha256"])):
            raise ValueError(f"Invalid downstream reference: {key}")
    return refs


def _producer_change(old: dict, new: dict, scope: ReuseScope) -> None:
    protected, writer = scope.unit, scope.consumer
    jobs = new["units"]
    if (protected == writer or {k for k,j in jobs.items() if j["scope"] == "impl"} != {protected, writer}
            or jobs[writer]["needs"] or set(jobs[protected]["needs"]) != {writer}):
        raise ValueError("Expected one read-only consumer and one changed producer")
    # Structural invariants are independent of the host's semantic attribution.
    _limited(old, new, {"contract_version", "checks", "check_digest", "units", "request",
                        "references", "policy", "allowances", "context", "sources", "trace"})
    _limited(old["request"], new["request"], {"units"})
    for before, after in ((old, new), (old["request"], new["request"])):
        if before["units"].keys() != after["units"].keys():
            raise ValueError("Changed assignment set")
        for key, job in before["units"].items():
            allowed = {"instructions"}
            if key != protected:
                allowed.update(("task", "responsibilities"))
            if job["scope"] == "test":
                allowed.add("test_hash")
            _limited(job, after["units"][key], allowed)
    if _producer_references(old)["environment_ref"] != _producer_references(new)["environment_ref"]:
        raise ValueError("Changed downstream environment")
    for feature, trace in old["trace"].items():
        _limited(trace, new["trace"][feature], {"source", "revision", "decision", "meaning"})
    changes = []
    for a,b in zip(old["checks"],new["checks"],strict=True):
        if a != b:
            _limited(a,b,{"scenario","capture"})
            if not set(b["features"]) <= set(jobs[writer]["features"]):
                raise ValueError("Unrelated consumer verification")
            changes.append(b["id"])
    if not changes or sorted(changes) != sorted(scope.checks):
        raise ValueError("Missing producer change attribution")
    revision = new["context"]["sources"].get("revision")
    if revision and revision["sha256"] != scope.revision:
        raise ValueError("Wrong owner revision")


def _local_change(old: dict, new: dict, scope: ReuseScope) -> None:
    """Fail closed outside a two-implementation, separately tested revision."""
    if scope.downstream:
        return _producer_change(old, new, scope)
    unit, consumer = scope.unit, scope.consumer
    jobs = new["units"]
    if (unit == consumer or {k for k, v in jobs.items() if v["scope"] == "impl"} != {unit, consumer}
            or jobs[unit]["needs"] or set(jobs[consumer]["needs"]) != {unit}):
        raise ValueError("Expected a single read-only upstream dependency")
    _limited(old, new, {"checks", "check_digest", "context", "contract_version", "units", "request"})
    for a, b in ((old, new), (old["request"], new["request"])):
        _limited(a["units"], b["units"], {consumer})
        _limited(a["units"][consumer], b["units"][consumer], {"task", "responsibilities", "instructions"})
    _limited(old["request"], new["request"], {"units"})
    left, right = old["context"], new["context"]
    _limited(left, right, {"artifacts", "sources", "tasks"})
    _limited(left["sources"], right["sources"], {"revision"})
    revision = right["sources"].get("revision")
    if ("revision" in left["sources"] and not revision) or (revision and revision["sha256"] != scope.revision):
        raise ValueError("Wrong owner revision")
    _limited(left["artifacts"], right["artifacts"], {"tasks", "specs"})
    for key in ("tasks", "specs"):
        if [v["path"] for v in left["artifacts"].get(key, [])] != [
                v["path"] for v in right["artifacts"].get(key, [])]:
            raise ValueError("Changed planning paths")
    for a, b in zip(left["tasks"], right["tasks"], strict=True):
        _limited(a, b, {"description"})
    changes = []
    for a, b in zip(old["checks"], new["checks"], strict=True):
        if a != b:
            _limited(a, b, {"scenario"})
            if not set(b["features"]) <= set(jobs[consumer]["features"]):
                raise ValueError("Unrelated verification change")
            changes.append(b["id"])
    if not changes or sorted(changes) != sorted(scope.checks):
        raise ValueError("Missing exact consumer check attribution")


def reuse_record(scope: ReuseScope, current: Bundle, run: str, seed: str,
                 hashes: Mapping[str, str], previous: Mapping[str, str] | None = None) -> dict:
    extra = {}
    if scope.downstream:
        extra = dict(downstream=True, previous_outputs=dict(previous or {}),
                     replacements=json.loads(canonical(scope.replacements or {})))
    return dict(**extra, unit=scope.unit, consumer=scope.consumer, run=run, seed=seed, parent=scope.parent,
                prior=scope.prior.digest, bundle=current.digest, contract=digest(current.raw),
                revision=scope.revision, checks=list(scope.checks), outputs=dict(hashes),
                evidence=digest(canonical(asdict(scope.evidence))))


def _eligible(scope: ReuseScope, prior: Bundle, current: Bundle, old: dict, new: dict,
              previous: Mapping[str, str], hashes: Mapping[str, str], run: str, seed: str) -> None:
    if (current.previous is None or not run or scope.prior != prior or not re.fullmatch("[0-9a-f]{64}", scope.revision)
            or not all(re.fullmatch("[0-9a-f]{40}([0-9a-f]{24})?", k) for k in (seed, scope.parent))
            or seed == scope.parent or previous.keys() != hashes.keys() or hashes.keys() != new["units"].keys()
            or (not scope.downstream and previous != hashes)
            or any(not re.fullmatch("[0-9a-f]{64}", h) for h in hashes.values())):
        raise ValueError("Incomplete or changed successor inputs")
    _local_change(old, new, scope)
    if scope.downstream:
        for bundle, plan in ((prior, old), (current, new)):
            wire = json.loads(bundle.raw)
            if any(wire.get(key) != ref for key, ref in plan["references"].items()):
                raise ValueError("Downstream references disagree with contract")
        changed = {k for k in hashes if previous[k] != hashes[k]}
        if changed != set(scope.replacements or {}):
            raise ValueError("Unexpected successor output delta")
        for k, job in new["units"].items():
            if job["scope"] == "test":
                if previous[k] != old["units"][k]["test_hash"] or hashes[k] != job["test_hash"]:
                    raise ValueError("Unpinned tests")
            elif k in changed:
                raise ValueError("Seed changed implementation")
    c = current.previous
    proof = scope.evidence
    req = proof.request
    tests = tuple(link.test_id for link in c.test_links)
    if (req.contract_sha256 != c.sha256 or req.contract_version != c.contract_version
            or req.candidate_revision != scope.parent or req.presentation_sha256 != c.presentation_ref.sha256
            or req.environment_sha256 != c.environment_ref.sha256 or req.coding_profile_sha256 != c.coding_profile_ref.sha256
            or not req.full_suite or not proof.full_suite_verified or not proof.behavioral
            or proof.gate != "tests" or proof.status != "passed" or proof.failed_tests or proof.violations
            or not proof.test_result or proof.test_result.failed or req.test_selection != tests
            or any(len(link.implementing_units) != 1 for link in c.test_links)):
        raise ValueError("Unverified predecessor")
    validate_behavior(BehaviorEvidence(scope.parent, tests, proof.test_result), tests)
    if scope.authorize(reuse_record(scope, current, run, seed, hashes, previous)) is not True:
        raise ValueError("Missing independent scope and owner authorization")


def compatibility(prior: Bundle, current: Bundle, previous_hashes: Mapping[str, str],
                  current_hashes: Mapping[str, str], *, unknown: Iterable[str] = (),
                  reuse: ReuseScope | None = None, run: str = "", seed: str = "") -> dict[str, Disposition]:
    """Input hashes are trusted observations of materialized outputs, never approvals."""
    if not current.previous or current.previous.sha256 != digest(prior.raw):
        raise ValueError("Stale predecessor")
    old, new = _bound(prior), _bound(current)
    jobs = new["units"]
    if (new["contract_version"] != old["contract_version"] + 1
            or old["project"] != new["project"] or old["module"] != new["module"]):
        raise ValueError("Incompatible revision")
    uncertain = set(unknown)
    if reuse is not None:
        if uncertain:
            raise ValueError("Unresolved dependency inputs")
        _eligible(reuse, prior, current, old, new, previous_hashes, current_hashes, run, seed)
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
            if reuse and key == reuse.unit:
                action = "verify"
                reasons[key] = "Read-only dependency requires current verification"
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
