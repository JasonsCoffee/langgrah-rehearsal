# langgraph-coding-framework

**Rehearsal** turns approved game design into production contracts.
The Architect plans the work. LangGraph coordinates isolated workers,
verification and independent review. People decide acceptance and
authorize delivery separately. Unity/C# is the first adapter.

M10 demonstrated a synthetic Windows workflow. M11.1 recorded the source
baseline and improved blocker diagnostics. M11.2 updates these guides.
Release qualification (M11.3) and repeatable target onboarding (M12)
remain pending.

| Where do I start? | Follow this route |
|---|---|
| Set up a source checkout | [Locked install and offline checks](QUICKSTART.md#1-offline-setup) |
| Identify the verified revision | [Handoff status and evidence](HANDOFF.md#status) |
| Choose the Apply workflow | [Framework development](#openspec-workflow-for-framework-development) or [configure the target Harness](QUICKSTART.md#configure-the-target-project) |
| Check for a trusted execution host | [Provider discovery](QUICKSTART.md#trusted-host-discovery) |
| Check spending authority | [Limits, reservations and quota](QUICKSTART.md#spending-and-quota) |
| Choose a demonstration | [Unity prerequisites and live-call boundaries](QUICKSTART.md#3-unity-demonstration) |
| Recover interrupted work | [Inspect the original run before resuming](QUICKSTART.md#recover-a-stopped-run) |

**Before target Apply**, verify routing and a single authorized host for
either `spec-driven` or `superpowers`. Stop if either check fails. Never
fall back to direct coding. Installing the framework alone leaves the
ordinary OpenSpec implementation loop available.

Agents should read [AGENTS.md](AGENTS.md), [HANDOFF.md](HANDOFF.md) and
the [design index](docs/README.md). See [backend consolidation](docs/backend-consolidation.md)
for worker composition. The [original 61-task demonstration](openspec/changes/archive/2026-11-18-formalize-unity-feature-delivery/verification.md)
records the initial implementation in November 2026.

## Design

| Doc | Answers |
|---|---|
| [`docs/boundary-contract.md`](docs/boundary-contract.md) | What crosses the line, and who decides what |
| [`docs/verification.md`](docs/verification.md) | How truth is established, how blame is attributed |
| [`docs/loop-control.md`](docs/loop-control.md) | When to retry, escalate, or stop; what a run may cost |
| [`docs/adapters.md`](docs/adapters.md) | What varies per stack; core versus adapter |
| [`docs/decisions.md`](docs/decisions.md) | Decision log, rejected alternatives, open items |
| [`docs/dev-environment.md`](docs/dev-environment.md) | Workstation setup checklist |

## Repository layout

```
docs/           design, operating procedures and evidence
openspec/       framework planning, capability specs and archives
scripts/        maintenance and evidence tools
tests/          offline regression suite
contracts/      example task contract (illustrative paths)
src/            stack-agnostic executor core and Unity adapter
unity/Editor/   Unity verification and presentation preparation helpers
examples/       opt-in isolated coding and visual demonstrations
```

## OpenSpec workflow for framework development

The [official OpenSpec](https://github.com/Fission-AI/OpenSpec) 2.0.0 CLI is a
development-only dependency. It requires Node.js 22.12 or newer. Install it with
`pnpm install --frozen-lockfile`; Python dependencies remain managed by `uv`.
Run CLI commands as `pnpm exec openspec <command>`.

All twelve workflows are checked in under `.agents/skills/` for Codex and
`.codebuddy/skills/` for CodeBuddy: propose, explore, new, continue, apply,
update, fast-forward, sync, archive, bulk archive, verify, and onboard.
In Codex, invoke `$openspec-propose` or `$openspec-explore`; in CodeBuddy,
invoke `/openspec-propose` or `/openspec-explore`. Other workflows use the
exact skill names in their `SKILL.md` files. Newly installed skills are available
on the next turn.

`openspec/config.yaml` supplies repository constraints. Planning changes live in
`openspec/changes/`, with accepted planning deltas in `openspec/specs/`.
The frozen `docs/` design remains authoritative. Runtime contracts still live at
`specs/<NNN-feature>/contract.v<N>.json`; planning artifacts remain separate from the runtime Architect/graph boundary.

New changes default to the local [Superpowers schema](openspec/schemas/superpowers/README.md):
brainstorm, proposal, specs, design, tasks, then apply with test freeze, review,
and fresh verification evidence. Validate it with
`pnpm exec openspec schema validate superpowers --json`.

To regenerate all twelve skills after installing the pinned CLI, run
`pnpm run openspec:refresh`. The refresh script isolates generator preferences
from your global OpenSpec profile. Keep repository guidance in `AGENTS.md` and
`openspec/config.yaml`, because generated skills are overwritten on refresh.

## Run the framework

Use [delegated Apply](docs/delegated-apply.md) for target execution with
either `spec-driven` or `superpowers`. It invokes the registered trusted host.
If routing or dispatch fails, stop before coding. The [framework-apply skill](.agents/skills/framework-apply/SKILL.md)
describes the Architect handoff, execution and review responsibilities.
