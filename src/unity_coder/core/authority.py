"""Run-scoped authority. Only the trusted host constructs grants and identities."""
from collections.abc import Callable, Mapping, Sequence
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import time
from typing import Literal

from .journal import run_prefix
from .ownership import confined_path
from .storage import atomic_write, file_guard


class Denied(ValueError):
    """Policy failure. Messages must never contain request material."""


@dataclass(frozen=True)
class Request:
    role: str
    unit: str
    operation: str
    resource: str
    destination: str


@dataclass(frozen=True)
class Grant:
    id: str
    run: str
    revision: str
    issuer: str
    actor: str
    role: str
    unit: str
    operation: str
    resource: str
    destination: str
    expires: int
    limit: int
    categories: Sequence[str]

    @property
    def scope(self) -> Request:
        return Request(self.role, self.unit, self.operation, self.resource, self.destination)


@dataclass(frozen=True)
class Successor:
    """Opt-in subset of an original write grant. Never an independent grant."""
    grant: str
    repository: str
    branch: str
    version: int
    stages: tuple[str, ...]
    producers: tuple[str, ...]
    limit: int


@dataclass(frozen=True)
class Decision:
    outcome: Literal["allow", "refuse", "refer"]
    authority: str
    reason: str
    grant: str = ""


@dataclass(frozen=True)
class Material:
    category: str
    text: str
    digest: str
    rights: bool
    optional: bool = False


@dataclass(frozen=True)
class Reviewer:
    actor: str
    session: str
    model: str
    reason: str
    contributors: tuple[str, ...]
    contributor_sessions: tuple[str, ...]
    contributor_models: tuple[str, ...]
    read_only: bool = True


_REFERRAL = {"domain": "planner", "interface": "architect", "ownership": "architect",
             "product": "human", "exposure": "human", "ceiling": "human", "creative": "human"}
_OPERATIONS = {"coder": {"send", "write", "work"}, "judge": {"send", "review"},
               "engine": {"apply", "integrate", "transfer", "merge", "push", "release", "complete"}}


def digest(value: str) -> str:
    return sha256(value.encode()).hexdigest()


def _encode(value: object) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


