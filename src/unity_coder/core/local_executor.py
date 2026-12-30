"""Local composition: isolated coding, sequential verification, bounded repairs."""

from collections.abc import Callable, Mapping
from .resume import Resources, Recovery
from .production_scheduling import Schedule
from .resource_admission import Deferred
from concurrent.futures import ThreadPoolExecutor, as_completed
from copy import deepcopy
from .contract_compiler import Bundle, Compiler
from dataclasses import asdict, dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
from typing import Protocol

from .authority import Authority, Denied, Request
from .budget import BudgetLedger, BudgetExhausted, ReviewCapacity
from .ai_models import ModelError
from .governor import BudgetGovernor
from .completion import CandidateCompletion
from .constraints import LearnedConstraint, accepted_constraints
from .contracts import Unit, _object, _ref, _items
from .dispatch import ready_units
from .production_successors import ReuseScope
from . import dependency_reuse
from .dossiers import DossierUnit, emit_dossier
from .evidence import TestResult, Violation
from .execution_host import ExecutionHost
from .effects import DurableEffects
from .final_review import read_final, validate_review
from .integration import invalidate_dependents
from .executor import StepResult
from .loop_control import Attempt, Observation, RetryPolicy, RetryState
from .ownership import confined_path, portable_path
from .repair_evidence import (Archive, PreparationFeedback, identity, project, record,
                              repair_scope, repair_target)
from .review import ReviewGate, ReviewPackage
from .review_policy import Question, plan as review_plan, followup, triage, escalation
from .storage import atomic_write, file_guard
from .successor_writes import Assignment, assigned, seal_check
from .tdd import BehaviorEvidence, TDDCoordinator, UnitTDD, validate_behavior
from .verification import VerificationRequest, VerificationResult
from .workspaces import Workspace, WorkspaceCandidate, WorkspaceManager, git


@dataclass(frozen=True)
class WorkerPatch:
    files: Mapping[str, bytes]
    reason: str


class TestReviewRejected(ValueError):
    """Independent preparation feedback; not a provider transport failure."""
    __test__ = False


class ExecutionCancelled(Exception):
    """Stop new effects after active synchronous workers have reconciled."""


class CodingWorkers(Protocol):
    def code(self, unit: Unit, stage: str, files: Mapping[str, str], feedback: str, operation_id: str) -> WorkerPatch: ...
    def review_tests(self, unit: Unit, files: Mapping[str, str], operation_id: str, *,
                     coverage: dict | None = None) -> str: ...
    def final_review(self, evidence: VerificationResult, files: Mapping[str, str], operation_id: str) -> dict: ...
    def judge(self, unit: Unit, evidence: VerificationResult, files: Mapping[str, str], operation_id: str) -> tuple[str, str]: ...


Verifier = Callable[[VerificationRequest, Path, Mapping[str, Mapping[str, bytes | None]]], VerificationResult]


def _tests(raw: dict) -> TestResult:
    return TestResult(**{key: tuple(value) if isinstance(value, list) else value for key, value in raw.items()})


def _verification(raw: dict) -> VerificationResult:
    request = dict(raw["request"])
    request["test_selection"] = tuple(request["test_selection"])
    return VerificationResult(VerificationRequest(**request), raw["gate"], raw["status"],
        tuple(raw["related_units"]), tuple(Violation(**v) for v in raw["violations"]),
        tuple(raw["failed_tests"]), _tests(raw["test_result"]) if raw["test_result"] else None,
        raw["full_suite_verified"], raw["behavioral"])


