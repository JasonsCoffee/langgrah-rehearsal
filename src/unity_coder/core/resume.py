"""One bounded invocation by a trusted host holding the original run lease."""
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path

from .contracts import Contract
from .execution_ledger import digest, encode, requires_review
from .executor import ProductionExecutor
from .resource_admission import Deferred
from .transitions import ArchiveConflict, _binding, _receipt_name, classify
from .ownership import confined_path
from .storage import atomic_write, file_guard
from .model_calls import ModelCalls, ModelReply


@dataclass(frozen=True)
class Resources:
    memory: int
    disk: int
    required_memory: int
    required_disk: int
    session: str

    def ready(self) -> bool:
        return (all(type(x) is int and x >= 0 for x in
                    (self.memory, self.disk, self.required_memory, self.required_disk))
                and self.memory >= self.required_memory and self.disk >= self.required_disk
                and self.session == "idle")


@dataclass(frozen=True)
class Recovery:
    actor: str
    candidate: str
    operation: str
    evidence: Mapping[str, str]
    authorize: Callable[[Mapping[str, object]], bool]


def inspect_checkpoint(path: Path, run: str, contract: Contract) -> str:
    """Inspect a checkpoint with its accompanying private evidence."""
    try:
        return classify(json.loads(path.read_bytes()), path.parent, run, contract)
    except (ValueError, OSError):
        return "corrupt"


@dataclass(frozen=True)
class _Retry:
    stage: str
    checkpoint: str
    path: str
    proof: bytes

    def current(self, worker: ProductionExecutor) -> bool:
        worker.lease.assert_held()
        if confined_path(worker.root, worker.prefix + "/cancel.json").exists():
            return False
        state = worker._read()
        if digest(state) != self.checkpoint or worker.outcome() != "operational":
            return False
        grant = json.loads(self.proof)
        target = confined_path(worker.root, self.path)
        if target.exists() and encode(json.loads(target.read_bytes())) != self.proof:
            return False
        last = state["steps"][-1]
        receipt = confined_path(worker.root, worker.prefix + "/" + _receipt_name(last))
        if receipt.exists():
            expected = dict(_binding(last, self.stage), kind="operational", decision=grant)
            if not target.exists() or encode(json.loads(receipt.read_bytes())) != encode(expected):
                return False
        return all(sha256(confined_path(worker.root, p).read_bytes()).hexdigest() == h
                   for p, h in grant["evidence"].items())

    def refusal(self, worker: ProductionExecutor, authorize: Callable[[str], bool]) -> str | None:
        if authorize(self.stage) is not True:
            return "Revalidate retry authority"
        if not self.current(worker):
            return "Verify operational proof and cancellation"
        return None

    def publish(self, worker: ProductionExecutor) -> bool:
        # Under the executor guard, after accounting and all host callbacks.
        if not self.current(worker):
            return False
        if not confined_path(worker.root, self.path).exists():
            atomic_write(worker.root, self.path, self.proof)
        return True


def _retry(worker: ProductionExecutor, state: dict, recovery: Recovery) -> _Retry:
    last = state["steps"][-1]
    result = last["result"]
    if (not isinstance(recovery.actor, str) or not recovery.actor.strip()
            or not recovery.candidate or not recovery.evidence
            or recovery.candidate != result.get("candidate_revision")
            or recovery.operation != last["operation_id"]):
        raise ValueError("Recovery does not identify this stop")
    grant = dict(format_version=1, run=worker.run_id, contract=worker.contract.sha256,
                 version=worker.contract.contract_version, operation=recovery.operation,
                 candidate=recovery.candidate, actor=recovery.actor, evidence=dict(recovery.evidence),
                 result=digest(result))
    path = worker.prefix + "/reconciled/" + digest([grant["contract"], recovery.operation]) + ".json"
    return _Retry(last["stage"], digest(state), path, encode(grant))


def waiting(reason: str, actor: str = "host", stage: str = "unknown") -> dict:
    return dict(state="waiting", stage=stage, actor=actor, reason=reason, next_action="wait")


