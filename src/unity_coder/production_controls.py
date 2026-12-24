"""Registered host composition and structured conversational Architect entry."""
from collections.abc import Callable
from contextlib import contextmanager
from dataclasses import asdict
import json
from pathlib import Path
import subprocess

from . import delegated_apply as api
from .core.architect_boundary import discover_context
from .core.production_controls import Binding, Blocked, Command, WRITES, milestone
from .core.execution_ledger import digest, encode
from .core.ownership import confined_path
from .core.storage import atomic_write, file_guard
from .production_retention import Store


def retain_decision(store: "Store", revision: str, decision: str, accepted: bool,
                    authenticate: Callable[[str, str, str, str, str, bool], bool]) -> None:
    """Host-only projection of a recorded decision. Never expose acceptance as a worker command."""
    if authenticate(store.project, store.run, store.actor, revision, decision, accepted) is not True:
        raise Blocked("Verify the original owner decision and its exact revision.")
    store.decision(revision, decision, accepted)


def blocked(remedy: str) -> dict:
    return dict(state="blocked", actor="host", next_action="resolve", remedy=remedy)


def connect(root: Path, change: str, binding: Binding) -> Callable[[Command], dict]:
    """Bind a trusted read service without opening a worker or taking its lease."""
    def handle(cmd: Command) -> dict:
        try:
            binding.validate(root, change, cmd)
            b = binding.boundary
            if cmd.action in ("onboard", "start", "resume", "review"):
                try:
                    raw = api.instructions(root, change)
                    actual = discover_context(root, raw, sources={})
                except (OSError, ValueError, RuntimeError, subprocess.SubprocessError):
                    raise Blocked("Restore the selected target's delegated Apply policy and pinned CLI.") from None
                if (actual.schema, actual.artifacts, actual.tasks) != (
                        b.context.schema, b.context.artifacts, b.context.tasks):
                    raise Blocked("Restore the approved planning inputs and schema.")
                readiness = binding.discover()
                if cmd.action == "onboard":
                    return dict(readiness, run=b.run_id, revision=b.contract.sha256, state="onboard")
                if not readiness["ready"]:
                    raise Blocked(readiness["remedy"])
            if cmd.action == "review":
                from .core.control_observation import review_snapshot
                snapshot = review_snapshot(binding, cmd.candidate)
                binding.validate(root, change, cmd)
                return snapshot
            return operate(binding, cmd)
        except Blocked as exc:
            return blocked(str(exc))
        except (OSError, ValueError, RuntimeError, KeyError, IndexError, TypeError, subprocess.SubprocessError):
            return blocked("Reconcile the pinned inputs, authorization and durable run records.")
    return handle


def _dispatch(binding: Binding, resume: bool) -> None:
    """Retain delegated preflight even for a host reached through conversation."""
    b = binding.boundary

    @contextmanager
    def checked(root: Path, raw: dict):
        with binding.provider(root, raw) as (boundary, executor):
            if (boundary.run_id != b.run_id or boundary.contract.sha256 != b.contract.sha256
                    or boundary.state_root.resolve() != b.state_root.resolve()
                    or executor.services.authority is not binding.authority
                    or executor.services.integration.path.resolve() != binding.output.resolve()
                    or executor.services.schedule is None):
                raise Blocked("Reopen the original delegated worker and output.")
            yield boundary, executor

    result = api.dispatch(b.planning_root, b.context.change, checked, resume=resume)
    if result.get("state") == "waiting" and result.get("reason") and not result.get("operation"):
        raise Blocked("Reconcile the checkpoint, resource state and grants before resume.")


def _decision_path(binding: Binding, unit: str) -> str:
    b = binding.boundary
    return b.prefix + "/controls/scope-" + digest([b.contract.sha256, unit]) + ".json"


def _persist_decision(binding: Binding, decision: dict) -> None:
    """Bind an authorized question before steering. Only a matching hold exposes it."""
    b = binding.boundary
    name = _decision_path(binding, decision["unit"])
    path = confined_path(b.state_root, name)
    with file_guard(b.state_root, name + ".guard"):
        if path.exists():
            if json.loads(path.read_bytes()) != decision:
                raise Blocked("Reconcile the existing question before changing scope.")
        else:
            atomic_write(b.state_root, name, encode(decision))


