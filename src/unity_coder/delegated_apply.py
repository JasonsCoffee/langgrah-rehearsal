"""Opt-in OpenSpec Apply routing. Only a trusted installation supplies the host."""
import argparse
from collections.abc import Callable, Sequence
from contextlib import AbstractContextManager
from importlib.metadata import entry_points
import json
import os
from pathlib import Path
import subprocess
import sys

from .cli import invoke_local
from .core.architect_boundary import ArchitectBoundary, discover_context
from .core.contracts import _object
from .core.executor import ProductionExecutor
from .core.ownership import confined_path, portable_path

Host = Callable[[Path, dict[str, object]],
                AbstractContextManager[tuple[ArchitectBoundary, ProductionExecutor]]]
FRAMEWORK = Path(__file__).resolve().parents[2]
PACKAGE = FRAMEWORK / "node_modules/@fission-ai/openspec"
SCHEMAS = {"spec-driven": PACKAGE / "schemas/spec-driven",
           "superpowers": FRAMEWORK / "openspec/schemas/superpowers"}
POLICY = """## Delegated OpenSpec Apply

For every OpenSpec Apply request use LangGraph exclusively. This replaces the
generic Apply implementation loop for both spec-driven and superpowers.
Use framework-architect and framework-apply to prepare the contract. Read the
selected change and all context files. For authorized execution run from the
trusted framework checkout with the selected planning root and change name:

    uv run --frozen python -m unity_coder.delegated_apply apply --root <planning-root> --change <change>

If blocked, unavailable, unsupported, or interrupted, stop and report the
blocker. Never fall back to direct implementation, alternate agents or manual
task completion. Keep the run identity and budget. Wait for human review.
Only the Architect reconciles mapped tasks after verified accepted pass.
"""


VERIFY_POLICY = """## Independent OpenSpec Verify

For OpenSpec Verify (including pre-archive review) run the following from
the trusted framework checkout using the original external run state and
clean completion worktree. This reads the independent final Judge evidence.

    uv run --frozen python -m unity_coder.delegated_apply verify --root <planning-root> --change <change> --state-root <private-state-root> --run-id <run-id> --candidate <completion-worktree>

Treat a missing, stale or failed check as a critical blocker. Do not replace
it with self-review or mark the change ready for archive. Include the Judge
summary and task assessments in the normal OpenSpec Verify report. Check
completeness, correctness and coherence against the original artifacts.
Only an authenticated human decision can authorize framework acceptance.
"""


class ApplyBlocked(ValueError):
    """Operator-facing diagnostics with no target or provider data."""


def _instruction(schema: str) -> str:
    if schema == "superpowers":
        return POLICY + """
Preserve the Superpowers workflow. Read the brainstorm and planning inputs.
Require test review, behavioral Red and test freeze before implementation.
Check Green and Refactor evidence. Diagnose the root cause before repair.
Review specification compliance first and code quality second. Record
commands, exit codes, frozen tests, findings, resolutions and unmet criteria
in verification.md before planning completion. Never invent results.
"""
    return POLICY


def _path(root: Path, relative: str) -> Path:
    path = confined_path(root, relative)
    if path != root / relative:
        raise ApplyBlocked("Redirected policy path")
    return path


def _target(root: Path) -> Path:
    root = root.resolve(strict=True)
    if (root == FRAMEWORK or (root / "src/unity_coder/core/contracts.py").is_file()
            or not _path(root, "openspec/changes").is_dir()):
        raise ApplyBlocked("Select an existing external OpenSpec project")
    return root


def _files(root: Path) -> dict[Path, bytes]:
    """Plan both overrides before writing. Preserve unrelated project instructions."""
    if json.loads((PACKAGE / "package.json").read_bytes())["version"] != "2.0.0":
        raise ApplyBlocked("Restore pinned OpenSpec dependencies")
    files = {}
    for schema, source in SCHEMAS.items():
        base = f"openspec/schemas/{schema}/"
        for path in [source / "schema.yaml", *sorted((source / "templates").glob("*.md"))]:
            dest = _path(root, base + path.relative_to(source).as_posix())
            original = path.read_bytes()
            text = original.decode().replace("\r\n", "\n")
            if path.name == "schema.yaml":
                header, marker, _ = text.partition("\napply:\n")
                if not marker:
                    raise ApplyBlocked("Unsupported schema")
                text = header + "\napply:\n  requires: [tasks]\n  tracks: tasks.md\n  instruction: |\n"
                text += "".join("    " + line + "\n" if line else "\n" for line in _instruction(schema).splitlines())
            if dest.exists() and dest.read_text(encoding="utf-8") not in (
                    text, original.decode().replace("\r\n", "\n")):
                raise ApplyBlocked("Custom schema conflicts with target routing")
            files[dest] = text.encode()
    agents = _path(root, "AGENTS.md")
    existing = agents.read_bytes() if agents.exists() else b""
    if POLICY not in existing.decode().replace("\r\n", "\n"):
        if b"## Delegated OpenSpec Apply" in existing:
            raise ApplyBlocked("Review modified Apply policy")
        existing += (b"\n\n" if existing else b"") + POLICY.encode()
    if VERIFY_POLICY not in existing.decode().replace("\r\n", "\n"):
        if b"## Independent OpenSpec Verify" in existing:
            raise ApplyBlocked("Review modified Verify policy")
        existing += b"\n" + VERIFY_POLICY.encode()
    files[agents] = existing
    return files


