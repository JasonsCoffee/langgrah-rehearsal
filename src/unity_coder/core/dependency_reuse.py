"""Re-open trusted successor inputs before treating an upstream unit as read-only."""
import json
from dataclasses import asdict
from typing import TYPE_CHECKING

from .authority import Denied, Request
from .contract_compiler import canonical, digest
from .ownership import confined_path
from .production_successors import ReuseScope, compatibility, reuse_record
from .workspaces import git
from .tdd import BehaviorEvidence

if TYPE_CHECKING:
    from .local_executor import LocalExecutionServices


def _compare(s: "LocalExecutionServices", scope: ReuseScope) -> tuple[dict, dict]:
    root, seed = s.integration.path, s.integration.base_revision
    if not s.review_source or not s.reuse_coverage or not s.authority:
        raise Denied("Restore the trusted reuse host")
    compiler, bundle = s.review_source()
    if (not bundle.previous
            or digest(scope.prior.raw) != bundle.previous.sha256):
        raise Denied("Wrong successor admission")
    if (s.authority.status(scope.unit) != "active" or s.authority.status("*") != "active"
            or any(g.unit == scope.unit and g.operation in {"work", "write", "integrate", "send"}
                   for g in s.authority.grants.values())):
        raise Denied("Expected a read-only active dependency")
    if git(root, "rev-list", "--parents", "-1", seed).decode().split() != [seed, scope.parent]:
        raise Denied("Seed must descend directly from the reviewed parent")
    delta = git(root, "diff", "--no-renames", "--name-only", "-z", scope.parent, seed)
    permitted = set(bundle.files())
    packets = compiler.review_packets(bundle, s.contract, root, s.manager.rules, seed)
    now, previous = {}, {}
    if scope.downstream:
        grant = compiler.revision_grant
        if (not grant or grant.run != s.manager.run_id or grant.source != scope.evidence.request.run_id
                or grant.candidate != scope.parent or grant.revision != scope.revision):
            raise Denied("Wrong owner or source for consumer verification")
        grant.check(bundle)
        for ref in (s.contract.presentation_ref, s.contract.coding_profile_ref):
            if digest(git(root, "show", seed + ":" + ref.path)) != ref.sha256:
                raise Denied("Unbound localized reference")
            permitted.add(ref.path)
        for name, data in bundle.files().items():
            if git(root, "show", seed + ":" + name) != data:
                raise Denied("Wrong published bundle")
    for unit in s.tdd.units.values():
        path, = unit.owns
        raw = git(root, "show", seed + ":" + path)
        now[unit.id] = digest(raw)
        original = git(root, "show", scope.parent + ":" + path) if scope.downstream else raw
        previous[unit.id] = digest(original)
        if scope.downstream and unit.role == "test" and raw != original:
            permitted.add(path)
            for left, right in (scope.replacements or {}).get(unit.id, ()):
                if not left or not right or original.count(left.encode()) != 1:
                    raise Denied("Unattributed test edit")
                original = original.replace(left.encode(), right.encode())
            if raw != original:
                raise Denied("Frozen expectations differ beyond approved substitutions")
    if set(delta.decode().split("\0")) - {""} - permitted:
        raise Denied("Unexpected successor seed changes")
    compatibility(scope.prior, bundle, previous, now, reuse=scope, run=s.manager.run_id, seed=seed)
    return reuse_record(scope, bundle, s.manager.run_id, seed, now, previous), packets


