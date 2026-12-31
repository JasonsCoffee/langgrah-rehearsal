# AGENTS.md

Standing instructions for agents working in this repository.

This file governs **this repo** (the framework itself). It is unrelated to the
managed constraints block the framework writes into *target* repositories at
runtime — do not conflate them.

## What this repo is

Rehearsal turns approved design inputs into versioned production contracts.
The Architect coordinates scope and review. LangGraph executes isolated
units with enforced ownership and blocking verification. Unity/C# is the
first adapter. The framework also tracks assets, evidence and delivery.

## Status

Read [handoff status](HANDOFF.md#status) before selecting a revision.
The framework lives in `src/unity_coder/` and its offline suite in `tests/`.
M10 demonstrated the production lifecycle in a synthetic Windows study.
M11.1 recorded a point-in-time baseline and resolved W1. Check HEAD and
pending files because the audit commit alone lacks these additions.

M11.2 covers the five guides. Candidate qualification (M11.3) and
self-service target onboarding (M12) are pending. The [audit](docs/post-m10-readiness-audit.md)
defines their scope. Preserve settled decisions and previous evidence.
Do not treat the historical target delivery or study acceptance as
authorization for another run, transfer, promotion or cleanup.

Keep reusable workers, adapters and synthetic fixtures here. Target planning,
contracts, launch scripts and acceptance records belong in the target Harness.
Runtime code, assets and permanent gameplay tests belong in the target project.
Use external Git worktrees for changes and testing. Keep private run state,
receipts, captures and logs outside the source checkouts.

For target features, follow [target setup](QUICKSTART.md#configure-the-target-project)
before Apply. Verify the effective routing policy and registered host in the
selected planning worktree. If either is missing, stop before coding. Never
use the generic Apply loop as a fallback. Framework development retains its
own [OpenSpec workflow](README.md#openspec-workflow-for-framework-development).
For either target schema (`spec-driven` or `superpowers`), require the
authorized run binding as well as host registration. Check [spending limits](QUICKSTART.md#spending-and-quota)
before dispatch. On interruption, [inspect and reconcile](QUICKSTART.md#5-progress-and-review)
before any authorized retry.

## Milestone worktrees

Start each framework milestone in a fresh external Git worktree on a
codex/ feature branch from the previous verified milestone's exact handoff
commit. Follow the [milestone checklist](QUICKSTART.md#framework-milestone-worktrees).
Keep older worktrees and pending changes intact. Never import their uncommitted
files into a new milestone without a separate review and authorization.

## Read before writing code

1. `HANDOFF.md` — current status, acceptance limits and traps
2. `docs/README.md` — scope and document index
3. The specific spec document for the phase you are working on

The `docs/` tree is authoritative. If code and docs disagree, the docs are right
and the code is wrong.

## Rules that cannot be inferred from the code

- **Core contains no Unity, no C#, no `dotnet`.** Per-stack behaviour lives behind
  `StackAdapter`. A Unity import under core is a defect.
- **Path case rules come from the adapter.** Never lowercase a path to compare it.
- **Tests are frozen before implementation runs.** A coder must never be able to
  edit the tests it has to pass.
- **`contract_version` is the cycle number.** Do not introduce a separate counter.
- **Verification blocks.** Do not convert it to events or webhooks.
- **Generated files are exempt from ownership enforcement** (`.meta`, `obj/`,
  `*.g.cs`).
- **`defect_class` is per unit.** A dossier-level verdict was a bug.
- **No absolute paths anywhere.** Not in code, docs, config, comments, or examples.
  The repository is copied between machines. Use repo-relative paths, `%PROGRAMFILES%`
  style environment variables, or `<placeholder>` syntax in documentation.

Full list with rationale: `HANDOFF.md` § Non-negotiables, and `docs/decisions.md`.

## Conventions

- OpenSpec skills are installed in `.agents/skills/` for Codex and
  `.codebuddy/skills/` for CodeBuddy. Read `openspec/config.yaml` before using
  them. `docs/` remains authoritative; OpenSpec artifacts do not supersede the
  frozen design or change the framework's runtime contract layout.
- Run the pinned CLI with `pnpm exec openspec` (or `npm exec -- openspec`).

- Python 3.12, managed by `uv`. Follow [offline setup](QUICKSTART.md#1-offline-setup)
  for `uv sync --frozen`, tests and graph discovery.
- `pyproject.toml`, not `requirements.txt`.
- Type hints on public functions. No `Any` where a real type fits.
- Tests must run with no network access and no Unity installed. If a test needs
  either, the boundary has leaked.
- Do not add dependencies without flagging why. `tree-sitter-c-sharp` and the
  LangGraph packages are expected; anything else is a conversation.
- Keep `docs/` prose in the existing voice: decisions with rationale, rejected
  alternatives recorded.

## Verification

Before claiming a phase complete:

```bash
uv run pytest -q
uv run langgraph dev --allow-blocking    # graph must compile and be listed
```

State which phase acceptance criteria are met and which are not. Do not report a
phase as done when its acceptance criteria are partially satisfied.

## Never

- Commit to a mainline branch or push anywhere.
- Delete or restructure `docs/` without explicit instruction.
- Rewrite a spec to match the code. Change the code.
- Run destructive filesystem commands outside this repo.
- Edit `docs/decisions.md` entries that are already settled — add a superseding
  decision instead.