def configure(root: Path) -> None:
    """Install project-local overrides without changing schema selection or generated skills."""
    files = _files(_target(root))
    for path, data in reversed(files.items()):
        if not path.exists() or path.read_bytes() != data:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)


def delivery(config: dict, action: str, **options: object) -> dict:
    """Host API. Only the trusted installation constructs config and its authenticators."""
    from .delivery_planning import Session
    try:
        if "playable" in config and not callable(config["playable"]):
            raise ValueError("Trusted playable resolver required")
        return Session(**config).perform(action, **options)
    except (TypeError, KeyError, IndexError, AttributeError, OSError, RuntimeError,
            subprocess.SubprocessError) as exc:
        raise ValueError("Delivery held. Check host binding, evidence and operation state.") from exc


def instructions(root: Path, change: str, *, verifying: bool = False,
                 reconciling: bool = False) -> dict[str, object]:
    root = _target(root)
    if "/" in portable_path(change) or change.startswith("-"):
        raise ApplyBlocked("Expected one change name")
    for path, data in _files(root).items():
        if not path.is_file() or path.read_text(encoding="utf-8") != data.decode().replace("\r\n", "\n"):
            raise ApplyBlocked("Missing or changed target policy")
    proc = subprocess.run(
        ["node", str(PACKAGE / "bin/openspec.js"), "instructions", "apply",
         "--change", change, "--json"], cwd=root, check=True, capture_output=True,
        timeout=45, env={**os.environ, "OPENSPEC_TELEMETRY": "0"})
    raw = _object(json.loads(proc.stdout))
    schema = raw.get("schemaName")
    if verifying or (reconciling and raw.get("state") == "all_done"):
        if (raw.get("changeName") != change or schema not in SCHEMAS or raw.get("state") != "all_done"
                or raw.get("missingArtifacts") or Path(raw["root"]["path"]).resolve() != root):
            raise ApplyBlocked("Verify needs the original planning root and all tasks reconciled")
        return raw
    if (raw.get("changeName") != change or not isinstance(schema, str) or schema not in SCHEMAS
            or str(raw.get("instruction")).strip() != _instruction(schema).strip()):
        raise ApplyBlocked("OpenSpec returned a different change or policy")
    if raw.get("state") != "ready":
        raise ApplyBlocked("OpenSpec change is blocked or already complete")
    context = discover_context(root, raw, sources={})
    if not any(not task.done for task in context.tasks):
        raise ApplyBlocked("No pending work")
    return raw


def installed_host() -> Host:
    """Only the operator's environment can select an installed host."""
    name = os.environ.get("FRAMEWORK_APPLY_HOST")
    if not name:
        raise ApplyBlocked("FRAMEWORK_APPLY_HOST is unset")
    providers = list(entry_points(group="unity_coder.apply_hosts", name=name))
    if len(providers) != 1:
        raise ApplyBlocked("Expected one installed Apply host for FRAMEWORK_APPLY_HOST")
    provider = providers[0]
    return provider.load()