def _held_decision(binding: Binding, view: dict) -> dict | None:
    b = binding.boundary
    for unit, stop in sorted(view["blocked_units"].items()):
        if stop != "scope":
            continue
        path = confined_path(b.state_root, _decision_path(binding, unit))
        if path.exists():
            item = json.loads(path.read_bytes())
            identity = item.pop("id")
            if item["unit"] != unit or identity != digest([b.run_id, b.contract.sha256, item]):
                raise Blocked("Reconcile the original scope decision.")
            return dict(item, id=identity)
    return None


def _perform(binding: Binding, cmd: Command, view: dict) -> None:
    gate = binding.authority
    action, unit = cmd.action, cmd.unit
    if binding.permitted(cmd) is not True:
        raise Blocked("Refresh authentication and scope.")
    if action in ("pause", "scope", "cancel"):
        if action == "scope" and view["decision"] and view["decision"]["unit"] != unit:
            raise Blocked("Select the affected unit for the scope decision.")
        if action == "scope" and view["decision"]:
            _persist_decision(binding, view["decision"])
        if binding.steer(action, unit) != action:
            raise Blocked("Confirm steering with the current worker.")
        return
    if action == "start":
        if view["next_action"] != "start" or gate.status("*") != "active":
            raise Blocked("Inspect the existing run before starting work.")
        if view["decision"] is not None:
            raise Blocked("Hold the affected unit for the pending milestone decision.")
        _dispatch(binding, False)
        return
    if action != "resume" or view["usage"]["waiting"]:
        raise Blocked("Reconcile outstanding operations before continuing.")
    status = gate.status(unit)
    if status == "pause":
        if binding.steer("resume", unit) != "active":
            raise Blocked("Reconcile the pause and obtain current authority.")
        if unit != "*" or binding.running() or not view["stage"]:
            return
    elif status != "active" or unit != "*":
        raise Blocked("Scope changes and cancellation cannot be cleared by resume.")
    if binding.running() or view["next_action"] in ("start", "review", "ended", "reconcile"):
        raise Blocked("Check worker activity and resolve the pending decision.")
    _dispatch(binding, True)


def _command(binding: Binding, cmd: Command, view: dict) -> None:
    b = binding.boundary
    if cmd.candidate != (view["candidate"] or ""):
        raise Blocked("Refresh the exact candidate before acting.")
    # The ID is unique per run, including across clients and contract revisions.
    folder = b.prefix + "/controls/"
    name = folder + digest(cmd.operation) + ".json"
    path = confined_path(b.state_root, name)
    identity = digest([asdict(cmd), b.context.to_dict(), view.get("decision")])
    intent = dict(identity=identity, state="pending")
    with file_guard(b.state_root, folder + "commands.guard"):
        if path.exists():
            prior = json.loads(path.read_bytes())
            if prior == dict(intent, state="complete"):
                return
            raise Blocked("Reconcile the original operation and its receipt before retrying.")
        atomic_write(b.state_root, name, encode(intent))
    # No file guard spans a blocking worker call. Uncertain requests stay pending.
    _perform(binding, cmd, view)
    with file_guard(b.state_root, folder + "commands.guard"):
        if json.loads(path.read_bytes()) != intent:
            raise Blocked("Reconcile changed operation evidence.")
        atomic_write(b.state_root, name, encode(dict(intent, state="complete")))


def operate(binding: Binding, cmd: Command) -> dict:
    from .core.control_observation import contract_view, observe
    view = observe(binding)
    if cmd.action in ("plan", "contract", "start", "scope"):
        plan, decision = milestone(binding)
        held = _held_decision(binding, view)
        if held and decision and held != decision:
            raise Blocked("Reconcile the existing scope decision before proposing another.")
        view.update(plan=plan, decision=held or decision)
    if cmd.action == "contract":
        view["contract"] = contract_view(binding)
    if cmd.action in WRITES:
        _command(binding, cmd, view)
        view.update(observe(binding))
    return view


def architect(root: Path, change: str, action: str, **fields: str) -> dict:
    """Submit structured intent. No credential or Python import comes from the request."""
    try:
        selected = root.resolve(strict=True)
        service = api.installed_host().controls(selected, change)
        return service(Command(action, **fields))
    except (OSError, AttributeError, TypeError, ValueError, RuntimeError, ImportError, KeyError):
        return blocked("Check the registered control host and selected worktree.")