def _materialized(s: "LocalExecutionServices", record: dict) -> str:
    root, seed = s.integration.path, s.integration.base_revision
    head = git(root, "rev-parse", "HEAD").decode().strip()
    intent = confined_path(s.root, s.review.lifecycle.prefix + f"/completion-v{s.contract.contract_version}.json")
    if intent.is_file():
        metadata = json.loads(intent.read_bytes())
        if head == metadata["after"]:
            before = metadata["before"]
            approval = s.review.state()
            if (approval.get("decision") != "accept" or approval["request"] != metadata["request"]
                    or approval["candidate_revision"] != before
                    or git(root, "rev-list", "--parents", "-1", head).decode().split() != [head, before]
                    or git(root, "diff", "--name-only", "-z", before, head) not in (b"", b"AGENTS.md\0")):
                raise Denied("Unexpected completion of reused dependency")
            s.review.check_scope(approval, complete=True)
            head = before
    if head != seed:
        if not s.effects.reconciles(seed, head):
            raise Denied("Unrecorded successor history")
        changed = git(root, "log", "--format=", "--no-renames", "--name-only", "-z", seed + ".." + head)
        paths = set(changed.decode().split("\0")) - {""}
        if paths - set(s.tdd.units[record["consumer"]].owns):
            raise Denied("Protected dependency history changed")
    for uid, expected in record["outputs"].items():
        if uid == record["consumer"] and head != seed:
            continue
        path, = s.tdd.units[uid].owns
        if digest(confined_path(root, path).read_bytes()) != expected:
            raise Denied("Dependency or frozen output changed")
    return head


def _baseline(s: "LocalExecutionServices", record: dict, operation: str, packets: dict) -> dict:
    unit = record["unit"]
    state = s.tdd.state(unit)
    s.tdd.assert_frozen()
    effect = s.effects.read("verify-" + operation)
    path = s.prefix + "/evidence/" + operation + ".json"
    raw = confined_path(s.root, path).read_bytes()
    if not effect or not effect.get("result") or state.baseline is None:
        raise Denied("Restore the reuse baseline")
    result = effect["result"]
    request = result["request"]
    failures = result["failed_tests"]
    if (effect["identity"] != {"request": request} or request["request_id"] != operation
            or request["contract_version"] != s.contract.contract_version
            or request["test_selection"] != [link.test_id for link in s.contract.test_links]
            or not result.get("test_result") or failures != result["test_result"]["failed"]
            or (result["status"] == "passed") != (not failures)
            or (not failures and not result["full_suite_verified"])
            or request["candidate_revision"] != record["seed"] or request["run_id"] != record["run"]
            or request["contract_sha256"] != record["contract"] or not request["full_suite"]
            or result["gate"] != "tests" or result["status"] not in ("passed", "failed")
            or not result["behavioral"] or result["violations"] or (not record.get("downstream") and (
                not state.already_satisfied or
                not set(s.tdd.units[unit].acceptance) <= set(result["test_result"]["passed"])))
            or canonical(asdict(state.baseline.result)) != canonical(result["test_result"])
            or state.baseline.snapshot != record["seed"] or canonical(result) != canonical(json.loads(raw))):
        raise Denied("Missing current passing dependency checks")
    if record.get("downstream") and failures:
        attribution = dict(record, failed=failures, baseline=result, verification=digest(raw))
        if (not s.consumer_failures or not set(failures).intersection(s.tdd.units[record["consumer"]].acceptance)
                or s.consumer_failures(json.loads(canonical(attribution))) is not True):
            raise Denied("Unattributed producer failures")
    reviews = {}
    for uid, key in s.state["reuse_reviews"].items():
        receipt = s.effects.read("review-" + key + "-" + uid)
        if (not receipt or receipt.get("result", {}).get("explanation") != s.tdd._reviews.get(uid)
                or uid not in packets or receipt["identity"] != s._review_identity(uid, packets[uid])
                or not s.authority.reviewer or s.authority.decide(Request(
                    "judge", uid, "review", "tests", s.authority.reviewer.model)).outcome != "allow"):
            raise Denied("Missing independent coverage receipt")
        reviews[uid] = receipt
    if set(reviews) != {u.id for u in s.tdd.units.values() if u.role == "test"}:
        raise Denied("Missing frozen coverage")
    proof = dict(record, operation=operation, verification=digest(raw), reviews=reviews,
                 frozen=digest(canonical(s.tdd._frozen_hashes)))
    if s.reuse_coverage(json.loads(canonical(proof))) is not True:
        raise Denied("Independent coverage does not support reuse")
    return proof


