"""Opt-in Architect compiler. Legacy runtime bytes remain format 1."""
from collections.abc import Callable
from copy import deepcopy
from contextlib import nullcontext
from dataclasses import dataclass
from hashlib import sha256
import json
import re
import time
from pathlib import Path
from tempfile import TemporaryDirectory

from .architect_boundary import PlanningContext
from .assignment_sizing import assess
from .contract_snapshots import Snapshots
from .contracts import Contract, load_contract
from .design_decisions import reconcile
from .design_sources import Register
from .ownership import PathRules, confined_path, portable_path, validate_owned_path
from .production_checks import freeze
from .production_graph import build_graph
from .specialists import Registry
from .storage import atomic_write, file_guard


def canonical(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def digest(raw: bytes) -> str:
    return sha256(raw).hexdigest()


@dataclass(frozen=True)
class Bundle:
    plan: bytes
    spec: bytes
    raw: bytes
    previous: Contract | None

    @property
    def digest(self) -> str:
        return digest(canonical([digest(raw) for raw in (self.plan, self.spec, self.raw)]))

    def files(self) -> dict[str, bytes]:
        wire = json.loads(self.raw)
        base = wire["spec_ref"].removesuffix("spec.md")
        version = wire["contract_version"]
        return {f"{base}production.v{version}.json": self.plan, base + "spec.md": self.spec,
                f"{base}contract.v{version}.json": self.raw}


def _check_response(response: dict, job: dict, operation: str, role: str) -> None:
    # Offline adapters may return a typed operation echo. It is never a gate verdict.
    if not isinstance(response, dict) or "error" in response:
        raise ValueError(f"Invalid {role} evidence")
    if "verdict" in response:
        if response["verdict"] != "PASS" or not response.get("evidence"):
            raise ValueError(f"Blocked {role} response")
    elif response != {"operation": operation, "subject": job["task"]}:
        raise ValueError(f"Unexpected {role} response")


def _validate_capacity(jobs: dict, allowances: dict, history: dict) -> None:
    for name in ("input", "output", "calls", "review"):
        if type(allowances[name]) is not int or allowances[name] < 1:
            raise ValueError(f"Invalid {name} allowance")
    if history.keys() - jobs.keys():
        raise ValueError("Unattributed history needs reconciliation")
    attempts = [row for group in history.values() for row in group]
    if (len(jobs) + len(attempts) + allowances["review"] > allowances["calls"]
            or any(sum(job["estimate"][resource] for job in jobs.values())
                   + sum(row[resource] for row in attempts) > allowances[resource]
                   for resource in ("input", "output"))):
        raise ValueError("Insufficient capacity or final review reserve")


def _project(plan: dict, spec: bytes, previous: Contract | None) -> bytes:
    jobs = plan["units"]
    tests = [k for k, u in jobs.items() if u["scope"] == "test"]
    units, links = [], []
    acceptance = {k: [] for k in jobs}
    for key, job in sorted(jobs.items()):
        if job["scope"] == "test":
            continue
        for author in sorted(tests):
            if not set(jobs[author]["features"]).intersection(job["features"]):
                continue
            test = f"{author}.{key}"
            acceptance[author].append(test)
            acceptance[key].append(test)
            links.append(dict(test_id=test, author_unit=author, implementing_units=[key],
                              criterion=job["features"][0]))
    for key, job in sorted(jobs.items()):
        units.append(dict(id=key, title=job["task"], role=job["scope"], status="active",
                          spec_ref=job["features"][0], owns=[job["path"]],
                          acceptance=acceptance[key], depends_on=sorted(job["needs"]),
                          interfaces=[dict(symbol=key, signature=job["provides"])],
                          instructions=canonical(job["instructions"]).decode()))
    tasks = []
    for trace in plan["trace"].values():
        keys = trace["units"]
        tasks.append(dict(task_ref=trace["task"], unit_ids=keys,
                          criteria=sorted({jobs[k]["features"][0] for k in keys})))
    return canonical(dict(format_version=1, contract_version=plan["contract_version"],
                          previous_contract_sha256=previous.sha256 if previous else None,
                          module=plan["module"], module_root="Runtime", test_roots=["Tests"],
                          spec_ref=plan["folder"] + "/spec.md", spec_sha256=digest(spec),
                          units=units, task_links=tasks, test_links=links,
                          ownership_migrations=[], **plan["references"]))


@dataclass(frozen=True)
class RevisionGrant:
    """A host capability. The resolver authenticates the complete proof on each use."""
    actor: str
    project: str
    source: str
    previous: str
    candidate: str
    revision: str
    evidence: str
    run: str
    expires: int
    authorize: Callable[[dict], bool]

    def check(self, bundle: Bundle) -> None:
        plan = json.loads(bundle.plan)
        if (not bundle.previous or bundle.previous.contract_version != 3
                or bundle.previous.sha256 != self.previous or plan["contract_version"] != 4
                or plan["project"] != self.project or not self.actor or not self.source
                or not self.run or self.run == self.source or type(self.expires) is not int
                or self.expires <= time.time()
                or not re.fullmatch("[a-f0-9]{40}([a-f0-9]{24})?", self.candidate)
                or not all(re.fullmatch("[a-f0-9]{64}", v) for v in (self.revision, self.evidence))):
            raise ValueError("Invalid fourth-cycle scope")
        proof = dict(actor=self.actor, project=self.project, source=self.source, previous=self.previous,
                     candidate=self.candidate, revision=self.revision, evidence=self.evidence,
                     run=self.run, expires=self.expires, ceiling=4, bundle=bundle.digest,
                     inputs=digest(bundle.plan), contract=digest(bundle.raw))
        if self.authorize(proof) is not True:
            raise ValueError("Current owner authorization required for fourth cycle")


class Compiler:
    """Callers supply trusted host controls and a fresh isolated root per version."""

    def __init__(self, root: Path, rules: PathRules, store: Register, context: PlanningContext,
                 registry: Registry, policy: dict, authorize: Callable[[str, str], bool], *,
                 snapshots: Snapshots | None = None) -> None:
        self.snapshots = snapshots
        self.root, self.rules, self.store = root, rules, store
        self.context, self.registry = context, registry
        self.policy, self.authorize = policy, authorize
        self.revision_grant: RevisionGrant | None = None

    def cycle_limit(self, bundle: Bundle) -> int:
        if not bundle.previous or bundle.previous.contract_version < 3 or not self.revision_grant:
            return 3
        self.revision_grant.check(bundle)
        return 4

    def _read(self, path: str) -> bytes:
        try:
            return confined_path(self.root, path).read_bytes()
        except OSError as error:
            raise ValueError(f"Missing pinned file {path}") from error

    def compile(self, request: dict, checks: list[dict], *,
                previous: Contract | None = None) -> Bundle:
        self.context.validate(self.root)
        policy = self.policy
        providers = self.registry.resolve(policy)
        model = reconcile(self.store.history(), policy.get("document", "brief"))
        if set(request) != {"project", "module", "journeys", "units"}:
            raise ValueError("Unexpected production fields")
        graph = build_graph(model, request, self.context, self.rules)
        normalized = {key: deepcopy(graph[key]) for key in request}
        frozen = freeze(checks, policy)
        checks = json.loads(frozen.raw)
        version = previous.contract_version + 1 if previous else 1
        base = policy.get("feature_folder", "001-" + self.context.change)
        if "/" in portable_path(base):
            raise ValueError("Invalid export location")
        folder = "specs/" + base
        refs = {}
        for name in ("presentation", "coding-profile", "environment"):
            path = name + ".json"
            refs[name.replace("-", "_") + "_ref"] = dict(path=path, sha256=digest(self._read(path)))
        jobs = graph["units"]
        if not policy.get("baseline") or not policy.get("tool"):
            raise ValueError("Missing tool or baseline")
        for check in checks:
            if not set(check["features"]) <= graph["journeys"].keys():
                raise ValueError("Verification outside scope")
        for feature in graph["journeys"]:
            applicable = [r for r in checks if feature in r["features"]]
            if ({r["level"] for r in applicable} != set(range(1, 8))
                    or not {"human-behavior", "human-visual"} <= {r["id"] for r in applicable}):
                raise ValueError(f"Incomplete checks for {feature}")
        for key, job in sorted(jobs.items()):
            if {"instructions", "estimate", "test_hash"}.intersection(job):
                raise ValueError("Derived assignment fields are compiler-owned")
            root = "Tests" if job["scope"] == "test" else "Runtime"
            validate_owned_path(job["path"], (root,), self.root, self.rules, ())
            estimate = assess(job, policy, history=policy.get("attempt_history", {}).get(key, ()))
            if estimate.limits:
                raise ValueError(f"{key} requires reassessment: {estimate.limits}, {estimate.split}")
            job["estimate"] = estimate.demand
        _validate_capacity(jobs, policy["allowances"], policy.get("attempt_history", {}))
        for key, job in sorted(jobs.items()):
            job["instructions"] = providers["planner"].handler(deepcopy(job))
            if not isinstance(job["instructions"], dict) or not job["instructions"]:
                raise ValueError(f"Missing domain instructions: {key}")
            if job["scope"] == "test":
                job["test_hash"] = digest(self._read(job["path"]))
        trace = {}
        for key, journey in sorted(graph["journeys"].items()):
            item = model.items[key]
            trace[key] = dict(task=journey["task"], source=item.source.digest,
                              revision=item.source.rev, anchor=item.anchor,
                              decision=model.decisions[key].digest, meaning=item.meaning,
                              units=sorted(k for k, u in jobs.items() if key in u["features"]),
                              checks=[row["id"] for row in checks if key in row["features"]])
        if len({t["task"] for t in trace.values()}) != len(trace):
            raise ValueError("Duplicate task projection")
        # Mutable attempt records constrain admission, never the immutable cycle identity.
        frozen_policy = {k: v for k, v in policy.items() if k != "attempt_history"}
        plan = dict(format_version=1, contract_version=version, folder=folder,
                    request=normalized, checks=checks, trace=trace, references=refs,
                    check_digest=frozen.digest, policy=digest(canonical(frozen_policy)),
                    allowances=policy["allowances"], context=self.context.to_dict(),
                    specialists={k: v.pin() for k, v in providers.items()},
                    sources={k: dict(content=item.meaning, source=item.source.digest,
                                     decision=model.decisions[k].digest)
                             for k, item in model.items.items() if k in model.approved},
                    **graph)
        body = canonical(plan)
        spec = ("# " + self.context.change + "\n\nProduction plan SHA-256 " + digest(body)
                + "\n\n" + "\n".join(f"- {k} {model.items[k].text}" for k in trace) + "\n").encode()
        bundle = Bundle(body, spec, _project(plan, spec, previous), previous)
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for ref in refs.values():
                atomic_write(root, ref["path"], self._read(ref["path"]))
            atomic_write(root, folder + "/spec.md", bundle.spec)
            load_contract(bundle.raw, root, self.rules, previous=previous, max_cycles=self.cycle_limit(bundle))
        return bundle

    def _validate(self, bundle: Bundle) -> None:
        plan = json.loads(bundle.plan)
        if not isinstance(plan, dict) or plan.get("format_version") != 1:
            raise ValueError("Unsupported production plan")
        if bundle != self.compile(plan["request"], plan["checks"], previous=bundle.previous):
            raise ValueError("Stale production plan")
        for grant in ("scope", "review", "tests", "red", "baseline", "tools"):
            if self.authorize(grant, bundle.digest) is not True:
                raise ValueError(f"Missing compiler grant: {grant}")
        if bundle.previous and self.authorize("revision", bundle.digest) is not True:
            raise ValueError("Unauthorized successor")

    def publish(self, bundle: Bundle) -> Contract:
        """Publish validated bytes in the private Harness. Write the runtime file last."""
        with file_guard(self.root, "specs/production.guard"):
            self._validate(bundle)
            files = bundle.files()
            for path, data in files.items():
                if confined_path(self.root, path).exists() and self._read(path) != data:
                    raise ValueError("Use a fresh revision root")
            store = self.snapshots
            if store is not None:
                plan = json.loads(bundle.plan)
                if store.project != plan["project"] or plan["folder"] != "specs/" + store.feature:
                    raise ValueError("Wrong publication scope")
            guard = (store.publishing(self.root, bundle.raw, bundle.spec, self.rules,
                                      bundle.previous, self.cycle_limit(bundle))
                     if store else nullcontext())
            with guard:
                for path, data in files.items():
                    atomic_write(self.root, path, data)
                if store is not None:
                    self._validate(bundle)
        return self.admit(bundle)

    def admit(self, bundle: Bundle) -> Contract:
        self._validate(bundle)
        if any(self._read(path) != raw for path, raw in bundle.files().items()):
            raise ValueError("Published production bytes changed")
        limit = self.cycle_limit(bundle)
        current = load_contract(bundle.raw, self.root, self.rules, previous=bundle.previous,
                                max_cycles=limit)
        if self.snapshots is not None:
            plan = json.loads(bundle.plan)
            name = plan["folder"] + f"/contract.v{current.contract_version}.json"
            if (self.snapshots.project != plan["project"] or
                    self.snapshots.resolve(name, current.sha256, self.rules, max_cycles=limit)[0] != current):
                raise ValueError("Invalid publication snapshot")
        return current

    def review_packets(self, bundle: Bundle, contract: Contract, root: Path,
                       rules: PathRules, candidate: str) -> dict[str, dict]:
        """Re-admit, then project only the obligations linked to each author."""
        if self.admit(bundle) != contract:
            raise ValueError("Review contract differs from compiler admission")
        plan = json.loads(bundle.plan)
        model = reconcile(self.store.history(), self.policy.get("document", "brief"))
        jobs = plan["units"]
        packets = {}
        for unit in contract.units:
            if unit.role != "test" or unit.status != "active":
                continue
            job = jobs[unit.id]
            path = job["path"]
            if unit.owns != (path,) or rules.normalise_path(path) != self.rules.normalise_path(path):
                raise ValueError("Review ownership differs from the admitted path")
            target = confined_path(root, path)
            if not target.is_file() or digest(raw := target.read_bytes()) != job["test_hash"]:
                raise ValueError(f"Missing or changed pinned test for {unit.id}")
            features = set(job["features"])
            links = {}
            for link in contract.test_links:
                if link.author_unit != unit.id:
                    continue
                shared = features.intersection(*(jobs[k]["features"] for k in link.implementing_units))
                if not shared:
                    raise ValueError("Unmapped test link")
                links[link.test_id] = sorted(shared)
            if not links or set().union(*links.values()) != features:
                raise ValueError("Missing test coverage mapping")
            assignments = {}
            for feature in sorted(features):
                trace = plan["trace"][feature]
                item = model.items[feature]
                if (unit.id not in trace["units"] or not trace["checks"]
                        or item.meaning != trace["meaning"]):
                    raise ValueError("Stale test coverage mapping")
                assignments[feature] = dict(task=trace["task"], criterion=item.text,
                                            checks=sorted(trace["checks"]))
            fields = ("id", "level", "scenario", "threshold", "rubric", "capture",
                      "evidence", "manual", "exclude")
            checks = [{k: row[k] for k in fields if k in row}
                      for row in sorted(plan["checks"], key=lambda row: row["id"])
                      if features.intersection(row["features"])]
            coverage = dict(contract=contract.sha256, candidate=candidate, unit=unit.id,
                            test_hash=job["test_hash"], check_digest=plan["check_digest"],
                            links=links, features=assignments, checks=checks)
            packets[unit.id] = dict(coverage=coverage, files={path: raw.decode("utf-8")})
        if not packets:
            raise ValueError("Production review requires a pinned test")
        return packets

    def dispatch(self, bundle: Bundle, observe: Callable[[str, dict], object], *,
                 prior: Bundle | None = None, previous_hashes: dict[str, str] | None = None,
                 current_hashes: dict[str, str] | None = None) -> None:
        """Rehearse approved units using the trusted offline handlers in dependency order."""
        from .production_successors import compatibility

        self.admit(bundle)
        plan = json.loads(bundle.plan)
        if (prior is None) != (bundle.previous is None):
            raise ValueError("Expected the exact predecessor for a revision")
        report = (compatibility(prior, bundle, previous_hashes or {}, current_hashes or {})
                  if prior else {})
        for group in plan["frontiers"]:
            for key in group:
                job = plan["units"][key]
                if job["scope"] == "test" or (report and report[key].action == "preserve"):
                    continue
                self.admit(bundle)
                providers = self.registry.resolve(self.policy)
                history = self.policy.get("attempt_history", {}).get(key, ())
                result = assess(job, self.policy, history=history).dispatch(
                    lambda: providers["worker"].handler(deepcopy(job)))
                _check_response(result, job, self.policy["operation"], "worker")
                evidence = providers["verifier"].handler(dict(deepcopy(job), result=result))
                _check_response(evidence, job, self.policy["operation"], "verifier")
                observe(key, dict(instructions=job["instructions"], result=result, evidence=evidence))
