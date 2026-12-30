"""Coordinator evidence for a bounded successor. Nothing here accepts worker attestations."""
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from hashlib import sha256
import json
from typing import TYPE_CHECKING

from .authority import Authority, Denied, Request, digest, _encode
from .ownership import confined_path
from .storage import file_guard
from .tdd import BehaviorEvidence, validate_behavior
from .evidence import TestResult
from .workspaces import Workspace, WorkspaceCandidate, git

if TYPE_CHECKING:
    from .local_executor import LocalExecutionServices


def _hash(value: object) -> str:
    return digest(_encode(value))


def _file(services: "LocalExecutionServices", path: str) -> str:
    try:
        return sha256(confined_path(services.root, path).read_bytes()).hexdigest()
    except OSError as exc:
        raise Denied("Missing successor evidence") from exc


def _frozen(s: "LocalExecutionServices") -> str:
    s.tdd.assert_frozen()
    return _hash([s.tdd._frozen_hashes, s.contract.sha256,
                  {p: s.tdd._hash(p) for p in s.manager.frozen_paths}])


def seal_check(s: "LocalExecutionServices", stage: str, operation: str) -> None:
    """Only invoked after blocking verification and the TDD transition."""
    gate = s.authority
    if not isinstance(gate, Authority) or not gate.successors:
        return
    result = s.state["verification"]
    request = result["request"]
    if request["request_id"] != operation or result["status"] != "passed":
        return
    selected = tuple(request["test_selection"])
    required = tuple(dict.fromkeys(test for uid in s.state["group"] for test in s.tdd.units[uid].acceptance))
    if result["gate"] != "tests" or result["violations"] or not result["test_result"]:
        raise Denied("Incomplete producer checks")
    validate_behavior(BehaviorEvidence(request["candidate_revision"], selected,
                                       TestResult(**result["test_result"])), required)
    with file_guard(gate.root, gate.guard):
        state = gate._read()
        checks = state["writes_v1"]["checks"]
        receipt = s.effects.read("verify-" + operation)
        if (not receipt or _hash(receipt["result"]) != _hash(result)
                or _hash(receipt["identity"]) != _hash({"request": request})
                or request["candidate_revision"] != git(s.integration.path, "rev-parse", "HEAD").decode().strip()
                or not result["behavioral"] or result["failed_tests"]):
            raise Denied("Unverified successor check")
        row = dict(base=request["candidate_revision"], group=list(s.state["group"]), stage=stage,
                   frozen=_frozen(s), receipt=_hash(receipt), evidence=s.state["evidence_ref"],
                   content=_file(s, s.state["evidence_ref"]))
        if checks.setdefault(operation, row) != row:
            raise Denied("Changed successor check")
        gate._write(state)