class Authority:
    """One verified host mandate per run and contract. Reopen with identical grants."""

    def __init__(self, root: Path, run: str, revision: str, grants: Sequence[Grant], *,
                 identify: Callable[[str, str], str | None],
                 authenticate: Callable[[str], str | None],
                 clock: Callable[[], float] = time.time,
                 dependencies: Mapping[str, tuple[str, ...]] | None = None,
                 inspect: Callable[[Request, str], tuple[Material, ...]] | None = None,
                 successors: Sequence[Successor] = (),
                 successor_owner: Callable[[], str | None] | None = None,
                 reviewer: Reviewer | None = None) -> None:
        self.root, self.run, self.revision = root, run, revision
        self.identify, self.authenticate, self.clock = identify, authenticate, clock
        self.successors = tuple(successors)
        self.successor_owner = successor_owner
        self.inspect, self.reviewer = inspect, reviewer
        self.dependencies = dict(dependencies or {})
        self.grants = {g.id: g for g in grants}
        if not revision or not grants or len(self.grants) != len(grants):
            raise Denied("invalid mandate")
        self.path = run_prefix(run) + "/authority/" + digest(revision) + ".json"
        self.guard = self.path + ".guard"

    def _policy(self) -> str:
        extension = {"successors_v1": [asdict(s) for s in self.successors]} if self.successors else {}
        return digest(_encode({**extension, "run": self.run, "revision": self.revision,
                               "dependencies": self.dependencies,
                               "reviewer": asdict(self.reviewer) if self.reviewer else None,
                               "grants": {k: asdict(v) for k, v in self.grants.items()}}))

    def successor_scope(self, grant: Grant) -> Successor:
        matches = [s for s in self.successors if s.grant == grant.id]
        if len(matches) != 1 or grant.operation != "write" or grant.role != "coder":
            raise Denied("Missing successor write scope")
        scope = matches[0]
        if (not self.successor_owner or self.successor_owner() != grant.issuer
                or grant.actor == grant.issuer or not scope.branch or not scope.repository
                or type(scope.version) is not int or scope.version < 1
                or type(scope.limit) is not int or not 0 < scope.limit <= grant.limit
                or not scope.stages or set(scope.stages) - {"green", "refactor"}
                or scope.producers != self.dependencies.get(grant.unit, ())):
            raise Denied("Invalid successor scope or independent owner")
        return scope

    def initialize(self) -> None:
        """Explicit enrollment only. Never silently replace a missing record on resume."""
        for g in self.grants.values():
            if (g.run != self.run or g.revision != self.revision
                    or g.operation not in _OPERATIONS.get(g.role, set())
                    or any(not isinstance(x, str) or not x.strip()
                           for x in (g.id, g.actor, g.issuer, *asdict(g.scope).values()))
                    or type(g.limit) is not int or g.limit < 1 or type(g.expires) is not int
                    or not isinstance(g.categories, (list, tuple))
                    or not all(isinstance(x, str) and x for x in g.categories)):
                raise Denied("invalid grant")
        for scope in self.successors:
            if scope.grant not in self.grants:
                raise Denied("Unknown successor grant")
            self.successor_scope(self.grants[scope.grant])
        with file_guard(self.root, self.guard):
            if confined_path(self.root, self.path).exists():
                raise Denied("already enrolled")
            self._write({"format_version": 1, "policy": self._policy(), "stops": {},
                         "revoked": [], "admissions": {}, "audit": [],
                         **({"writes_v1": {"operations": {}, "checks": {}, "history": []}}
                            if self.successors else {})})

    def _read(self) -> dict:
        try:
            state = json.loads(confined_path(self.root, self.path).read_bytes())
            checksum = state.pop("checksum")
            if (checksum != digest(_encode(state)) or type(state["format_version"]) is not int
                    or state["format_version"] != 1 or state["policy"] != self._policy()):
                raise Denied("authority state mismatch")
            if self.successors and set(state["writes_v1"]) - {"pending"} != {"operations", "checks", "history"}:
                raise Denied("Invalid successor history")
            return state
        except (OSError, KeyError, TypeError, ValueError, AttributeError):
            raise Denied("missing, damaged or incompatible authority state") from None

    def _write(self, state: dict) -> None:
        atomic_write(self.root, self.path, _encode(dict(state, checksum=digest(_encode(state)))).encode())

    def _status(self, state: dict, unit: str) -> str:
        pending, seen = [unit, "*"], set()
        while pending:
            key = pending.pop()
            if key in seen:
                continue
            seen.add(key)
            if key in state["stops"]:
                return state["stops"][key]
            pending.extend(self.dependencies.get(key, ()))
        return "active"

    def status(self, unit: str) -> str:
        return self._status(self._read(), unit)

    def _owner(self, credential: str, grant: Grant | None = None) -> str:
        actor = self.authenticate(credential)
        issuers = {grant.issuer} if grant else {g.issuer for g in self.grants.values()}
        if not actor or issuers != {actor}:
            raise Denied("authenticated owner required")
        return actor

    def revoke(self, credential: str, grant_id: str) -> None:
        if grant_id not in self.grants:
            raise Denied("unknown grant")
        actor = self._owner(credential, self.grants[grant_id])
        with file_guard(self.root, self.guard):
            state = self._read()
            if grant_id not in state["revoked"]:
                state["revoked"].append(grant_id)
                state["audit"].append(dict(actor=actor, reason="revoked", grant=grant_id))
                self._write(state)

    def steer(self, credential: str, action: str, unit: str, *,
              reconcile: Callable[[], bool] | None = None) -> str:
        actor = self._owner(credential)
        if action == "status":
            return self.status(unit)
        known = set(self.dependencies) | {g.unit for g in self.grants.values()}
        if unit != "*" and unit not in known:
            raise Denied("Unknown intervention target")
        if not unit or action not in ("pause", "cancel", "scope", "resume"):
            raise Denied("invalid intervention")
        if action == "resume":
            before = self._read()
            if before["stops"].get(unit) != "pause" or reconcile is None or reconcile() is not True:
                raise Denied("reconciliation or revised authority required")
        with file_guard(self.root, self.guard):
            state = self._read()
            if action == "resume":
                if state != before:
                    raise Denied("authority changed during reconciliation")
                del state["stops"][unit]
            else:
                if state["stops"].get(unit) in ("cancel", "scope") and action != "cancel":
                    raise Denied("terminal intervention")
                state["stops"][unit] = action
            state["audit"].append(dict(actor=actor, unit=unit, reason=action))
            self._write(state)
            return self._status(state, unit)

    def _decide(self, state: dict, req: Request) -> Decision:
        actor = self.identify(req.role, req.unit)
        if (not actor or self._status(state, req.unit) != "active"
                or (req.unit == "*" and req.operation != "apply" and state["stops"])):
            return Decision("refuse", "human", "unidentified or stopped")
        if req.operation in _REFERRAL:
            return Decision("refer", _REFERRAL[req.operation], "outside delegation")
        eligible = [g for g in self.grants.values()
                    if g.scope == req and g.actor == actor and self.clock() < g.expires
                    and g.id not in state["revoked"]]
        if len(eligible) != 1 or req.operation not in _OPERATIONS.get(req.role, set()):
            return Decision("refuse", "human", "missing or conflicting grant")
        grant = eligible[0]
        return Decision("allow", grant.issuer, "within grant", grant.id)

    def decide(self, req: Request) -> Decision:
        return self._decide(self._read(), req)

    def _deny(self, state: dict, reason: str, req: Request) -> None:
        # Refusing a restored mandate must leave the historical bytes intact.
        event = dict(policy=state["policy"], reason=reason, scope=digest(_encode(asdict(req))))
        ref = self.path + ".denials/" + digest(_encode(event)) + ".json"
        atomic_write(self.root, ref, _encode(event).encode())
        raise Denied(reason)

    def _independent(self, state: dict, req: Request, grant: Grant) -> None:
        r = self.reviewer
        model = req.resource if req.operation == "send" else req.destination
        if (not r or r.read_only is not True or r.actor != grant.actor or r.model != model
                or not r.reason.strip() or not r.session.strip() or not r.contributors
                or not r.contributor_sessions or not r.contributor_models
                or r.actor in r.contributors or r.session in r.contributor_sessions
                or model.strip().casefold() in {m.strip().casefold() for m in r.contributor_models}):
            self._deny(state, "independent read-only reviewer required", req)
        state["audit"].append(dict(actor=r.actor, session=digest(r.session), model=model,
                                   reason=r.reason, grant=grant.id))

    def packet(self, req: Request, parts: Sequence[Material]) -> str:
        """Build from host-labelled originals only. Omitted fields never reach the transport."""
        with file_guard(self.root, self.guard):
            state = self._read()
            decision = self._decide(state, req)
            if decision.outcome != "allow" or req.operation != "send":
                self._deny(state, "recipient or operation denied", req)
            grant = self.grants[decision.grant]
            required = {"criteria", "spec", "evidence", "candidate"}
            if req.role == "judge":
                self._independent(state, req, grant)
            accepted, categories = [], set()
            for part in parts:
                allowed = (part.rights is True and part.category in grant.categories
                           and bool(part.text.strip()) and digest(part.text) == part.digest
                           and (req.role != "judge" or part.category in required))
                state["audit"].append(dict(grant=grant.id, category=digest(part.category),
                                           reference=digest(part.text), result="allowed" if allowed else "withheld"))
                if allowed:
                    accepted.append(part.text)
                    categories.add(part.category)
                elif part.optional is not True:
                    self._write(state)
                    self._deny(state, "mandatory material or rights denied", req)
            self._write(state)
            if not accepted or (req.role == "judge" and not required <= categories):
                self._deny(state, "missing mandatory material", req)
            return "".join(accepted)

    def check_payload(self, req: Request, prompt: str) -> None:
        try:
            parts = tuple(self.inspect(req, prompt)) if self.inspect else ()
        except Exception:
            parts = ()
        if self.packet(req, parts) != prompt or "".join(p.text for p in parts) != prompt:
            self._deny(self._read(), "unverified outbound bytes", req)

    def require(self, req: Request, *, operation_id: str = "", identity: str = "",
                consume: bool = False, replay: bool = False, durable: bool = False) -> None:
        with file_guard(self.root, self.guard):
            state = self._read()
            decision = self._decide(state, req)
            if decision.outcome != "allow":
                self._deny(state, decision.reason + " / " + decision.authority, req)
            grant = self.grants[decision.grant]
            if req.role == "judge":
                self._independent(state, req, grant)
            admissions = state["admissions"]
            key = digest(_encode([req.operation, operation_id]))
            entry = {"grant": grant.id, "identity": digest(identity)}
            if operation_id and key in admissions:
                if admissions[key] != entry or (consume and not (durable and req.operation != "send")):
                    self._deny(state, "conflicting or repeated admission", req)
                return
            if replay:
                self._deny(state, "unverified prior admission", req)
            if sum(item["grant"] == grant.id for item in admissions.values()) >= grant.limit:
                self._deny(state, "grant exhausted", req)
            if consume:
                if not operation_id:
                    self._deny(state, "missing operation identity", req)
                admissions[key] = entry
                state["audit"].append(dict(actor=grant.actor, issuer=grant.issuer, grant=grant.id,
                                           operation=req.operation, key=key, reason="admitted"))
                self._write(state)
