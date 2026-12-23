"""Deterministic admission for host-approved production operations."""
from collections import Counter
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from dataclasses import asdict, dataclass
import json

from .contracts import Contract
from .resource_admission import Deferred, Pool, amounts
from .storage import atomic_write
from .tool_sessions import Session


@dataclass(frozen=True)
class Job:
    unit: str
    demand: Mapping[str, int]
    needs: tuple[str, ...] = ()
    critical: bool = False
    blocker: bool = False
    session: Session | None = None


def plan_jobs(plan: dict, contract: Contract, demand: Callable[[str], Mapping[str, int]]) -> dict[str, Job]:
    """Project only a host-admitted M05 plan. Recheck the runtime graph boundary."""
    units = {unit.id: unit for unit in contract.units}
    if (plan["contract_version"] != contract.contract_version or units.keys() != plan["units"].keys()
            or not set(plan["critical"]) <= units.keys()):
        raise ValueError("Stale scheduling graph")
    result = {}
    for key, unit in units.items():
        row = plan["units"][key]
        if (set(row["needs"]) != set(unit.depends_on) or (row["path"],) != tuple(unit.owns)
                or row["scope"] != unit.role):
            raise ValueError("Scheduling graph differs from admitted contract")
        result[key] = Job(key, amounts(demand(key)), tuple(unit.depends_on), key in plan["critical"])
    return result


def resources(jobs: list[Job]) -> tuple[dict[str, int], tuple[str, ...]]:
    total: Counter[str] = Counter()
    locks = []
    for job in jobs:
        total.update(amounts(job.demand))
        if job.session:
            locks.extend(("project:" + job.session.project, "session:" + job.session.identity))
    return dict(total), tuple(locks)


class Schedule:
    """Trusted host callbacks read fresh policy and exact input evidence, without effects."""

    def __init__(self, pool: Pool, run: str, revision: str,
                 describe: Callable[[str, str, str], Job],
                 denial: Callable[[Job], str | None],
                 passed: Callable[[str], str | None],
                 unavailable: Callable[[Job], str | None]) -> None:
        self.pool, self.run, self.revision = pool, run, revision
        self.describe, self.denial = describe, denial
        self.passed, self.unavailable = passed, unavailable

    def _job(self, uid: str, stage: str, candidate: str) -> Job:
        job = self.describe(uid, stage, candidate)
        if job.unit != uid or not candidate or not job.demand.get("slots"):
            raise Deferred(f"Missing assignment identity or slot demand for {uid}")
        reason = self.denial(job)
        if reason is not None:
            raise Deferred(f"{uid}: {reason}", "owner")
        for dep in job.needs:
            if self.passed(dep) != candidate:
                raise Deferred(f"{uid}: verify input {dep} on {candidate}")
        if stage == "verify" and not job.session:
            raise Deferred(f"Identify verifier session for {candidate}")
        if job.session:
            conflict = job.session.problem(candidate)
            if conflict:
                raise Deferred(conflict)
        problem = self.unavailable(job)
        if problem is not None:
            raise Deferred(f"{uid}: {problem}")
        return job

    def choose(self, ready: tuple[str, ...], stage: str, candidate: str
               ) -> tuple[tuple[str, ...], dict[str, str]]:
        held = {}
        eligible = []
        for uid in sorted(set(ready)):
            try:
                eligible.append(self._job(uid, stage, candidate))
            except Deferred as error:
                held[uid] = str(error)
        selected: list[Job] = []
        for job in sorted(eligible, key=lambda j: (not j.blocker, not j.critical, j.unit)):
            try:
                self.pool.preview(*resources([*selected, job]))
                selected.append(job)
            except Deferred as error:
                held[job.unit] = str(error)
        return tuple(job.unit for job in selected), held

    @contextmanager
    def reserve(self, units: tuple[str, ...], stage: str, candidate: str,
                operation: str) -> Iterator[Callable[[], None]]:
        if not units or len(set(units)) != len(units):
            raise Deferred("Expected a non-empty unique operation group")
        jobs = [self._job(uid, stage, candidate) for uid in units]
        key = json.dumps([self.run, self.revision, candidate, operation, stage, units])
        claim = self.pool.acquire(key, *resources(jobs))

        def check() -> None:
            current = [self._job(uid, stage, candidate) for uid in units]
            if current != jobs or resources(current) != (claim.demand, claim.locks):
                raise Deferred("Reassess changed operation evidence")
            self.pool.check(claim)

        try:
            check()
            sessions = [asdict(job.session) for job in jobs if job.session]
            if sessions:
                evidence = dict(run=self.run, contract=self.revision, operation=operation,
                                stage=stage, units=units, candidate=candidate, sessions=sessions)
                atomic_write(self.pool.root, f"admissions/{claim.nonce}.json",
                             json.dumps(evidence, sort_keys=True).encode())
        except Exception:
            # Nothing has been handed to the caller yet.
            self.pool.release(claim)
            raise
        try:
            yield check
        except Deferred:
            self.pool.release(claim)
            raise
        # Unexpected interruption retains the claim until receipt reconciliation.
        else:
            self.pool.release(claim)