class LocalExecutionServices:
    def __init__(self, manager: WorkspaceManager, integration: Workspace, budget: BudgetLedger,
                 workers: CodingWorkers, verify: Verifier, review: ReviewGate, *,
                 preflight: Callable[[], None], authority: Authority | None = None,
                 test_config_paths: tuple[str, ...] = (),
                 max_attempts: int = 3,
                 repair_materials: Callable[[str, str, object], tuple[dict, ...]] | None = None,
                 repair_access: Callable[[str], set[str]] | None = None,
                 review_routes: Mapping[str, tuple[str, str]] | None = None,
                 review_package: Callable[[VerificationRequest], ReviewPackage] | None = None,
                 resume_resources: Callable[[], Resources] | None = None,
                 recovery: Recovery | None = None,
                 review_source: Callable[[], tuple[Compiler, Bundle]] | None = None,
                 review_access: Callable[[str, dict], bool] | None = None,
                 reuse_source: Callable[[], ReuseScope] | None = None,
                 consumer_failures: Callable[[dict], bool] | None = None,
                 reuse_coverage: Callable[[dict], bool] | None = None,
                 repair_workers: CodingWorkers | None = None,
                 schedule: Schedule | None = None) -> None:
        self.review_source, self.review_access = review_source, review_access
        self.reuse_source, self.reuse_coverage = reuse_source, reuse_coverage
        self.consumer_failures = consumer_failures
        self.schedule = schedule
        if repair_workers is not None and (getattr(repair_workers,"scope_for",None) is None
                                           or getattr(workers,"scope_for",None) is not None):
            raise Denied("Mixed mode needs a legacy worker and a scoped repair worker")
        self.repair_workers = repair_workers
        self.resume_resources, self.recovery = resume_resources, recovery
        self.manager, self.integration, self.budget = manager, integration, budget
        self.workers, self.verifier, self.review, self.preflight = workers, verify, review, preflight
        self.contract, self.root = manager.contract, budget.root
        self.authority = authority
        self.repair_materials, self.repair_access = repair_materials, repair_access
        self.review_routes = dict(review_routes or {})
        if authority:
            if (authority.revision != self.contract.sha256 or authority.run != manager.run_id
                    or authority.root.resolve() != self.root.resolve()):
                raise Denied("Service authority belongs to another run")
            for unit in self.contract.units:
                if not set(unit.depends_on) <= set(authority.dependencies.get(unit.id, ())):
                    raise Denied("Incomplete steering dependencies")
            for name in ("coder", "judge_calls"):
                model = getattr(workers, name, None)
                if model is not None and getattr(model, "authority", None) is not authority:
                    raise Denied("Unbound model authority")
        self.review_package = review_package or self._default_review_package
        self.prefix = review.lifecycle.prefix + f"/services-v{self.contract.contract_version}"
        if (review.lifecycle.run_id != manager.run_id or review.lifecycle.contract_sha256 != self.contract.sha256
            or review.root.resolve() != budget.root.resolve() or budget.path != review.lifecycle.prefix + "/budget.json"):
            raise ValueError("Local service resource identity mismatch")
        self.tdd = TDDCoordinator(self.contract, integration.path, manager.rules,
                                  test_config_paths=test_config_paths, protected_paths=manager.frozen_paths)
        self.archive = Archive(self.root, self.prefix + "/originals")
        self.retry = RetryPolicy(max_attempts=max_attempts)
        self.state: dict = {"group":[], "patches":{}, "snapshots":{}, "verification":None, "feedback":"",
                            "preparation_feedback":{}}
        self.active_verification: str | None = None
        self.activity: dict[str,str] = {}
        self.effects = DurableEffects(self.root,self.prefix+'/effects',manager,integration)
        saved = confined_path(self.root, self.prefix + "/state.json")
        if saved.exists():
            self._restore(json.loads(saved.read_bytes()))

    def _files(self) -> dict[str, bytes]:
        revision = git(self.integration.path,"rev-parse","HEAD").decode().strip()
        paths = git(self.integration.path,"ls-tree","-r","--name-only","-z",revision).decode().split("\0")
        return {p:confined_path(self.integration.path,p).read_bytes() for p in paths if p}

    def validate_reuse(self) -> None:
        dependency_reuse.validate(self)

    def validate_test_review(self) -> dict[str, dict]:
        """Preflight every author before the first disclosure, including on recovery."""
        spec = self.contract.spec
        root = self.integration.path
        target = confined_path(root, spec.path)
        if not target.is_file() or sha256(raw := target.read_bytes()).hexdigest() != spec.sha256:
            raise ValueError("Missing or changed review specification")
        production = any(line.startswith(b"Production plan SHA-256 ") for line in raw.splitlines())
        if not production and self.review_source is None and self.review_access is None:
            return {}
        if not production or not self.review_source or not self.review_access:
            raise ValueError("Restore production review resolver, commitment and disclosure rights")
        resolved = self.review_source()
        if not isinstance(resolved, tuple) or len(resolved) != 2:
            raise ValueError("Restore the compiler and published review bundle")
        compiler, bundle = resolved
        if not isinstance(compiler, Compiler) or not isinstance(bundle, Bundle):
            raise ValueError("Missing compiler admission for review")
        if self.contract.contract_version == 4:
            grant = compiler.revision_grant
            if not grant or grant.run != self.manager.run_id or self.budget.limits[2] < 4:
                raise Denied("Wrong successor run or cycle limit")
            grant.check(bundle)
        candidate = git(root, "rev-parse", "HEAD").decode().strip()
        packets = compiler.review_packets(bundle, self.contract, root, self.manager.rules, candidate)
        for uid, packet in packets.items():
            if self.review_access(uid, deepcopy(packet)) is not True:
                raise Denied(f"Missing review disclosure permission for {uid}")
        return packets

    @staticmethod
    def _review_identity(uid: str, packet: dict | None) -> dict:
        if packet is None:
            return {"unit": uid}
        coverage = packet["coverage"]
        return dict(unit=uid, candidate=coverage["candidate"], contract=coverage["contract"],
                    test_hash=coverage["test_hash"], coverage=identity(packet))

    def _test_verdict(self, unit: Unit, operation: str, packet: dict | None) -> dict:
        binding = self._review_identity(unit.id, packet)
        token = operation + "-review-" + unit.id

        def request() -> dict[str, str]:
            try:
                if packet is None:
                    explanation = self.workers.review_tests(unit, self._context(), token)
                else:
                    explanation = self.workers.review_tests(
                        unit, dict(packet["files"]), token, coverage=deepcopy(packet["coverage"]))
                return {"explanation": explanation}
            except TestReviewRejected as exc:
                return {"rejected": str(exc)}

        candidate = git(self.integration.path, "rev-parse", "HEAD").decode().strip()
        self._authorize_review("tests", unit.id, operation, candidate)
        if packet and self.validate_test_review()[unit.id] != packet:
            raise ValueError("Test review changed before disclosure")
        verdict = self.effects.call("review-" + operation + "-" + unit.id, binding, request)
        if packet and self.validate_test_review()[unit.id] != packet:
            raise ValueError("Test review changed during disclosure")
        return verdict

    def _context(self) -> dict[str, str]:
        paths = {p for u in self.contract.units if u.status == "active" for p in u.owns}
        paths.add(self.contract.spec.path)
        profile = self.contract.coding_profile_ref
        raw = confined_path(self.integration.path, profile.path).read_bytes()
        if sha256(raw).hexdigest() != profile.sha256:
            raise ValueError("Coding profile hash changed before dispatch")
        policy = _object(json.loads(raw))
        paths.add(profile.path)
        for reference in _items(policy.get("rules", [])):
            paths.add(_ref(reference, self.integration.path).path)
        return {p:confined_path(self.integration.path,p).read_text(encoding="utf-8")
                for p in sorted(paths) if confined_path(self.integration.path,p).is_file()}

    def _save(self) -> dict:
        payload = {"contract_sha256":self.contract.sha256, "state":self.state,
                   "candidate_revision":git(self.integration.path,"rev-parse","HEAD").decode().strip(),
                   "tdd": {"states":{u:asdict(s) for u,s in self.tdd._states.items()},
                           "reviews":self.tdd._reviews,"frozen":self.tdd._frozen_hashes,
                           "baseline_hashes":self.tdd._baseline_test_hashes,
                           "green":{u:{p:v.hex() if v is not None else None for p,v in files.items()}
                                    for u,files in self.tdd._green_files.items()}},
                   "retry":{u:asdict(self.retry.state(u)) for u in self.tdd.units}}
        atomic_write(self.root,self.prefix + "/state.json",json.dumps(payload,sort_keys=True).encode())
        return payload

    def _restore(self, payload: dict) -> None:
        if payload["contract_sha256"] != self.contract.sha256:
            raise ValueError("Local executor checkpoint contract changed")
        if payload.get("candidate_revision") != git(self.integration.path,"rev-parse","HEAD").decode().strip():
            transaction=self.effects.read('transaction')
            head=git(self.integration.path,'rev-parse','HEAD').decode().strip()
            completion_recovered = False
            if transaction and not transaction.get('complete') and transaction['stage'] == 'finalize':
                evidence = _verification(transaction['checkpoint']['state']['verification'])
                completion = CandidateCompletion(self.manager,self.integration,self.review)
                intent_path = confined_path(self.root,completion.path)
                if intent_path.exists():
                    intent = json.loads(intent_path.read_bytes())
                    if intent['before'] == payload['candidate_revision'] and intent['after'] == head:
                        self._complete(evidence.request)
                        completion_recovered = True
            if (not transaction or transaction.get('complete') or
                not (completion_recovered or self.effects.reconciles(payload['candidate_revision'],head))):
                raise ValueError("Checkpoint candidate changed; reconcile external effects")
        self.state = payload["state"]
        saved = payload["tdd"]
        states = {}
        for unit, raw in saved["states"].items():
            raw = dict(raw)
            baseline = raw["baseline"]
            if baseline:
                raw["baseline"] = BehaviorEvidence(baseline["snapshot"],tuple(baseline["requested"]),
                                                   _tests(baseline["result"]),baseline["failure_kind"])
            states[unit] = UnitTDD(**raw)
        if set(states) != set(self.tdd.units):
            raise ValueError("Checkpoint unit membership changed")
        self.tdd._states, self.tdd._reviews = states, saved["reviews"]
        self.tdd._frozen_hashes, self.tdd._baseline_test_hashes = saved["frozen"], saved["baseline_hashes"]
        self.tdd._green_files = {u:{p:bytes.fromhex(v) if v is not None else None for p,v in files.items()}
                                for u,files in saved["green"].items()}
        def observation(raw):
            return Observation(**(raw | {"failing":tuple(raw["failing"]), "selection":tuple(raw["selection"])})) if raw else None
        retries = {}
        for unit, raw in payload["retry"].items():
            retries[unit] = RetryState(raw["failed_attempts"],raw["regressions"],observation(raw["previous"]),
                tuple(Attempt(a["stage"],a["trend"],observation(a["observation"])) for a in raw["history"]),raw["escalated"])
        self.retry = RetryPolicy(max_attempts=self.retry.max_attempts,states=retries)
        if self.tdd.frozen:
            self.tdd.assert_frozen()

    def _statuses(self) -> dict[str,str]:
        return {u:self.tdd.state(u).stage for u in self.tdd.units}

    def _default_review_package(self, request: VerificationRequest) -> ReviewPackage:
        reference = self.contract.presentation_ref
        raw = confined_path(self.integration.path,reference.path).read_bytes()
        if sha256(raw).hexdigest() != reference.sha256:
            raise ValueError('Presentation changed before human review')
        manifest = _object(json.loads(raw))
        if manifest:
            # Visual targets require Architect-authored interaction instructions;
            # serialized mutations alone do not describe how a human reviews UX.
            instructions = manifest.get('instructions','')
            entries = tuple(manifest.get('entries',()))
            references = tuple(dict.fromkeys(asset['reference'] for asset in manifest.get('assets',())))
            return ReviewPackage(request,'visual',entries,instructions,(instructions,),references,
                'Review behavior and layout against the references; placeholder artwork is not final-art polish.')
        # Empty presentation is an explicit code-only contract, used by headless fixtures.
        return ReviewPackage(request,'code',(self.contract.spec.path,),
            'Inspect the candidate source and specification alongside its recorded verification evidence.',
            tuple(link.criterion for link in self.contract.test_links),(),
            'No visual presentation is declared; this review does not accept visual artwork or layout.')

    def confirm_constraints(self, request: VerificationRequest, entries: tuple[LearnedConstraint, ...]) -> None:
        """Trusted host input after human approval, before resuming finalization."""
        completion = CandidateCompletion(self.manager,self.integration,self.review)
        with file_guard(self.root,self.prefix+'/constraints.guard'), file_guard(self.root,completion.guard):
            if self.review.state().get('request') != json.loads(json.dumps(asdict(request))):
                raise ValueError('Constraint confirmation belongs to another review')
            original = completion._files(request.candidate_revision).get('AGENTS.md',b'')
            accepted_constraints(self.review,candidate_revision=request.candidate_revision,
                contract_version=request.contract_version,original=original,entries=entries)
            record = {'request':asdict(request),'entries':[asdict(entry) for entry in entries]}
            content = json.dumps(record,sort_keys=True).encode()
            path = self.prefix+'/confirmed-constraints.json'
            existing = confined_path(self.root,path)
            if existing.exists():
                if existing.read_bytes() != content:
                    raise ValueError('Confirmed constraints are immutable')
                return
            if confined_path(self.root,completion.path).exists():
                raise ValueError('Completion already started')
            atomic_write(self.root,path,content)

    def _completion_entries(self, request: VerificationRequest) -> tuple[LearnedConstraint, ...]:
        path = confined_path(self.root,self.prefix+'/confirmed-constraints.json')
        if not path.exists():
            return ()
        record = json.loads(path.read_bytes())
        if record['request'] != json.loads(json.dumps(asdict(request))):
            raise ValueError('Confirmed constraint candidate changed')
        return tuple(LearnedConstraint(**entry) for entry in record['entries'])

    def _complete(self, request: VerificationRequest) -> dict[str, object]:
        # Serialize selection of confirmed entries with confirmation itself, not
        # just the later Git publication, so a successful confirmation cannot be lost.
        with file_guard(self.root,self.prefix+'/constraints.guard'):
            if self.authority:
                self.review.check_scope(self.review.state(), complete=True)
                self.authority.require(Request("engine", "*", "complete", "finalize", self.integration.branch),
                                       operation_id=request.candidate_revision,
                                       identity=json.dumps(asdict(request), sort_keys=True),
                                       consume=True, durable=True)
            return CandidateCompletion(self.manager,self.integration,self.review).complete(
                request,self._completion_entries(request))

    def progress_snapshot(self) -> tuple[dict[str,str], dict[str,int], str | None]:
        return (self._statuses() | self.activity,{u:self.retry.state(u).failed_attempts + self.tdd.state(u).preparation_attempts
                                 for u in self.tdd.units},self.active_verification)

    def _check_cancel(self) -> None:
        if self.authority and self.authority.status("*") == "cancel":
            raise ExecutionCancelled()
        path = confined_path(self.root,self.review.lifecycle.prefix + "/cancel.json")
        if path.exists():
            record = json.loads(path.read_bytes())
            if record.get("requested") is True:
                if record.get("contract_sha256",self.contract.sha256) != self.contract.sha256:
                    raise ValueError("Cancellation belongs to another contract")
                raise ExecutionCancelled()

    def reconcile(self, stage: str, operation_id: str) -> StepResult:
        path = confined_path(self.root,self.prefix + "/receipts/" + operation_id + ".json")
        if not path.exists():
            transaction=self.effects.read('transaction')
            if not transaction or transaction['stage']!=stage or transaction['operation']!=operation_id:
                raise ValueError("Pending effects require host reconciliation; no automatic replay")
            self._restore(transaction['checkpoint'])
            return self.step(stage,operation_id)
        receipt = json.loads(path.read_bytes())
        if receipt["stage"] != stage:
            raise ValueError("Service receipt stage changed")
        if stage == "prepare":
            for uid, packet in self.validate_test_review().items():
                effect = self.effects.read("review-" + operation_id + "-" + uid)
                if not effect or effect["identity"] != self._review_identity(uid, packet):
                    raise ValueError("Missing or stale test review receipt")
                self._authorize_review("tests", uid, operation_id, packet["coverage"]["candidate"], replay=True)
                if "result" not in effect:
                    raise ValueError("Unsettled test review requires reconciliation")
                if "rejected" in effect["result"]:
                    break
        self._restore(receipt["checkpoint"])
        self.validate_reuse()
        report = receipt["report"]
        return StepResult(report["next_stage"],report["units"],report["result"])

    def step(self, stage: str, operation_id: str) -> StepResult:
        self.preflight()
        if self.schedule and (self.schedule.run, self.schedule.revision) != (
                self.manager.run_id, self.contract.sha256):
            raise Deferred("Restore the authorized schedule")
        if self.authority and getattr(self.workers, "judge_calls", None) is not None:
            self.budget.require_final(self.workers.token_budgets.final_review)
        self.manager._assert_handle(self.integration,"integration")
        if git(self.integration.path,"status","--porcelain"):
            raise ValueError("Dirty integration candidate requires reconciliation")
        if self.tdd.frozen:
            self.tdd.assert_frozen()
        dependency_reuse.validate(self, enroll=stage == "prepare")
        transaction=self.effects.read('transaction')
        if not transaction or transaction['operation']!=operation_id:
            self.effects.write('transaction',{'stage':stage,'operation':operation_id,'checkpoint':self._save(),'complete':False})
        try:
            self._check_cancel()
            if self.authority and self.authority.status("*") != "active":
                raise Denied("Run intervention requires reconciliation")
            report = self._step(stage,operation_id)
            self._check_cancel()
        except ExecutionCancelled:
            report = self._end("cancelled","Explicit cancellation; active workers reconciled",
                               (self.state["evidence_ref"],) if self.state.get("evidence_ref") else ())
        except ReviewCapacity:
            report = self._end("operational", "Insufficient capacity for mandatory independent review", ())
        except BudgetExhausted as exc:
            # ThreadPoolExecutor's context has joined all coding callbacks before
            # this catch; already admitted candidates remain journaled for the governor.
            result = BudgetGovernor(self.manager,self.integration,self.budget).abandon(
                reconcile_workers=lambda:True,input_tokens=exc.input_tokens,output_tokens=exc.output_tokens)
            report = StepResult("ended",self._statuses(),result)
        except ModelError as error:
            try:self._check_cancel()
            except ExecutionCancelled:
                report = self._end('cancelled','Explicit cancellation; uncertain worker receipts retained',())
            else:
                reason = ("Model exceeded dispatch allocation. Reconcile usage before recovery."
                          if error.diagnostics.get("failure_kind") == "allocation_overrun"
                          else "Model transport requires reconciliation")
                report = self._end("operational", reason, ())
        except Exception:
            try:self._check_cancel()
            except ExecutionCancelled:
                report=self._end('cancelled','Explicit cancellation; workers reconciled',())
            else:raise
        finally:
            self.activity.clear()
        checkpoint = self._save()
        atomic_write(self.root,self.prefix + "/receipts/" + operation_id + ".json",
                     json.dumps({"stage":stage,"report":asdict(report),"checkpoint":checkpoint},sort_keys=True).encode())
        transaction=self.effects.read('transaction')
        self.effects.write('transaction',dict(transaction,complete=True))
        return report

    def _finding(self, operation: str, gate: str, candidate: str, classes: dict[str, str],
                 observed: object, reproduce: str, recheck: str, *, excerpt: str = "",
                 disposition: str = "blocking", severity: str = "error") -> dict:
        units = [self.tdd.units[uid] for uid in sorted(classes)]
        original = self.archive.put(candidate, gate, observed, reproduce)
        extra = self.repair_materials(candidate, gate, observed) if self.repair_materials else ()
        item = record(self.state.setdefault("finding_history", []), run=self.manager.run_id,
                      contract=self.contract.sha256, operation=operation, candidate=candidate,
                      gate=gate, classes=classes, observed=observed, evidence=[original, *extra],
                      expected=" | ".join(u.instructions for u in units),
                      requirement=" | ".join(sorted({u.spec_ref for u in units})),
                      scope={u.id: u.owns for u in units}, reproduce=reproduce, recheck=recheck,
                      excerpt=excerpt, disposition=disposition, severity=severity)
        ref = self.archive.put(candidate, "finding", item, reproduce)
        ref.update(candidate=candidate, occurrence=item["occurrence"])
        if disposition == "blocking":
            pending = self.state.setdefault("repairs", {})
            for uid in classes:
                refs = pending.setdefault(uid, [])
                if ref not in refs:
                    refs.append(ref)
        return item

    def _diagnostics(self, evidence: VerificationResult, operation: str, classes: dict[str, str]) -> None:
        request = evidence.request
        candidate = request.candidate_revision
        for uid in classes:
            self.state.setdefault("repairs", {}).pop(uid, None)
        reproduce = json.dumps(asdict(request), sort_keys=True)
        for violation in evidence.violations:
            excerpt = ""
            if violation.file:
                path = portable_path(violation.file)
                if evidence.gate == "compile":
                    # The integrated checkout may already have been restored.
                    source = git(self.integration.path, "show", candidate + ":" + path).decode()
                    lines = source.splitlines()
                    if violation.line and violation.line > len(lines):
                        raise ValueError("Diagnostic outside verified source")
                    center = (violation.line or 1) - 1
                    excerpt = "\n".join(lines[max(0, center-1):center+2])
            self._finding(operation, evidence.gate, candidate, classes, asdict(violation),
                          reproduce, "recompile" if evidence.gate == "compile" else "repeat " + evidence.gate,
                          excerpt=excerpt)
        if evidence.failed_tests:
            messages = list(evidence.test_result.messages) if evidence.test_result else []
            by_test = {test: [] for test in evidence.failed_tests}
            for message in messages:
                matches = [name for name in by_test if message.startswith(name + ": ")]
                if len(matches) == 1:
                    by_test[matches[0]].append(message)
                elif len(by_test) == 1:
                    by_test[evidence.failed_tests[0]].append(message)
                else:
                    raise ValueError("Ambiguous assertion needs independent attribution")
            for test in evidence.failed_tests:
                owners = {uid for link in self.contract.test_links if link.test_id == test
                          for uid in link.implementing_units}
                affected = {u:c for u,c in classes.items() if u in owners} or classes
                self._finding(operation, evidence.gate, candidate, affected,
                              dict(test=test, messages=by_test[test]), reproduce, "rerun " + test)

    def _feedback(self, plan: dict, uid: str) -> str:
        refs = plan.get("repairs", {}).get(uid, [])
        if plan["stage"] == "test_authoring":
            feedback = plan.get("preparation_feedback", {}).get(uid, "")
        else:
            feedback = plan.get("feedback", "")
        if not refs:
            if feedback and plan["stage"] != "test_authoring":
                raise ValueError("Legacy repair requires fresh verification")
            return feedback
        findings = project(self.archive, refs, uid, self.contract.sha256,
                           self.repair_access(uid) if self.repair_access else set())
        authoring = plan["stage"] == "test_authoring"
        for finding in findings:
            kind = finding["defect_class"]
            if kind == "implementation" and finding["gate"] in ("preparation", "setup"):
                kind = "test"
            if repair_target(kind, uid, frozen=not authoring) != uid:
                raise ValueError("Repair requires independent review or planning")
            scope = repair_scope(uid, tuple(finding["classes"]), finding["scope"], (), "")
            if not set(scope) <= set(self.tdd.units[uid].owns):
                raise ValueError("Repair exceeds approved unit scope")
        if authoring:
            return PreparationFeedback(feedback, findings)
        return json.dumps({"findings":findings}, sort_keys=True)

    def _code(self, group: tuple[str,...], stage: str, operation: str) -> None:
        if not group:
            raise ValueError("No schedulable coding units")
        if self.schedule is None:
            self._run_group(group, stage, operation, lambda: None)
            return
        plan = self.effects.read("code-" + operation)
        revision = plan["base"] if plan else git(self.integration.path, "rev-parse", "HEAD").decode().strip()
        interrupted = None
        with self.schedule.reserve(group, stage, revision, operation) as check:
            try:
                self._run_group(group, stage, operation, check)
            except InterruptedError as exc:
                # The pool has joined. Release only after every worker returned
                # a durable response. An uncertain send still needs reconciliation.
                if not (self.authority and self.authority.successors and all(
                        "result" in (self.effects.read(f"worker-{operation}-{uid}") or {})
                        for uid in group)):
                    raise
                interrupted = exc
        if interrupted:
            raise interrupted

    def _run_group(self, group: tuple[str, ...], stage: str, operation: str,
                   check: Callable[[], None]) -> None:
        repairs = {u:self.state.get("repairs", {}).get(u, []) for u in group}
        self.effects.repair_plan("repair-"+operation, repairs)
        routes = {uid:"compact-v1" for uid in group if (
            getattr(self.workers,"scope_for",None) is not None
            or (self.repair_workers is not None and repairs[uid] and stage != "test_authoring"))}
        plan=self.effects.read('code-'+operation)
        if plan is None:
            plan={'repairs':repairs,'base':git(self.integration.path,"rev-parse","HEAD").decode().strip(),
                  'group':list(group),'stage':stage,'context':self._context(),'feedback':self.state['feedback'],
                  'preparation_feedback':dict(self.state.get('preparation_feedback',{})),
                  'snapshots':{u:{p:confined_path(self.integration.path,p).read_bytes().hex()
                                 if confined_path(self.integration.path,p).is_file() else None
                                 for p in self.tdd.units[u].owns} for u in group}}
            if routes:
                plan["routes"] = routes
            self.effects.write('code-'+operation,plan)
        if plan.get("routes",{}) != routes:
            raise Denied("Coding format changed during recovery")
        if plan.get("repairs", repairs) != repairs or ("repairs" not in plan and any(repairs.values())):
            raise ValueError("Stale repair plan")
        if plan['group']!=list(group) or plan['stage']!=stage:raise ValueError('Coding plan changed')
        # A reconciled parallel stop can leave a peer already admitted. Keep
        # its patch for full verification without repeating the worker or TDD transition.
        retained = {}
        if stage == "refactor":
            for uid in group:
                status = self.tdd.state(uid).stage
                if status == "green_verified":
                    continue
                patch = self.state["patches"].get(uid)
                if (status not in ("complete", "refactor_coding") or patch is None
                        or bool(patch) != (status == "refactor_coding")):
                    raise ValueError("Inconsistent partial refactor checkpoint")
                retained[uid] = patch
            group = tuple(uid for uid in group if uid not in retained)
            if not group:
                return
        if "reuse" in self.state and self.state["reuse"]["unit"] in group:
            raise Denied("Protected dependency requires replanning")
        base = plan['base']
        frozen = tuple(self.tdd._frozen_hashes or {}) + self.manager.frozen_paths
        isolated = WorkspaceManager(self.manager.repository,self.manager.workspace_root,self.contract,self.manager.rules,
                                    run_id=self.manager.run_id + "-" + operation,imported_roots=(),frozen_paths=frozen)
        handles = {}
        context = plan['context']
        for unit_id in group:
            unit = self.tdd.units[unit_id]
            dependencies = {d:self.contract.sha256 if self.tdd.units[d].interfaces else base for d in unit.depends_on}
            path=isolated.workspace_root/isolated.run_id/f'unit-v{self.contract.contract_version}-{unit_id}'
            handles[unit_id] = (isolated.reopen_unit(unit_id,base,dependencies) if path.exists()
                                else isolated.create_unit(unit_id,base,dependencies))
            self.state["snapshots"][unit_id] = plan['snapshots'][unit_id]
        assignments = {}
        if self.authority and stage in ("green", "refactor"):
            assignments = {uid: Assignment(self, self.authority, handles[uid], operation, stage, uid, check)
                           for uid in group}

        def generate(unit_id: str):
            unit = self.tdd.units[unit_id]
            self._check_cancel()
            check()
            self.activity[unit_id]=stage+'_coding'
            if self.authority:
                self.authority.require(Request("coder", unit_id, "work", stage, self.integration.branch),
                                       operation_id=operation+"-"+unit_id, identity=base,
                                       consume=True, durable=True)
            token = operation+'-'+unit_id
            identity = {'stage':stage,'unit':unit_id,'base':base}
            assignment = assignments.get(unit_id)
            bound = assignment if assignment and assignment.gate.successors else None
            if bound:
                identity["proof"] = bound.bind()
            prepared = None
            workers = self.workers
            if unit_id in routes:
                if self.repair_workers is not None:
                    workers = self.repair_workers
                    coder = workers.coder
                    if (coder.authority is not self.authority or coder.budget is not self.budget
                            or coder.client.config != self.workers.coder.client.config
                            or coder.route is not self.workers.coder.route
                            or workers.token_budgets != self.workers.token_budgets
                            or workers.context_requirements != self.workers.context_requirements):
                        raise Denied("Unbound repair worker")
                self.tdd.assert_frozen()
                feedback = self._feedback(plan, unit_id)
                exact = dict(context)
                for path, hex_data in plan["snapshots"][unit_id].items():
                    if hex_data is not None:
                        exact[path] = bytes.fromhex(hex_data).decode()

                def current() -> bool:
                    self.tdd.assert_frozen()
                    fresh = self._context()
                    path = work.scope.path
                    if (self._feedback(plan,unit_id) != feedback
                            or any(fresh.get(p) != context.get(p) for p in work.required if p != path)):
                        return False
                    # The plan stores universal-newline text. The target pin and
                    # edit interval are both verified against the byte snapshot.
                    if path in work.required:
                        original = work.raw.decode().replace("\r\n", "\n").replace("\r", "\n")
                        if (context.get(path) != original
                                or plan["snapshots"][unit_id].get(path) != work.raw.hex()):
                            return False
                    return self.effects.repair_target_current(
                        token, identity, handles[unit_id], path, work.raw
                    )

                work = workers.prepare(unit,stage,exact,feedback,token,base=base,frozen=frozen)
                if work is None:
                    raise Denied("Missing required assignment")
                if plan.get("repairs",{}).get(unit_id):
                    findings = json.loads(feedback)["findings"]
                    if not any(work.scope.path in finding["scope"] for finding in findings):
                        raise Denied("Target is outside the diagnosed repair")
                initial_guard = work.guard

                def guard() -> None:
                    initial_guard()
                    if not current():
                        raise Denied("Changed source or required context")

                prepared = replace(work,guard=guard)
                identity["package"] = work.package.audit()
                identity["backend"] = work.backend
                guard()
            def invoke() -> dict:
                if prepared is not None:
                    patch = workers.code_prepared(unit,prepared,token)
                else:
                    feedback = self._feedback(plan, unit_id)
                    if getattr(workers,"scope_for",None) is not None:
                        raise Denied("Unexpected scoped route")
                    patch=workers.code(unit,stage,context,feedback,token)
                return {'files':{p:v.hex() for p,v in patch.files.items()},'reason':patch.reason}
            check()
            with assigned(assignment):
                saved=self.effects.call('worker-'+token,identity,invoke)
            patch=WorkerPatch({p:bytes.fromhex(v) for p,v in saved['files'].items()},saved['reason'])
            self.tdd.validate_patch(unit_id,patch.files)
            if not patch.reason.strip():
                raise ValueError("Worker patch requires rationale")
            host = ExecutionHost(handles[unit_id],self.contract,self.manager.rules,
                                 frozen_paths=frozen, authority=self.authority, assignment=bound)
            if prepared is None:
                for path, content in patch.files.items():
                    host.write_file(path,content)
                candidate = isolated.capture(handles[unit_id])
            else:
                originals = {p:bytes.fromhex(v) if v is not None else None
                             for p,v in plan["snapshots"][unit_id].items()}
                self.tdd.validate_repair(unit_id,stage,patch.files,originals)
                scope = prepared.scope
                if set(patch.files) - {scope.path}:
                    raise Denied("Unexpected repair target")
                if patch.files:
                    data = patch.files[scope.path]
                    if (len(data) < prepared.package.start + len(prepared.raw) - prepared.package.end
                            or not data.startswith(prepared.raw[:prepared.package.start])
                            or not data.endswith(prepared.raw[prepared.package.end:])
                            or scope.adapter.parse_check(patch.files)
                            or scope.adapter.check_interfaces(patch.files,unit.interfaces)):
                        raise Denied("Invalid captured repair")
                prepared.guard()
                host.write_batch(patch.files,originals)
                candidate = isolated.capture(handles[unit_id])
                expected = {p:v for p,v in patch.files.items() if originals[p] != v}
                if dict(candidate.changes) != expected:
                    raise Denied("Incomplete or unexpected capture")
                prepared.guard()
            result=candidate, patch.reason, prepared
            self.activity[unit_id]='awaiting_verification'
            return result
        self.state["patches"] = retained
        admitted: set[str] = set()
        check()
        with ThreadPoolExecutor(max_workers=len(group),thread_name_prefix="coding-unit") as pool:
            futures = [pool.submit(generate,unit_id) for unit_id in group]
            blocked = None
            for future in as_completed(futures):
                try:
                    candidate,reason,work = future.result()
                    self._check_cancel()
                    if self.authority:
                        self.authority.require(
                            Request("engine", candidate.unit_id, "integrate", stage, self.integration.branch),
                            operation_id=operation+"-"+candidate.unit_id, identity=base, consume=True, durable=True)
                except Denied as error:
                    blocked = error
                    continue
                if work is not None:
                    work.guard()
                assignment = assignments.get(candidate.unit_id)
                if assignment and assignment.gate.successors:
                    assignment.integrate(candidate)
                else:
                    self.effects.apply(operation+'-'+candidate.unit_id,candidate)
                admitted.add(candidate.unit_id)
                self.state["patches"][candidate.unit_id] = {p:v.hex() if v is not None else None for p,v in candidate.changes.items()}
                if stage == "refactor" and not candidate.changes:
                    self.tdd.finish_refactor(candidate.unit_id,reason=reason)
                elif stage == "refactor":
                    self.tdd.begin_refactor(candidate.unit_id)
                # Early focused evidence is provisional: final integrated evidence
                # still governs Green/Refactor and review. No peer can change the
                # coordinator snapshot while this blocking verifier call runs.
                if stage == 'green' and any(not f.done() for f in futures):
                    eligible = tuple(u for u in sorted(admitted) if all(
                        set(link.implementing_units) <= admitted for link in self.contract.test_links
                        if u in link.implementing_units))
                    if eligible:
                        previous=self.state['group']
                        self.state['group']=list(eligible)
                        try:
                            early=self._verify(operation+'-early-'+candidate.unit_id,full=False)
                            if early.status=='operational':raise ModelError('Early verification requires reconciliation')
                        finally:self.state['group']=previous
            if blocked:
                # Successful peers have durable receipts. Resume the pending
                # transaction only after reconciliation, never reissue their calls.
                raise blocked

    def _verify(self, operation: str, *, full: bool) -> VerificationResult:
        selection = tuple(link.test_id for link in self.contract.test_links) if full else tuple(dict.fromkeys(
            test for unit in self.state["group"] for test in self.tdd.units[unit].acceptance))
        revision = git(self.integration.path,"rev-parse","HEAD").decode().strip()
        request = VerificationRequest(operation,self.manager.run_id,self.contract.contract_version,self.contract.sha256,
            revision,self.contract.presentation_ref.sha256,self.contract.coding_profile_ref.sha256,
            self.contract.environment_ref.sha256,selection,full)
        previous = self.effects.read('verify-'+operation)
        if previous and 'result' in previous:
            verified_revision = previous['identity']['request']['candidate_revision']
            if verified_revision != revision:
                if not self.effects.reconciles(verified_revision,revision):
                    raise ValueError('Verification receipt is not followed by recorded effects')
                request = replace(request,candidate_revision=verified_revision)
        patches = {u:{p:bytes.fromhex(v) if v is not None else None for p,v in files.items()}
                   for u,files in self.state["patches"].items()}
        self._check_cancel()
        if self.resume_resources and not (previous and 'result' in previous):
            if not self.resume_resources().ready():
                raise ValueError("Reconcile verifier resources before dispatch")
        self.active_verification = revision
        prior_activity=dict(self.activity)
        self.activity.update({u:'verifying' for u in self.state['group']})
        try:
            def invoke() -> dict:
                return asdict(self.verifier(request, self.integration.path, patches))

            key = "verify-" + operation
            binding = {"request": json.loads(json.dumps(asdict(request)))}
            if self.schedule is None or (previous and "result" in previous):
                saved = self.effects.call(key, binding, invoke)
            else:
                with self.schedule.reserve(("verifier",), "verify", revision, operation) as check:
                    check()
                    saved = self.effects.call(key, binding, invoke)
            evidence = _verification(saved)
        finally:
            self.active_verification = None
            for unit in self.state['group']:
                if unit in prior_activity:self.activity[unit]=prior_activity[unit]
                else:self.activity.pop(unit,None)
        if evidence.request != request or git(self.integration.path,"rev-parse","HEAD").decode().strip() != revision:
            raise ValueError("Verification returned stale candidate identity")
        self.tdd.assert_frozen() if self.tdd.frozen else None
        ref = self.prefix + "/evidence/" + operation + ".json"
        atomic_write(self.root,ref,json.dumps(asdict(evidence),sort_keys=True).encode())
        self.state.update(verification=asdict(evidence),evidence_ref=ref)
        self._check_cancel()
        return evidence

    def _end(self, outcome: str, reason: str, refs: tuple[str,...]) -> StepResult:
        result = self.review.lifecycle.finish(outcome,candidate_revision=git(self.integration.path,"rev-parse","HEAD").decode().strip(),
                                              reason=reason,evidence_refs=refs)
        return StepResult("ended",self._statuses(),result)

    def _pinned_rework(self, packets: dict[str, dict], authors: set[str], operation: str,
                        reason: str, *, baseline: str = "") -> StepResult:
        defects = []
        for uid in sorted(authors):
            coverage = packets[uid]["coverage"]
            ref = f"{self.prefix}/evidence/{operation}-review-{uid}.json"
            stage = "setup" if baseline else "preparation"
            evidence = dict(unit_id=uid, contract_sha256=self.contract.sha256, reason=reason,
                            stage=stage, links=coverage["links"], check_digest=coverage["check_digest"],
                            tasks={k: v["task"] for k, v in coverage["features"].items()},
                            binding=self._review_identity(uid, packets[uid]))
            if baseline:
                evidence["baseline"] = baseline
            else:
                evidence["verdict"] = {"valid": False, "explanation": reason}
            atomic_write(self.root, ref, json.dumps(evidence, sort_keys=True).encode())
            self._finding(operation, stage, coverage["candidate"], {uid: "contract"},
                          reason, ref, "revise pinned tests and repeat independent review")
            defects.append(DossierUnit(uid, "contract", ", ".join(sorted(coverage["features"])),
                                       "tests", (ref,), reason, 0, (stage,)))
        return self._contract_rework(tuple(defects), "Pinned tests require Architect revision")

    def _contract_rework(self, defects: tuple[DossierUnit,...], reason: str) -> StepResult:
        if self.contract.contract_version >= self.budget.limits[2]:
            result = BudgetGovernor(self.manager,self.integration,self.budget).abandon(
                reconcile_workers=lambda:True,cycle_exhausted=True,units=defects)
            return StepResult("ended",self._statuses(),result)
        used = self.budget.totals()
        ref = emit_dossier(self.root,self.manager.run_id,self.contract,defects,
            budget_remaining={"input_tokens":max(0,self.budget.limits[0]-used[0]),
                              "output_tokens":max(0,self.budget.limits[1]-used[1])})
        return self._end("rework",reason,(ref.as_posix(),))

    def _authorize_review(self, kind: str, unit: str, operation: str, identity: str, *,
                          replay: bool = False) -> None:
        gate = self.authority
        if gate is None:
            return
        reviewer = gate.reviewer
        if not reviewer:
            raise Denied("Missing independent reviewer")
        coder = getattr(self.workers, "coder", None)
        judge = getattr(self.workers, "judge_calls", None)
        if ((coder and coder.client.config.model not in reviewer.contributor_models)
                or (judge and judge.client.config.model != reviewer.model)):
            raise Denied("Unverified review route")
        gate.require(Request("judge", unit, "review", kind, reviewer.model),
                     operation_id=operation+"-"+unit, identity=identity, consume=True, durable=True, replay=replay)

    def adjudicate(self, evidence: VerificationResult, uid: str, topic: str,
                   reason: str, *, second: CodingWorkers | None = None,
                   session: str = "") -> str:
        """Trusted host entry. A dispute never directly changes classification or scope."""
        route = escalation(topic)
        req = evidence.request
        if (not reason.strip() or uid not in self.tdd.units or not self.authority
                or identity(self.state.get("verification")) != identity(asdict(evidence))
                or req.candidate_revision != git(self.integration.path,"rev-parse","HEAD").decode().strip()):
            raise Denied("Dispute needs current original evidence")
        key = "dispute-" + identity([req.request_id, uid, topic])
        original = confined_path(self.root, self.state["evidence_ref"]).read_bytes()
        if identity(json.loads(original)) != identity(asdict(evidence)):
            raise Denied("Dispute evidence changed")
        audit = dict(topic=topic, route=route, reason=reason, unit=uid,
                     candidate=req.candidate_revision, evidence=sha256(original).hexdigest())
        if second is None:
            self.effects.repair_plan(key+"-referral", audit)
            return route
        reviewer = self.authority.reviewer
        calls = getattr(second, "judge_calls", None)
        if (not reviewer or not session.strip() or session == reviewer.session
                or session in reviewer.contributor_sessions or calls is None
                or calls is getattr(self.workers, "judge_calls", None)
                or calls.authority is not self.authority or calls.budget is not self.budget
                or calls.client.config.model != reviewer.model or calls.client.config.role != "judge"):
            raise Denied("Unverified second review session")
        self._check_cancel()
        self.budget.require_final(self.workers.token_budgets.final_review)
        review_plan([Question(uid, req.candidate_revision, "dispute", reviewer.actor,
                              "material", second=True, reason=reason)])
        audit["session"] = identity(session)
        self.effects.repair_plan(key+"-route", audit)
        self._authorize_review("second", uid, key, identity(audit))
        self.effects.call(key, audit, lambda: dict(zip(("classification","reason"),
            second.judge(self.tdd.units[uid], evidence, self._context(), key))))
        return route

    def _judgments(self, related: tuple[str, ...], evidence: VerificationResult,
                   operation: str) -> dict[str, tuple[str, str]]:
        grouped = getattr(self.workers, "judge_group", None)
        questions = []
        for uid in related:
            # A shared access label is a host assertion. Never infer it from overlapping paths.
            access, risk = self.review_routes.get(uid, (uid if self.authority else "local", "normal"))
            questions.append(Question(uid, evidence.request.candidate_revision, evidence.gate,
                                      access if callable(grouped) else uid, risk))
        groups = review_plan(questions)
        self.effects.repair_plan("questions-"+operation, {
            "verification":identity(asdict(evidence)),
            "questions":[asdict(q) for q in questions], "groups":[list(g) for g in groups]})
        decisions = {}
        for group in groups:
            self._check_cancel()
            for uid in group:
                self._authorize_review("defect", uid, operation, evidence.request.candidate_revision)
            units = tuple(self.tdd.units[uid] for uid in group)
            if len(group) == 1:
                uid = group[0]
                result = self.effects.call("judge-"+operation+"-"+uid,
                    {"request":asdict(evidence.request),"unit":uid},
                    lambda:dict(zip(("classification","reason"),
                                    self.workers.judge(units[0],evidence,self._context(),operation+"-judge-"+uid))))
                decisions[uid] = (result["classification"], result["reason"])
                continue
            name = operation+"-group-"+sha256(json.dumps(group).encode()).hexdigest()
            result = self.effects.call(name, {"request":asdict(evidence.request),"units":group},
                                       lambda:grouped(units,evidence,self._context(),name))
            if set(result) != set(group):
                raise ModelError("Incomplete grouped review")
            decisions.update(result)
        return decisions

    def _failed(self, evidence: VerificationResult, stage: str, operation: str) -> StepResult:
        if evidence.status == "operational":
            return self._end("operational","Verification unavailable",(self.state["evidence_ref"],))
        related = evidence.related_units or tuple(self.state["group"])
        protected = self.state.get("reuse", {}).get("unit")
        if protected and (protected in related or set(evidence.failed_tests) & set(self.tdd.units[protected].acceptance)):
            unit = self.tdd.units[protected]
            defect = DossierUnit(protected, "contract", unit.spec_ref, evidence.gate,
                                 (self.state["evidence_ref"],), "Read-only dependency needs review",
                                 self.retry.state(protected).failed_attempts, ("dependency",))
            return self._contract_rework((defect,), "Review dependency scope")
        judgments = self._judgments(related, evidence, operation)
        defects = []
        for unit_id in related:
            self._check_cancel()
            unit = self.tdd.units[unit_id]
            classification, reason = judgments[unit_id]
            failures = evidence.failed_tests or tuple(identity(asdict(v)) for v in evidence.violations)
            observation = Observation(evidence.gate,failures, evidence.request.test_selection,
                self.contract.environment_ref.sha256,self.contract.sha256,self.integration.base_revision)
            action = self.retry.evaluate(unit_id,observation,judge_class=classification,stage=stage)
            if action.kind.startswith("restore"):
                changes = {p:bytes.fromhex(v) if v is not None else None for p,v in self.state["snapshots"][unit_id].items()}
                self._restore_unit(operation, unit_id, changes)
            defect_class = "contract" if action.defect_class == "contract" or action.kind == "review" else "implementation"
            defects.append(DossierUnit(unit_id,defect_class,unit.spec_ref,evidence.gate,(self.state["evidence_ref"],),
                reason,self.retry.state(unit_id).failed_attempts,tuple(a.trend or "incomparable" for a in self.retry.state(unit_id).history)))
        self._diagnostics(evidence, operation, {d.id:d.defect_class for d in defects})
        if any(defect.defect_class == "contract" for defect in defects):
            return self._contract_rework(tuple(defects),"Bounded unit repair requires contract revision")
        self.state["feedback"] = ""
        implementers = {u.id:True for u in self.tdd.units.values() if u.role == "impl"}
        unaffected = invalidate_dependents(self.contract,tuple(related),implementers)
        self.state["group"] = sorted(set(implementers) - set(unaffected))
        for unit_id in self.state["group"]:
            self.tdd._states[unit_id] = replace(self.tdd.state(unit_id),stage="green_coding")
        return StepResult("code",self._statuses())

    def _restore_unit(self, operation: str, uid: str, changes: dict[str, bytes | None]) -> str:
        name = operation + "-restore-" + uid
        prior = self.effects.read("apply-" + name)
        base = (prior["identity"]["base"] if prior else
                git(self.integration.path, "rev-parse", "HEAD").decode().strip())
        self._check_cancel()
        if self.authority:
            self.authority.require(Request("engine", uid, "integrate", "restore", self.integration.branch),
                                   operation_id=name, identity=base, consume=True, durable=True)
        return self.effects.apply(name, WorkspaceCandidate(uid, self.contract.sha256, base, {}, changes))

    def _review_actions(self, operation: str, source: str, candidate: str,
                        actions: dict[str, str], decision: dict) -> None:
        """Validate the whole restore set before consuming the first integration grant."""
        restores = {uid: self._review_files(source, uid, candidate)
                    for uid, kind in sorted(actions.items()) if kind.startswith("restore")}
        root = self.integration.path
        head = git(root, "rev-parse", "HEAD").decode().strip()
        if not restores:
            if head != candidate or self.effects.read("review-actions-" + operation) is not None:
                raise ValueError("Candidate changed during review")
            return
        self.effects.repair_plan("review-actions-" + operation, {
            "source": source, "candidate": candidate, "decision": identity(decision),
            "actions": actions, "authorized": self.authority is not None,
            "bases": {u: self.state["review_bases"][source][u] for u in restores}})
        self._check_restore_chain(operation, candidate, head, tuple(restores))
        for uid, files in restores.items():
            self._restore_unit(operation, uid, files)
        for files in restores.values():
            for path, original in files.items():
                target = confined_path(root, path)
                if (target.read_bytes() if target.exists() else None) != original:
                    raise ValueError("Restored review bytes differ from baseline")
        self.tdd.assert_frozen()
        active = {u: True for u, unit in self.tdd.units.items() if unit.role == "impl"}
        retained = invalidate_dependents(self.contract, tuple(restores), active)
        for uid in active.keys() - retained.keys():
            self.tdd._states[uid] = replace(self.tdd.state(uid), stage="green_coding",
                                            green_snapshot=None, accepted_snapshot=None, refactor_reason="")
            self.tdd._green_files.pop(uid, None)
            self.state["patches"].pop(uid, None)
        self.state["verification"] = None
        self.state.pop("final_review_ref", None)

    def _check_restore_chain(self, operation: str, candidate: str, head: str,
                             units: tuple[str, ...]) -> None:
        # Only a contiguous prefix of this exact plan may precede a resumed write.
        expected = candidate
        pending = False
        for uid in units:
            name = "apply-" + operation + "-restore-" + uid
            receipt = self.effects.read(name)
            if receipt is None:
                pending = True
                continue
            if pending or receipt["before"] != expected or receipt["identity"]["base"] != expected:
                raise ValueError("Unexpected review restoration base")
            expected = self.effects.resolve_apply(name, receipt, head)
            pending = not receipt.get("after")
        if expected != head:
            raise ValueError("Review candidate drift requires reconciliation")

    def _pin_review(self, source: str, operation: str, units: tuple[str, ...]) -> None:
        """Keep review repair inputs separate from later mechanical snapshots."""
        root = self.integration.path
        revision = git(root, "rev-parse", "HEAD").decode().strip()
        bases = self.state.setdefault("review_bases", {}).setdefault(source, {})
        for uid in units:
            files = {}
            for path in self.tdd.units[uid].owns:
                target = confined_path(root, path)
                files[path] = target.read_bytes().hex() if target.is_file() else None
            snapshot = dict(run=self.manager.run_id, contract=self.contract.sha256,
                            unit=uid, source=source, operation=operation, files=files)
            ref = self.archive.put(revision, "review-base", snapshot, operation)
            bases[uid] = dict(revision=revision, ref=ref)
        self.effects.repair_plan("baseline-" + operation, {u: bases[u] for u in units})

    def _review_files(self, source: str, uid: str, candidate: str) -> dict[str, bytes | None]:
        entry = self.state.get("review_bases", {}).get(source, {}).get(uid)
        if not isinstance(entry, dict) or not isinstance(entry.get("ref"), dict):
            raise ValueError("Missing review baseline. Reconcile before repair")
        revision, ref = entry.get("revision"), entry["ref"]
        operation = ref.get("reproduce")
        if not revision or not operation or ref.get("category") != "review-base":
            raise ValueError("Invalid review baseline")
        plan = self.effects.read("baseline-" + operation)
        if not plan or plan.get("version") != 1 or plan["refs"].get(uid) != entry:
            raise ValueError("Review baseline changed")
        snapshot, = self.archive.resolve(revision, [ref])
        files = snapshot["files"]
        unit = self.tdd.units[uid]
        if (snapshot != dict(run=self.manager.run_id, contract=self.contract.sha256,
                             unit=uid, source=source, operation=operation, files=files)
                or unit.role != "impl" or set(files) != set(unit.owns)
                or any(self.contract.owner_of(path) != uid for path in files)):
            raise ValueError("Review baseline has incompatible ownership or identity")
        git(self.integration.path, "merge-base", "--is-ancestor", revision, candidate)
        changes = {p: bytes.fromhex(v) if v is not None else None for p, v in files.items()}
        self.tdd.validate_patch(uid, changes)
        return changes

    def _final_review(self, evidence: VerificationResult, operation: str) -> StepResult | None:
        request = evidence.request
        if (not request.full_suite or not evidence.full_suite_verified or evidence.gate != "tests"
                or evidence.violations or evidence.failed_tests or not evidence.test_result
                or evidence.test_result.failed):
            raise ValueError("Final review requires passing full-suite evidence")
        reviewer = getattr(self.workers, "final_review", None)
        if not callable(reviewer):
            raise ModelError("Missing independent final reviewer")
        tests = confined_path(self.root, self.state["evidence_ref"]).read_bytes()
        identity = {"request": asdict(request), "tests_sha256": sha256(tests).hexdigest(),
                    "tasks": [asdict(t) for t in self.contract.task_links]}
        prior = self.state.get("open_final", [])
        focus = followup((f["unit_id"] + ": " + f["reason"] for f in prior),
                          self.state["group"] if prior else (),
                          (u for u in self.tdd.units if self.retry.state(u).regressions),
                          self.state.get("blocked_checks", ()))
        targeted = getattr(self.workers, "followup_review", None)
        if focus:
            identity["focus"] = list(focus)
        name = "final-review-" + operation
        self._authorize_review("final", "*", operation, json.dumps(identity, sort_keys=True))
        def invoke() -> dict:
            if focus and callable(targeted):
                return targeted(evidence, self._context(), name, focus)
            return reviewer(evidence, self._context(), name)
        record = self.effects.call(name, identity, invoke)
        self._check_cancel()
        implementers = {u.id for u in self.tdd.units.values() if u.role == "impl"}
        try:
            validate_review(record, {t.task_ref for t in self.contract.task_links}, implementers,
                            reviewer=self.authority.reviewer if self.authority else None)
        except (ValueError, TypeError):
            raise ModelError("Invalid final review receipt") from None
        verdict = record["verdict"]
        resolved = self.state.setdefault("resolved_final", [])
        findings, notes, duplicates = triage(verdict["findings"], resolved)
        for old in prior:
            if old not in findings and old not in resolved:
                resolved.append(old)
        self.state["open_final"] = findings
        # Keep the raw Judge receipt intact. Existing Verify consumes blockers only.
        report = {"identity": identity, "result": dict(record, verdict=dict(verdict, findings=findings))}
        if notes or duplicates:
            report.update(original=record, advisory=notes, duplicates=duplicates)
        raw = json.dumps(report, sort_keys=True).encode()
        ref = self.prefix + "/evidence/final-review-" + sha256(raw).hexdigest() + ".json"
        atomic_write(self.root, ref, raw)
        self.state["final_review_ref"] = ref
        for note in notes:
            self._finding(operation, "final", request.candidate_revision,
                          {note["unit_id"]:note["defect_class"]}, note["reason"], ref,
                          "optional", disposition="advisory", severity=note.get("severity","info"))
        if not findings:
            return None
        defects = []
        actions = {}
        for uid in sorted({f["unit_id"] for f in findings}):
            unit = self.tdd.units[uid]
            issues = [f for f in findings if f["unit_id"] == uid]
            ids = []
            for finding in issues:
                item = self._finding(operation, "final", request.candidate_revision,
                                     {uid:finding["defect_class"]}, finding, ref,
                                     "repeat full suite and final review", severity=finding.get("severity","error"))
                ids.append(item["id"])
            reason = "; ".join(f["reason"] for f in issues)
            protected = uid == self.state.get("reuse", {}).get("unit")
            classification = "contract" if protected or any(f["defect_class"]=="contract" for f in issues) else "implementation"
            action = self.retry.evaluate(uid, Observation("tests", tuple(ids),
                request.test_selection, request.environment_sha256, request.contract_sha256,
                self.integration.base_revision), judge_class=classification, stage="final_review")
            actions[uid] = action.kind
            if action.defect_class == "contract":
                defects.append(DossierUnit(uid, "contract", unit.spec_ref, "tests",
                    (self.state["evidence_ref"], ref), reason, self.retry.state(uid).failed_attempts,
                    ("final_review",)))
        self._review_actions(operation, "final_review", request.candidate_revision, actions, record)
        if defects:
            return self._contract_rework(tuple(defects), "Final code review requires contract revision")
        changed = tuple(dict.fromkeys(finding["unit_id"] for finding in findings))
        unaffected = invalidate_dependents(self.contract, changed, dict.fromkeys(implementers, True))
        group = sorted(implementers - set(unaffected))
        self._pin_review("final_review", operation, tuple(group))
        for uid in group:
            self.tdd._states[uid] = replace(self.tdd.state(uid), stage="green_coding")
        self.state.update(group=group, feedback="")
        return StepResult("code", self._statuses())

    def _step(self, stage: str, operation: str) -> StepResult:
        if stage == "final_verify":
            plan = self.effects.read("review-actions-" + operation)
            if plan is not None:
                # A partial restore cannot supply inputs for a replacement Judge call.
                proof = self.effects.read("verify-" + operation)
                verdict = self.effects.read("final-review-" + operation)
                if (not proof or "result" not in proof or not verdict or "result" not in verdict
                        or identity(verdict["result"]) != plan["refs"]["decision"]):
                    raise ValueError("Review restoration requires original receipts")
        if stage in ("repair","rework"):
            record = self.review.state()
            expected = "implementation" if stage == "repair" else "contract"
            evidence = _verification(self.state["verification"])
            self.review.check_scope(record)
            if (not record.get("reviewer") or record.get("decision") != expected
                    or record.get("request") != json.loads(json.dumps(asdict(evidence.request)))):
                raise ValueError("Review resume identity changed")
            findings = tuple(record.get("findings",()))
            if not findings:
                raise ValueError("Review repair requires findings")
            group = tuple(u.id for u in self.tdd.units.values() if u.role == "impl")
            if "reuse" in self.state:
                group = (self.state["reuse"]["consumer"],)
            defects = []
            actions = {}
            for reason in findings:
                self._finding(operation, "human", evidence.request.candidate_revision,
                              dict.fromkeys(group, expected), reason, self.review.path, "repeat human review")
            for unit_id in group:
                unit = self.tdd.units[unit_id]
                action = self.retry.evaluate(unit_id,Observation("tests",tuple("human:" + f for f in findings),
                    evidence.request.test_selection,self.contract.environment_ref.sha256,self.contract.sha256,
                    self.integration.base_revision),judge_class="contract" if stage == "rework" else "implementation",stage="human_repair")
                actions[unit_id] = action.kind
                if stage == "rework" or action.defect_class == "contract":
                    defects.append(DossierUnit(unit_id,"contract",unit.spec_ref,"tests",(self.review.path,),
                        "; ".join(findings),self.retry.state(unit_id).failed_attempts,("human_review",)))
                self.tdd._states[unit_id] = replace(self.tdd.state(unit_id),stage="green_coding")
            self._review_actions(operation, "human_repair", evidence.request.candidate_revision, actions, record)
            if defects:
                return self._contract_rework(tuple(defects),"Human findings require contract revision")
            self._pin_review("human_repair", operation, group)
            self.state.update(group=list(group),feedback="")
            return StepResult("code",self._statuses())
        if stage == "prepare":
            packets = self.validate_test_review()
            if any(self.tdd.state(uid).preparation_attempts for uid in packets):
                raise ValueError("Prior pinned preparation requires Architect reconciliation")
            for unit in self.tdd.units.values():
                if unit.role != "test":
                    continue
                if self.tdd.state(unit.id).preparation_attempts or any(not confined_path(self.integration.path,p).exists() for p in unit.owns):
                    if packets:
                        raise ValueError("Pinned test preparation requires Architect reconciliation")
                    self._code((unit.id,),"test_authoring",operation + "-" + unit.id)
                try:
                    self._check_cancel()
                    reviewed = self._test_verdict(unit, operation, packets.get(unit.id))
                    if 'rejected' in reviewed:
                        raise TestReviewRejected(reviewed['rejected'])
                    explanation = reviewed['explanation']
                except TestReviewRejected as exc:
                    if packets:
                        return self._pinned_rework(packets, {unit.id}, operation, str(exc))
                    ref = self.prefix + "/evidence/" + operation + "-review-" + unit.id + ".json"
                    atomic_write(self.root,ref,json.dumps({"unit_id":unit.id,"contract_sha256":self.contract.sha256,
                                                           "reason":str(exc),"stage":"test_preparation"}).encode())
                    self.state.setdefault('preparation_feedback',{})[unit.id] = str(exc)
                    self._finding(operation, "preparation", git(self.integration.path,"rev-parse","HEAD").decode().strip(),
                                  {unit.id:"implementation"}, str(exc), ref, "repeat independent test review")
                    try:
                        self.tdd.record_preparation_failure(unit.id)
                    except ValueError:
                        if self.tdd.state(unit.id).stage != "preparation_exhausted":
                            raise
                        return self._contract_rework(
                            (DossierUnit(unit.id,"contract",unit.spec_ref,"tests",(ref,),str(exc),
                                         self.tdd.state(unit.id).preparation_attempts,("preparation_exhausted",)),),
                            "Independent test preparation allowance exhausted")
                    return StepResult("prepare",self._statuses())
                self.tdd.approve_tests(unit.id,explanation)
                if self.reuse_source:
                    self.state.setdefault("reuse_reviews", {})[unit.id] = operation
                self.state.get("repairs", {}).pop(unit.id, None)
                self.state.setdefault('preparation_feedback',{}).pop(unit.id,None)
            self.state["patches"] = {}
            return StepResult("red",self._statuses())
        if stage == "red":
            evidence = self._verify(operation,full=True)
            if evidence.status != "operational" and evidence.test_result is not None and evidence.test_result.failure_kind != "assertion":
                failures = set(evidence.test_result.failed)
                authors = {link.author_unit for link in self.contract.test_links if link.test_id in failures}
                authors = authors or {u.id for u in self.tdd.units.values() if u.role == "test"}
                self.state["feedback"] = "Baseline test setup requires repair: " + "; ".join(evidence.test_result.messages)
                packets = self.validate_test_review()
                if packets:
                    return self._pinned_rework(packets, authors, operation, self.state["feedback"],
                                                baseline=self.state["evidence_ref"])
                defects = []
                for author in sorted(authors):
                    self.state.setdefault('preparation_feedback',{})[author] = self.state['feedback']
                    self._finding(operation, "setup", evidence.request.candidate_revision,
                                  {author:"implementation"}, self.state["feedback"],
                                  self.state["evidence_ref"], "repeat baseline")
                    try:
                        self.tdd.record_preparation_failure(author)
                    except ValueError:
                        state = self.tdd.state(author)
                        if state.stage != "preparation_exhausted":
                            raise
                        defects.append(DossierUnit(author,"contract",self.tdd.units[author].spec_ref,"tests",
                            (self.state["evidence_ref"],),self.state["feedback"],state.preparation_attempts,
                            ("preparation_exhausted",)))
                if defects:
                    return self._contract_rework(tuple(defects),"Baseline test preparation allowance exhausted")
                return StepResult("prepare",self._statuses())
            if not evidence.behavioral or evidence.test_result is None:
                return self._end("operational","No behavioral baseline available",(self.state["evidence_ref"],))
            # Preparation/setup messages are not implementation repair findings.
            # A valid baseline ends that scope, including legacy unscoped text.
            self.state['feedback'] = ''
            for unit in self.tdd.units.values():
                if unit.role == "impl":
                    self.tdd.record_baseline(unit.id,BehaviorEvidence(evidence.request.candidate_revision,
                        evidence.request.test_selection,evidence.test_result),coverage_review="; ".join(self.tdd._reviews.values()))
            self.tdd.freeze()
            if self.reuse_source:
                dependency_reuse.validate(self, freeze=operation)
            return StepResult("code",self._statuses())
        if stage == "code":
            pending = tuple(u for u in self.tdd.units if self.tdd.state(u).stage == 'pending_shared_verification')
            pending_patches = dict(self.state['patches']) if pending else {}
            group = tuple(u for u in self.state["group"] if self.tdd.state(u).stage == "green_coding") or ready_units(self.tdd)
            if self.schedule:
                prior = self.effects.read("code-" + operation)
                if prior:
                    group = tuple(prior["group"])
                else:
                    revision = git(self.integration.path, "rev-parse", "HEAD").decode().strip()
                    ready = tuple(uid for uid in group if not self.authority
                                  or self.authority.status(uid) == "active")
                    selected, held = self.schedule.choose(ready, "green", revision)
                    if not selected:
                        reason = "; ".join(f"{k}: {v}" for k, v in held.items())
                        raise Deferred(reason or "Check unit authority and dependencies",
                                       "owner" if not ready else "host")
                    group = selected
            for unit_id in group:
                if self.tdd.state(unit_id).stage == "red_evidenced":
                    self.tdd.begin(unit_id)
            self.state["group"] = list(group)
            self._code(group,"green",operation)
            self.state['patches'] = pending_patches | self.state['patches']
            self.state['group'] = list(dict.fromkeys(pending + group))
            members=set(self.state['group'])
            missing={u for link in self.contract.test_links if members.intersection(link.implementing_units)
                     for u in link.implementing_units if u not in members}
            if missing:
                for unit_id in group:self.tdd.pending_shared(unit_id)
                if not ready_units(self.tdd):
                    raise ValueError('Shared candidate group has unsatisfied dependencies')
                return StepResult('code',self._statuses())
            return StepResult("verify",self._statuses())
        if stage in ("verify","final_verify"):
            outstanding=any(u.role=='impl' and u.id not in self.state['group'] and
                            self.tdd.state(u.id).stage!='complete' for u in self.tdd.units.values())
            evidence = self._verify(operation,full="reuse" in self.state or (stage == "final_verify" and not outstanding))
            if evidence.status != "passed":
                return self._failed(evidence,stage,operation)
            if evidence.test_result is None or not evidence.behavioral:
                raise ValueError("Passing candidate lacks behavioral execution")
            behavior = BehaviorEvidence(evidence.request.candidate_revision,evidence.request.test_selection,evidence.test_result)
            validate_behavior(behavior,evidence.request.test_selection)
            if stage == "verify":
                self.tdd.record_group_green(tuple(self.state["group"]),behavior)
                seal_check(self, stage, operation)
                for uid in self.state["group"]:
                    self.state.get("repairs", {}).pop(uid, None)
                for unit_id in self.state["group"]:
                    self.retry.evaluate(unit_id,Observation("tests",(),evidence.request.test_selection,
                        self.contract.environment_ref.sha256,self.contract.sha256,self.integration.base_revision),passed=True)
                return StepResult("refactor",self._statuses())
            for unit_id in self.state["group"]:
                if self.tdd.state(unit_id).stage == "refactor_coding":
                    self.tdd.finish_refactor(unit_id,behavior)
            seal_check(self, stage, operation)
            dependency_reuse.satisfy_consumer(self, operation, behavior)
            remaining = any(u.role=="impl" and self.tdd.state(u.id).stage!="complete" for u in self.tdd.units.values())
            if remaining:
                return StepResult("code", self._statuses())
            self.validate_reuse()
            return self._final_review(evidence, operation) or StepResult("review", self._statuses())
        if stage == "refactor":
            self._code(tuple(self.state["group"]),"refactor",operation)
            return StepResult("final_verify",self._statuses())
        if stage == "review":
            evidence = _verification(self.state["verification"])
            if git(self.integration.path,"rev-parse","HEAD").decode().strip() != evidence.request.candidate_revision:
                raise ValueError("Review candidate changed after verification")
            refs = (self.state["evidence_ref"], self.state["final_review_ref"])
            read_final(self.root, refs, json.loads(json.dumps(asdict(evidence.request))))
            result = self.review.offer(evidence,self._files(),evidence_refs=refs,
                                      package=self.review_package(evidence.request))
            return StepResult("ended",self._statuses(),result)
        if stage == "finalize":
            evidence = _verification(self.state["verification"])
            refs = (self.state["evidence_ref"], self.state["final_review_ref"])
            if list(refs) != self.review.state()["evidence_refs"]:
                raise ValueError("Final review evidence references changed")
            read_final(self.root, refs, json.loads(json.dumps(asdict(evidence.request))))
            result = self._complete(evidence.request)
            return StepResult("ended",self._statuses(),result)
        raise ValueError("Unsupported local execution stage")