def _consumer_proof(s: "LocalExecutionServices", operation: str, head: str) -> dict:
    baseline = s.state["reuse"]
    receipt = s.effects.read("verify-" + operation)
    raw = confined_path(s.root, s.prefix + "/evidence/" + operation + ".json").read_bytes()
    row = json.loads(raw)
    req = row["request"]
    tests = [link.test_id for link in s.contract.test_links]
    if (not receipt or receipt.get("result") != row or receipt["identity"] != {"request": req}
            or req["test_selection"] != tests or not req["full_suite"] or not row["full_suite_verified"]
            or req["candidate_revision"] != head or head == baseline["seed"]
            or req["contract_sha256"] != s.contract.sha256 or req["run_id"] != baseline["run"]
            or req["request_id"] != operation or row["status"] != "passed" or row["gate"] != "tests"
            or not row["behavioral"] or row["failed_tests"] or row["violations"]
            or set(row["test_result"]["passed"]) != set(tests) or row["test_result"]["failed"]):
        raise Denied("Stale integrated consumer verification")
    return dict(baseline=digest(canonical(baseline)), operation=operation, snapshot=head,
                evidence=digest(raw))


def satisfy_consumer(s: "LocalExecutionServices", operation: str, behavior: BehaviorEvidence) -> None:
    baseline = s.state.get("reuse", {})
    if not baseline.get("downstream"):
        return
    validate(s)
    proof = _consumer_proof(s, operation, behavior.snapshot)
    key = "consumer-" + operation
    prior = s.effects.read(key)
    if prior is not None and prior != proof:
        raise Denied("Conflicting consumer evidence")
    if prior is None:
        s.effects.write(key, proof)
    s.tdd.confirm_consumer(baseline["unit"], behavior)
    s.state["consumer_proof"] = proof


def validate(s: "LocalExecutionServices", *, freeze: str = "", enroll: bool = False) -> None:
    marker = s.effects.read("dependency-scope")
    decision = s.state.get("reuse")
    if s.reuse_source is None:
        if marker is not None or decision or "reuse_scope" in s.state:
            raise Denied("Restore dependency reuse policy")
        return
    scope = s.reuse_source()
    if not isinstance(scope, ReuseScope):
        raise Denied("Missing dependency scope")
    record, packets = _compare(s, scope)
    head = _materialized(s, record)
    if marker is not None and marker != record:
        raise Denied("Dependency scope changed")
    if s.state.get("reuse_scope", record) != record or (marker is None and "reuse_scope" in s.state):
        raise Denied("Restore pinned dependency scope")
    if enroll:
        if marker is None:
            s.effects.write("dependency-scope", record)
        s.state["reuse_scope"] = record
    if not s.tdd.frozen:
        if decision:
            raise Denied("Missing dependency freeze")
        return
    if marker is None or s.state.get("reuse_scope") != marker:
        raise Denied("Missing original dependency scope")
    if not decision and not freeze:
        raise Denied("Missing dependency decision")
    proof = _baseline(s, record, freeze or decision["operation"], packets)
    saved = s.effects.read("dependency-decision")
    if freeze:
        if saved is not None and saved != proof:
            raise Denied("Conflicting dependency decision")
        if saved is None:
            s.effects.write("dependency-decision", proof)
        if scope.downstream:
            s.tdd.defer_consumer(scope.unit)
        else:
            s.tdd.reuse(scope.unit, record["seed"])
        s.state["reuse"] = proof
    elif scope.downstream:
        state = s.tdd.state(scope.unit)
        if saved != proof or decision != proof:
            raise Denied("Changed consumer baseline")
        integrated = s.state.get("consumer_proof")
        if integrated is None:
            if state.stage != "awaiting_producer":
                raise Denied("Missing consumer proof")
        elif (state.stage != "complete" or state.accepted_snapshot != head
              or integrated != s.effects.read("consumer-" + integrated["operation"])
              or integrated != _consumer_proof(s, integrated["operation"], head)):
            raise Denied("Reconcile consumer proof")
    elif (saved != proof or decision != proof or s.tdd.state(scope.unit).stage != "complete"
          or s.tdd.state(scope.unit).accepted_snapshot != record["seed"]):
        raise Denied("Reconcile dependency reuse evidence")