@dataclass(frozen=True)
class Assignment:
    services: "LocalExecutionServices"
    gate: Authority
    workspace: Workspace
    operation: str
    stage: str
    uid: str
    check: Callable[[], None]

    @property
    def token(self) -> str:
        return self.operation + "-" + self.uid

    def _evidence(self, journal: dict, base: str, producers: tuple[str, ...]) -> dict:
        s = self.services
        frozen = _frozen(s)
        checks = {}
        required = set(producers)
        if self.stage == "refactor":
            required.add(self.uid)
            if s.tdd.state(self.uid).green_snapshot != base:
                raise Denied("Refactor requires its verified Green snapshot")
        for key, row in journal["checks"].items():
            # Each earlier stage still needs its original check and evidence.
            receipt = s.effects.read("verify-" + key)
            if (row["receipt"] != _hash(receipt) or row["content"] != _file(s, row["evidence"])
                    or row["frozen"] != frozen):
                raise Denied("Changed verification or frozen inputs")
            for uid in required.intersection(row["group"]):
                expected = "verify" if uid == self.uid else "final_verify"
                if row["stage"] != expected:
                    continue
                if uid != self.uid and s.tdd.state(uid).accepted_snapshot != row["base"]:
                    continue
                if uid == self.uid and row["base"] != base:
                    continue
                selection = receipt["result"]["request"]["test_selection"]
                if not set(s.tdd.units[uid].acceptance) <= set(selection):
                    raise Denied("Incomplete producer verification")
                checks[uid] = [key, row["base"], row["receipt"]]
        reuse = s.state.get("reuse")
        if reuse and reuse["unit"] in required and self.uid == reuse["consumer"]:
            s.validate_reuse()
            checks[reuse["unit"]] = [reuse["operation"], reuse["seed"], _hash(reuse)]
        if set(checks) != required:
            raise Denied("Missing verified producer or Green evidence")
        return checks

    def _completed_refactor(self, journal: dict, row: dict, record: dict, worker: dict) -> None:
        """A prior refactor can finish without advancing the Git cursor."""
        s = self.services
        uid, token, operation = row["unit"], row["token"], row["operation"]
        base = row["before"]
        proof = journal["operations"][token]
        plan = s.effects.read("code-" + operation)
        reason = worker["result"]["reason"]
        state = s.tdd.state(uid)
        if (token != operation + "-" + uid or proof["token"] != token
                or proof["stage"] != "refactor" or proof["unit"] != uid
                or proof["base"] != base or proof["plan"] != _hash(plan)
                or worker["identity"]["proof"] != _hash(proof)):
            raise Denied("Unproven refactor assignment")
        effect = record["identity"]
        if (effect["unit"] != uid or effect["base"] != base or effect["contract"] != s.contract.sha256
                or row["paths"] or effect["changes"] or row["base"] != base
                or record["before"] != base or record["after"] != base):
            raise Denied("Conflicting no-change effect")
        if (not reason.strip() or state.refactor_reason != reason or state.stage != "complete"
                or state.green_snapshot != base or state.accepted_snapshot != base):
            raise Denied("Unproven no-change refactor")

        # The refactor transition records completion before the blocking final
        # check. Require both checkpoints and their sealed verification results.
        def checkpoint(key: str, stage: str) -> dict:
            path = confined_path(s.root, f"{s.prefix}/receipts/{key}.json")
            receipt = json.loads(path.read_bytes())
            saved = receipt["checkpoint"]
            unit = saved["tdd"]["states"][uid]
            if (receipt["stage"] != stage or saved["contract_sha256"] != s.contract.sha256
                    or saved["candidate_revision"] != base or unit["stage"] != "complete"
                    or unit["green_snapshot"] != base or unit["accepted_snapshot"] != base
                    or unit["refactor_reason"] != reason
                    or saved["state"]["group"] != plan["group"] or saved["state"]["patches"][uid] != {}):
                raise Denied("Conflicting no-change checkpoint")
            return saved["state"]["verification"]

        green = checkpoint(operation, "refactor")
        key = green["request"]["request_id"]
        checks = journal["checks"]
        seal = checks[key]
        if (seal["stage"] != "verify" or uid not in seal["group"]
                or proof["checks"][uid] != [key, base, seal["receipt"]]
                or seal["base"] != base or _hash(green) != _hash(s.effects.read("verify-" + key)["result"])):
            raise Denied("Missing Green verification for no-change refactor")
        finals = [k for k, check in checks.items() if check["stage"] == "final_verify"
                  and check["base"] == base and check["group"] == plan["group"]]
        if len(finals) != 1:
            raise Denied("Missing or ambiguous final no-change verification")
        final = checkpoint(finals[0], "final_verify")
        if _hash(final) != _hash(s.effects.read("verify-" + finals[0])["result"]):
            raise Denied("Changed final no-change verification")

    def _lineage(self, journal: dict, head: str, plan: dict) -> list:
        s = self.services
        base = self.workspace.base_revision
        cursor = s.integration.base_revision
        prior = []
        # A completed receipt covers the exact Git object, including its tree and parent.
        for row in journal["history"]:
            token = row["token"]
            record = s.effects.read("apply-" + token)
            worker = s.effects.read("worker-" + token)
            if (row["before"] != cursor or row["receipt"] != _hash(record)
                    or row["worker"] != _hash(worker)):
                raise Denied("Missing or changed integration receipt")
            if row["operation"] != self.operation:
                if cursor == base:
                    if row["after"] != base:
                        raise Denied("Incompatible concurrent integration")
                    self._completed_refactor(journal, row, record, worker)
                prior.append(row)
            elif cursor == base:
                if (row["unit"] not in plan["group"] or row["base"] != base
                        or (row["unit"] != self.uid
                            and set(row["paths"]).intersection(s.tdd.units[self.uid].owns))):
                    raise Denied("Incompatible concurrent integration")
            cursor = row["after"]
        pending = journal.get("pending")
        if pending and pending["token"] != self.token:
            raise Denied("Reconcile interrupted integration first")
        if cursor != head:
            # Git can finish before the authority journal is flushed. Require the
            # original locked intent, the exact worker result and a single parent.
            intent = journal.get("pending")
            record = s.effects.read("apply-" + self.token)
            if (intent and intent["token"] == self.token and record and record.get("after") == head
                    and record["before"] == cursor and intent["before"] == cursor
                    and intent["worker"] == _hash(s.effects.read("worker-" + self.token))
                    and intent["identity"] == _hash(record["identity"])
                    and git(s.integration.path, "rev-list", "--parents", "-1", head).decode().split()
                    == [head, cursor] and s.effects.tree(head) == record["expected"]):
                cursor = head
        if cursor != head or (base != s.integration.base_revision and
                              (not prior or prior[-1]["after"] != base)):
            raise Denied("Unrecorded integration history")
        return prior

    def _check_workspace(self, state: dict) -> None:
        """Before publication only proven, already staged response bytes may differ."""
        root = self.workspace.path
        changes = git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
        for item in changes.decode().split("\0"):
            if not item:
                continue
            path = item[3:]
            entry = state["admissions"].get(_hash(["successor", self.token, path]))
            target = confined_path(root, path)
            if (item[:2] not in (" M", "??") or not entry or not target.is_file()
                    or entry["identity"] != sha256(target.read_bytes()).hexdigest()):
                raise Denied("Unproven changes in worker workspace")

    def validate(self, state: dict, *, start: bool = False) -> dict:
        s, ws, gate = self.services, self.workspace, self.gate
        unit = s.tdd.units[self.uid]
        if not gate.successors:
            for path in unit.owns:
                req = Request("coder", self.uid, "write", path, ws.base_revision)
                decision = gate._decide(state, req)
                if decision.outcome != "allow":
                    raise Denied("No exact write permission for model request")
                grant = gate.grants[decision.grant]
                if sum(a["grant"] == grant.id for a in state["admissions"].values()) >= grant.limit:
                    raise Denied("Write allowance exhausted")
            return {}
        journal = state["writes_v1"]
        plan = s.effects.read("code-" + self.operation)
        if (not plan or plan["base"] != ws.base_revision or self.uid not in plan["group"]
                or self.stage != plan["stage"] or not s.schedule or s.authority is not gate
                or gate.revision != s.contract.sha256 or gate.run != s.manager.run_id
                or gate.root.resolve() != s.root.resolve() or ws.unit_id != self.uid):
            raise Denied("Changed coordinator assignment")
        self.check()
        work = Request("coder", self.uid, "work", self.stage, s.integration.branch)
        integrate = Request("engine", self.uid, "integrate", self.stage, s.integration.branch)
        if any(gate._decide(state, r).outcome != "allow" for r in (work, integrate)):
            raise Denied("Inactive work or integration authority")
        head = s.manager.checked_head(s.integration, clean=True)
        if s.manager.checked_head(ws, clean=False) != ws.base_revision:
            raise Denied("Worker base changed")
        self._check_workspace(state)
        prior = self._lineage(journal, head, plan)
        grants = {}
        for path in unit.owns:
            original = Request("coder", self.uid, "write", path, s.integration.base_revision)
            decision = gate._decide(state, original)
            if decision.outcome != "allow":
                raise Denied("Inactive original write grant")
            grant = gate.grants[decision.grant]
            limit = grant.limit
            if ws.base_revision != original.destination:
                scope = gate.successor_scope(grant)
                if (scope.repository != digest(str(s.manager.repository)) or scope.branch != s.integration.branch
                        or scope.version != s.contract.contract_version or self.stage not in scope.stages
                        or scope.producers != tuple(unit.depends_on)):
                    raise Denied("Wrong successor destination or dependencies")
                limit = scope.limit
            key = _hash(["successor", self.token, path])
            used = sum(a["grant"] == grant.id for a in state["admissions"].values())
            if key not in state["admissions"] and used >= limit:
                raise Denied("Write allowance exhausted")
            grants[path] = grant.id
        checks = self._evidence(journal, ws.base_revision, tuple(unit.depends_on))
        if ws.base_revision != s.integration.base_revision and not any(
                v[1] == ws.base_revision for v in checks.values()):
            raise Denied("No applicable verification at this commit")
        proof = dict(policy=state["policy"], grants=grants, base=ws.base_revision,
                     workspace=digest(str(ws.path.resolve())), branch=ws.branch, plan=_hash(plan),
                     dependencies=dict(ws.dependencies), checks=checks, frozen=_frozen(s),
                     history=_hash(prior), stage=self.stage, unit=self.uid, token=self.token)
        operations = journal["operations"]
        if start and self.token not in operations:
            if ((head == ws.base_revision and plan["context"] != s._context())
                    or any((confined_path(ws.path, p).read_bytes().hex()
                            if confined_path(ws.path, p).is_file() else None) != plan["snapshots"][self.uid][p]
                           for p in unit.owns)):
                raise Denied("Stale worker snapshot")
            if s.effects.read("worker-" + self.token) is not None:
                raise Denied("Missing original assignment proof")
            operations[self.token] = proof
            gate._write(state)
        if operations.get(self.token) != proof:
            raise Denied("Conflicting successor operation")
        return proof

    @contextmanager
    def locked(self, *, start: bool = False) -> Iterator[tuple[dict, dict]]:
        with file_guard(self.gate.root, self.gate.guard):
            state = self.gate._read()
            try:
                proof = self.validate(state, start=start)
            except (OSError, ValueError, RuntimeError, KeyError, TypeError, AttributeError) as exc:
                if isinstance(exc, Denied):
                    raise
                raise Denied("Reconcile changed successor inputs") from exc
            yield state, proof

    def bind(self) -> str:
        with self.locked(start=True) as (_, proof):
            return _hash(proof)

    def _output(self, proof: dict) -> dict:
        receipt = self.services.effects.read("worker-" + self.token)
        if not receipt or receipt["identity"].get("proof") != _hash(proof) or "result" not in receipt:
            raise Denied("Missing worker result for assignment")
        return receipt["result"]["files"]

    @contextmanager
    def writing(self, changes: Mapping[str, bytes]) -> Iterator[None]:
        with self.locked() as (state, proof):
            files = self._output(proof)
            for path, content in changes.items():
                if path not in proof["grants"] or files.get(path) != content.hex():
                    raise Denied("Unexpected successor path")
                key = _hash(["successor", self.token, path])
                entry = dict(grant=proof["grants"][path], identity=sha256(content).hexdigest(),
                             proof=_hash(proof))
                if state["admissions"].setdefault(key, entry) != entry:
                    raise Denied("Conflicting replay bytes")
            self.gate._write(state)
            yield

    def integrate(self, candidate: WorkspaceCandidate) -> None:
        s = self.services
        with self.locked() as (state, proof):
            if (candidate.unit_id != self.uid or candidate.base_revision != proof["base"]
                    or dict(candidate.dependencies) != proof["dependencies"]):
                raise Denied("Stale candidate")
            files = self._output(proof)
            plan = s.effects.read("code-" + self.operation)
            expected = {p: v for p, v in files.items() if plan["snapshots"][self.uid][p] != v}
            if s.effects.candidate_identity(candidate)["changes"] != expected:
                raise Denied("Captured changes differ from worker receipt")
            for path, value in candidate.changes.items():
                entry = state["admissions"].get(_hash(["successor", self.token, path]))
                if (not entry or value is None or entry["proof"] != _hash(proof)
                        or entry["identity"] != sha256(value).hexdigest()):
                    raise Denied("Unadmitted integration content")
            history = state["writes_v1"]["history"]
            journal = state["writes_v1"]
            if not any(r["token"] == self.token for r in history):
                intent = dict(token=self.token, worker=_hash(s.effects.read("worker-" + self.token)),
                              identity=_hash(s.effects.candidate_identity(candidate)),
                              before=history[-1]["after"] if history else s.integration.base_revision)
                if journal.setdefault("pending", intent) != intent:
                    raise Denied("Conflicting integration intent")
                self.gate._write(state)
            after = s.effects.apply(self.token, candidate)
            record = s.effects.read("apply-" + self.token)
            row = dict(token=self.token, operation=self.operation, unit=self.uid,
                       base=proof["base"], paths=sorted(candidate.changes), before=record["before"],
                       after=after, receipt=_hash(record), worker=_hash(s.effects.read("worker-" + self.token)))
            existing = [r for r in history if r["token"] == self.token]
            if existing and existing != [row]:
                raise Denied("Integration replay changed")
            if not existing:
                if after != row["before"] and git(s.integration.path, "rev-list", "--parents", "-1",
                                                 after).decode().split() != [after, row["before"]]:
                    raise Denied("Unexpected integration parent")
                history.append(row)
                journal.pop('pending')
                self.gate._write(state)


_current: ContextVar[Assignment | None] = ContextVar("write_assignment", default=None)


@contextmanager
def assigned(work: Assignment | None) -> Iterator[None]:
    token = _current.set(work)
    try:
        yield
    finally:
        _current.reset(token)


@contextmanager
def dispatch_guard(gate: Authority | None, unit: str | None, call: str) -> Iterator[None]:
    work = _current.get()
    if work:
        if gate is not work.gate or unit != work.uid or call != work.token:
            raise Denied("Model assignment changed")
        with work.locked():
            yield
    else:
        yield
