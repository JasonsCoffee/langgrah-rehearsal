# Delegated Apply for target projects

OpenSpec supplies planning instructions. The trusted target host launches the
graph. The framework checkout keeps its standard Apply workflow. Enable
delegation in the target's planning worktree, usually its Harness.

## Configure once

From a trusted framework checkout run the [offline setup](../QUICKSTART.md#1-offline-setup).
Use the existing planning root containing `openspec/changes`. The target
must already use OpenSpec. No planning root or change is created here.

```powershell
$target = '<target-planning-worktree>'
uv run --frozen python -m unity_coder.delegated_apply configure --root $target
git -C $target status --short
```

Review and version the resulting target instructions and local schema files.
The installer appends a mandatory routing section to the project's AGENTS.md
and installs project-local copies of the pinned spec-driven and superpowers
schemas with delegated Apply instructions. It keeps schema names, planning
templates, active changes, schema selection and generated skills intact.
It refuses conflicting local definitions. Re-running with identical inputs
is safe. For schema upgrades review the local overrides against upstream
before updating them. Superpowers retains its test-first workflow,
ordered reviews and verification.md evidence requirement. A missing or altered routing policy blocks dispatch.

The target agent follows the project instructions and the CLI's Apply
instruction in place of the generated skill's inline implementation loop.
Use the framework checkout's maintained framework-architect and framework-apply
skills. A plain `openspec instructions apply` query returns instructions only.
The CLI cannot prevent a person or agent from ignoring instructions and
editing files separately. Limit write access to the authorized worktrees.

## Bind the trusted host

An operator installs a reviewed target host package in the framework's
Python environment. For example, its package metadata can declare

```toml
[project.entry-points."unity_coder.apply_hosts"]
team = "team_host:open_execution"
```

Select the unique registered name in the trusted process environment. Use
a trusted Node installation and the framework's pinned OpenSpec dependency.
Run from the framework directory. Keep credentials, budgets and host selection
out of planning files. If using a separately installed host with uv, preserve
the installed distribution when syncing the environment.

The host implements a context manager `open_execution(root, instructions)`.
It receives the resolved planning root and fresh Apply JSON. Before any model
dispatch it must verify the authorized root, change, scope and run binding.
Compose the following objects using the target's existing deployment policy.

1. Call `discover_context(root, instructions, sources=...)` with reviewed source
   mappings. Validate the versioned contract and the mapping from CLI task IDs.
   A displayed task label may differ from its CLI ID.
2. Create or reconnect the [ArchitectBoundary](boundary-contract.md) with the
   same durable run, state root and ledger. Hold the run lease while yielding
   `(boundary, executor)`. Use a ProductionExecutor with preflight, worktrees,
   independent workers, blocking verification and authenticated review.
3. Release the lease on exit, including exceptions. Never dispatch from the
   factory or select executable code from change content. Keep the latest
   approved run binding outside the planning checkout.

A trusted Python caller with an existing host may instead use
`dispatch(root, change, host)` directly. Both paths use `invoke_local`.

## Apply and reconnect

After architecture and execution authorization, use the same command for the
first handoff and subsequent review reconnections.

```powershell
$env:FRAMEWORK_APPLY_HOST = 'team'
uv run --frozen python -m unity_coder.delegated_apply apply --root $target --change <change>
```

The command checks policy, pinned CLI output, pending tasks, planning identity
and contract mappings. Unsupported schemas, blocked or completed changes,
missing providers and host failures stop the command. No inline coding,
alternate worker dispatch or checkbox writes are provided. Check the original
run's status and reconcile uncertain effects before retrying a failure.

Only an authenticated `pass` returns exit code 0 from Apply. For a nonzero
exit inspect the reported outcome. A pending review is an expected stop.
Present its exact candidate to the human. Keep an operational stop distinct
from a rejection. Request contract revision for rework. Only after accepted
pass may the Architect reconcile eligible tasks against complete evidence.
Verification, synchronization and archive stay with the Architect.

## Regression checks

Run `uv run --frozen pytest -q tests/test_delegated_apply.py` after installing
the pinned Node dependencies. A skipped integration suite provides no proof
of CLI routing. Fixtures exercise real OpenSpec discovery and LangGraph with
disposable Git repositories, offline workers and a simulated human credential.
No model subscription or Unity host is required.
