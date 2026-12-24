"""Shared production requests. The trusted host authenticates the caller out of band."""
from collections.abc import Callable
from hashlib import sha256
from dataclasses import dataclass
from pathlib import Path
import re

from .architect_boundary import ArchitectBoundary
from .authority import Authority
from .execution_ledger import digest
from .ownership import confined_path
from .target_profiles import TargetProfile

READS = {"onboard", "status", "usage", "contract", "plan", "review"}
WRITES = {"start", "pause", "resume", "scope", "cancel"}


class Blocked(ValueError):
    """Only fixed, disclosure-safe remedies may cross the control boundary."""


@dataclass(frozen=True)
class Command:
    action: str
    run: str = ""
    revision: str = ""
    unit: str = "*"
    candidate: str = ""
    operation: str = ""


@dataclass(frozen=True)
class Binding:
    """Constructed by a registered host for one authenticated control session.

    The host supplies approved display data and a read-only boundary. Only the
    provider context and steering callback may transfer control to a worker.
    """
    boundary: ArchitectBoundary
    authority: Authority
    game: Path
    output: Path
    protected: tuple[Path, ...]
    provider: Callable
    steer: Callable[[str, str], str]
    permitted: Callable[[Command], bool]
    running: Callable[[], bool]
    readiness: Callable[[], dict]
    brief: Callable[[], dict]
    profile: TargetProfile | None = None
    locations: dict[str, Path] | None = None
    review: Callable[[dict], dict] | None = None

    def validate(self, root: Path, change: str, cmd: Command) -> None:
        b, gate = self.boundary, self.authority
        if (b.planning_root.resolve() != root or b.context.change != change
                or gate.root.resolve() != b.state_root.resolve()
                or (gate.run, gate.revision) != (b.run_id, b.contract.sha256)):
            raise Blocked("Select the registered planning worktree and run.")
        if cmd.action not in READS | WRITES or self.permitted(cmd) is not True:
            raise Blocked("Obtain authorization for this operation and scope.")
        if ((cmd.run and cmd.run != b.run_id) or (cmd.revision and cmd.revision != b.contract.sha256)
                or cmd.unit not in {"*", *(unit.id for unit in b.contract.units)}):
            raise Blocked("Refresh the run, contract and unit identity.")
        if cmd.action in WRITES:
            if (not cmd.run or not cmd.revision or not re.fullmatch(r"[A-Za-z0-9_-]{1,96}", cmd.operation)
                    or (cmd.action == "start" and cmd.unit != "*")):
                raise Blocked("Supply a pinned run, revision and unique operation ID.")
        b.context.validate(root)
        gate.status("*")

    def discover(self) -> dict:
        b = self.boundary
        game, output = self.game.resolve(strict=True), self.output.resolve(strict=True)
        harness = b.planning_root.resolve(strict=True)
        protected = {p.resolve(strict=True) for p in self.protected} | {game, harness, b.state_root.resolve()}
        if (not game.is_dir() or not output.is_dir() or game == harness
                or any(output.is_relative_to(p) or p.is_relative_to(output) for p in protected)):
            raise Blocked("Select an isolated output outside protected checkouts.")
        if self.profile is not None:
            target = self.profile.resolve(self.locations or {})
            if target.game_root != game:
                raise Blocked("Rebind the approved game profile.")
            self.profile.validate_contract(b.contract)
        for ref in (b.contract.spec, b.contract.coding_profile_ref,
                    b.contract.presentation_ref, b.contract.environment_ref):
            if sha256(confined_path(game, ref.path).read_bytes()).hexdigest() != ref.sha256:
                raise Blocked("Restore the pinned game inputs.")
        facts = self.readiness()
        # Expose opaque checkout identities, never machine-specific paths.
        def label(path: Path) -> str:
            return digest(path.as_posix())[:16]

        def states(key: str) -> dict:
            return {name: status for name, status in facts[key].items()
                    if re.fullmatch(r"[\w.-]+", name) and status in
                    {"ready", "missing", "incompatible", "unavailable", "denied", "unknown"}}

        unavailable = {key: "Check tool availability and version before use."
                       for key, value in states("tools").items() if value != "ready"}
        return dict(schema=b.context.schema, ready=not facts.get("blocked"), unavailable=unavailable,
                    roots=dict(game=label(game), harness=label(harness), output=label(output),
                               protected=sorted(label(p) for p in protected)),
                    providers=states("providers"), tools=states("tools"),
                    remedy="Check required provider, tool and access settings." if facts.get("blocked") else "")


def milestone(binding: Binding) -> tuple[dict, dict | None]:
    """Summarize authorized design material without exposing raw source documents."""
    raw = binding.brief()
    plan = {key: raw[key] for key in ("inventory", "exclusions", "creative", "questions",
                                      "dependencies", "estimates", "risks", "destinations")}
    if raw.get("model") is not None:
        from .design_scope import propose
        proposal = propose(raw["model"])
        plan.update(inventory=sorted(proposal["inventory"]), exclusions=proposal["excluded"],
                    questions=proposal["open"])
    if not plan["inventory"] or not plan["destinations"] or not plan["estimates"]:
        raise Blocked("Complete the milestone plan and authorized destinations.")
    item = raw.get("decision")
    if item is None:
        return plan, None
    decision = {key: item[key] for key in ("unit", "question", "options", "cost", "outputs")}
    if not all(decision.values()) or decision["unit"] not in {u.id for u in binding.boundary.contract.units}:
        raise Blocked("Resolve the material question against a known unit.")
    decision["id"] = digest([binding.boundary.run_id, binding.boundary.contract.sha256, decision])
    return plan, decision