def dispatch(root: Path, change: str, host: Host | None = None, *, resume: bool = False) -> dict[str, object]:
    root = _target(root)
    raw = instructions(root, change)
    context = discover_context(root, raw, sources={})
    with (host or installed_host())(root, raw) as (boundary, executor):
        context.validate(root)
        actual = boundary.context
        if (boundary.planning_root.resolve() != root
                or (context.schema, context.change, context.artifacts, context.tasks)
                != (actual.schema, actual.change, actual.artifacts, actual.tasks)):
            raise ApplyBlocked("Host planning identity differs")
        pending = {task.task_ref for task in context.tasks if not task.done}
        mapped = {link.task_ref for link in boundary.contract.task_links}
        if not mapped or not mapped <= pending:
            raise ApplyBlocked("Expected pending task mappings")
        # Validate the saved decision before consuming even the durable Apply grant.
        validate_review = getattr(executor.services, "validate_test_review", None)
        if validate_review is not None:
            validate_review()
        executor.validate_entry(resume=resume)
        # Installed production hosts must bind explicit run authority. A directly
        # injected local host remains the trusted offline integration seam.
        from .core.production_scheduling import Schedule
        from .core.resource_admission import Deferred

        schedule = getattr(executor.services, "schedule", None)
        if schedule is None and executor.scheduling_status() is not None:
            raise ApplyBlocked("Restore the schedule for the waiting operation")
        if schedule is not None and (not isinstance(schedule, Schedule)
                or schedule.run != executor.run_id or schedule.revision != executor.contract.sha256):
            raise ApplyBlocked("Restore the schedule for the selected run and contract")
        gate = getattr(executor.services, "authority", None)
        workers = getattr(executor.services, "workers", None)
        clients = [getattr(workers, name, None) for name in ("coder", "judge_calls")]
        if any(client is not None for client in clients):
            if schedule is None:
                raise ApplyBlocked("Supply a trusted production schedule before paid dispatch")
            if any(not getattr(client, "route", None) for client in clients if client is not None):
                raise ApplyBlocked("Bind current subscription routes before paid dispatch")
            if resume and not getattr(executor.services, "resume_resources", None):
                raise ApplyBlocked("Supply trusted verifier resource observations")
            coder, judge = clients
            if coder and judge and coder.client.config.model == judge.client.config.model:
                raise ApplyBlocked("Independent Judge required")
        if gate is None and (host is None or any(client is not None for client in clients)):
            raise ApplyBlocked("Installed host lacks production authority")
        if gate is not None:
            from .core.authority import Authority, Request
            if not isinstance(gate, Authority) or any(
                client is not None and getattr(client, "authority", None) is not gate for client in clients
            ):
                raise ApplyBlocked("Unbound production authority")
            if (gate.root.resolve() != executor.root.resolve() or gate.run != executor.run_id
                    or gate.revision != executor.contract.sha256):
                raise ApplyBlocked("Host authority identity differs")
            gate.require(Request("engine", "*", "apply", change, executor.run_id),
                         operation_id=change, identity=executor.contract.sha256, consume=True, durable=True)
        if resume:
            from .cli import resume_local
            def authorize(stage: str) -> bool:
                context.validate(root)
                if gate is None:
                    return host is not None
                gate.require(Request("engine", "*", "apply", change, executor.run_id),
                             operation_id=change, identity=executor.contract.sha256, replay=True)
                return gate.status("*") == "active"
            return resume_local(boundary, executor, authorize=authorize)
        try:
            return invoke_local(boundary, executor)
        except Deferred:
            pending = executor.scheduling_status()
            if pending is None:
                raise
            return pending


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="operation", required=True)
    for name in ("configure", "apply", "verify", "resume"):
        command = commands.add_parser(name)
        command.add_argument("--root", type=Path, required=True)
        if name == "verify":
            command.add_argument("--state-root", type=Path, required=True)
            command.add_argument("--candidate", type=Path, required=True)
            command.add_argument("--run-id", required=True)
        if name != "configure":
            command.add_argument("--change", required=True)
    args = parser.parse_args(argv)
    step = "target configuration"
    try:
        if args.operation == "configure":
            configure(args.root)
            return 0
        if args.operation == "verify":
            from .openspec_verify import verify
            step = ("check independent Judge evidence, human approval and candidate identity. "
                    "Use a trusted host for fourth-cycle revision verification")
            raw = instructions(args.root, args.change, verifying=True)
            report = verify(args.root.resolve(), raw, args.state_root, args.run_id, args.candidate)
            print(json.dumps(report, sort_keys=True))
            return 0
        step = "OpenSpec readiness or trusted host dispatch"
        if args.operation == "resume":
            from .core.resume import waiting
            try:
                result = dispatch(args.root, args.change, resume=True)
            except (ApplyBlocked, ValueError, OSError, RuntimeError):
                result = waiting("Verify installed host, run identity, stop decision, retirement evidence and authority")
            print(json.dumps(result, sort_keys=True))
            return 0 if result.get("outcome") == "pass" else 2
        report = dispatch(args.root, args.change)
        print(json.dumps(report, sort_keys=True))
        result = report.get("result")
        if isinstance(result, dict) and result.get("outcome") == "pass":
            return 0
        step = "pending review or incomplete execution (inspect run status)"
    except ApplyBlocked as exc:
        step = str(exc)
    except Exception as exc:
        step += f" ({type(exc).__name__})"
    if args.operation == "verify":
        print(f"Verify blocked: {step}. Do not archive.", file=sys.stderr)
        return 2
    print(f"Apply blocked: {step}. No direct implementation. Check policy, "
          "FRAMEWORK_APPLY_HOST and retained run evidence.", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