def run_worker(worker: ProductionExecutor | None, *, authorize: Callable[[str], bool],
               limit: int = 32, recovery: Recovery | None = None,
               resources: Callable[[], Resources] | None = None) -> dict:
    """Advance the production graph's stage driver. The host owns the lease lifetime."""
    if worker is None:
        return waiting("Restore the registered host")
    if type(limit) is not int or limit < 1:
        raise ValueError("A positive stage bound is required")
    stage = "unknown"
    reason = "Check run lease and checkpoint"
    try:
        worker.lease.assert_held()
        path = confined_path(worker.root, worker.path)
        if path.exists():
            check = inspect_checkpoint(path, worker.run_id, worker.contract)
            if check == "archive-conflict":
                return waiting("Reconcile the stopped result and archive")
            if check != "current":
                return waiting("Check stop decision and retirement evidence for checkpoint: " + check)
        elif worker.progress.status() or confined_path(worker.root, worker.prefix + "/result.json").exists():
            return waiting("Restore missing checkpoint")
        for tick in range(limit + 1):
            stage = worker.stage()
            stop = worker._read() if stage == "ended" and recovery is not None else None
            reason = "Revalidate current authority and inputs"
            if authorize(stage) is not True:
                return waiting(reason, "owner", stage)
            if stage == "ended":
                outcome = worker.outcome()
                if outcome != "operational":
                    return dict(state="waiting" if outcome == "awaiting_human_review" else "ended",
                                stage=stage, outcome=outcome, actor="human" if outcome == "awaiting_human_review" else "host")
                if recovery is None:
                    return waiting("Reconcile operational stop", "owner", stage)
            if confined_path(worker.root, worker.prefix + "/cancel.json").exists():
                return waiting("Reconcile requested cancellation", "host", stage)
            if tick == limit:
                return dict(state="checkpoint", stage=stage, next_action="resume")
            retry = None
            if stop is not None and recovery is not None:
                reason = "Verify operational proof and cancellation"
                retry = _retry(worker, stop, recovery)
                refusal = retry.refusal(worker, authorize)
                if refusal:
                    return waiting(refusal, "owner", retry.stage)
                # Query the owner once with a private copy. Recheck mutable inputs afterwards.
                if recovery.authorize(json.loads(retry.proof)) is not True:
                    return waiting("Obtain owner approval for retry", "owner", retry.stage)
                refusal = retry.refusal(worker, authorize)
                if refusal:
                    return waiting(refusal, "owner", retry.stage)
            if tick == 0:
                if worker.stage() != stage:
                    return waiting("Reload changed checkpoint")
                reason = "Reconcile ledger and dispatch evidence"
                worker.budget.recover(worker.lease)
                if retry is not None and not retry.current(worker):
                    return waiting("Verify operational proof and cancellation", "owner", retry.stage)
            budget = worker.budget._read()
            if "shared" in budget and requires_review(budget):
                return waiting("Reconcile held usage or conflicting evidence", "owner", stage)
            if retry is not None:
                stage = retry.stage
            if stage in ("red", "verify", "final_verify") and resources is not None:
                reason = "Reconcile verifier session and resource capacity"
                if not resources().ready():
                    return waiting(reason, "host", stage)
            if retry is not None:
                reason = "Revalidate retry authority"
                if authorize(stage) is not True:
                    return waiting(reason, "owner", stage)
                reason = "Verify operational proof and cancellation"
                worker.resume_operational(reconcile=lambda: retry.publish(worker), bounded=True)
                recovery = None
            reason = "Reconcile pending stage evidence"
            worker.lease.assert_held()
            if confined_path(worker.root, worker.prefix + "/cancel.json").exists():
                return waiting("Reconcile requested cancellation", "host", stage)
            worker.advance(stage)
    except Deferred as exc:
        return worker.scheduling_status() or waiting(str(exc), exc.actor, stage)
    except ArchiveConflict:
        return waiting("Reconcile the stopped result and archive", "host", stage)
    except (ValueError, RuntimeError, OSError, KeyError, IndexError, TypeError):
        return waiting(reason, "host", stage)
    raise AssertionError("Bounded worker did not yield")


def replace_rejected(model: ModelCalls, prior: str, new_id: str, prompt: str, *,
                     actor: str, grant: str, candidate: str,
                     authorize: Callable[[Mapping[str, object]], bool]) -> ModelReply:
    """A separate owner decision, never invoked by automatic worker recovery."""
    gate = model.authority
    budget = model.budget
    state = budget._read()
    call = state["calls"].get(prior)
    if (not gate or not all(s.strip() for s in (prior, new_id, actor, grant, candidate))
            or new_id in state["calls"] or requires_review(state) or not call
            or "actual" not in call or not call.get("dispatched")
            or not (call.get("rejection") or call.get("outcome") == "rejected")
            or call.get("authority") != gate.path or call["version"] != len(state["cycles"])
            or state["cycles"][str(call["version"])]["sha256"] != gate.revision):
        raise ValueError("Expected a current, settled rejection and fresh operation")
    unit, limit = call["unit"], call["reserved"][1]
    identity, _ = model.identity(prior, unit, prompt, limit)
    binding = sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
    if (binding != budget.request_binding(prior)
            or (call["role"] == "coder" and limit > 50000)):
        raise ValueError("Replacement inputs differ")
    intent = dict(format_version=1, run=gate.run, contract=gate.revision, version=call["version"],
                  operation=prior, replacement=new_id, binding=binding, candidate=candidate,
                  actor=actor, grant=digest(grant), evidence=digest(call))

    def allowed() -> bool:
        now = budget._read()
        return (model.authority is gate and not requires_review(now)
                and now["cycles"] == state["cycles"] and now["calls"].get(prior) == call
                and model.identity(prior, unit, prompt, limit)[0] == identity
                and authorize(dict(intent)) is True)

    if not allowed():
        raise ValueError("Missing replacement permission")
    path = model.prefix.rsplit("/", 1)[0] + "/replacements.json"
    with file_guard(budget.root, path + ".guard"):
        target = confined_path(budget.root, path)
        claims = json.loads(target.read_bytes()) if target.exists() else []
        if any(row["operation"] == prior or row["replacement"] == new_id
               or row["grant"] == intent["grant"] for row in claims):
            raise ValueError("Replacement already claimed")
        atomic_write(budget.root, path, json.dumps([*claims, intent], sort_keys=True).encode())
    return model.generate(new_id, unit, prompt, max_output_tokens=limit,
                          stage=call["stage"], recheck=allowed)
