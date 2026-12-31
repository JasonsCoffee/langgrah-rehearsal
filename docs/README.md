# Design specs

Adopted design for the Codex/OpenSpec Architect ⇄ LangGraph pipeline. These documents are the
contract; code is written against them, not the other way round.

For a handoff, read [current evidence](../HANDOFF.md#status) first.
Use the [quick start](../QUICKSTART.md) for commands and this index for
the decisions and procedures behind them.

## Next-generation architecture

- [Production contracts](production-contracts.md) covers planning, verification and revision.
- [Game Design Model](game-design-model.md) covers Harness inputs, decisions and scope review.
- [Verified production artifacts](production-artifacts.md) covers publication, selective holds and escalation.
- [Production assets](production-assets.md) covers identity, reuse and progressive inspection.
- [Worker context](worker-context.md) covers scoped retrieval, repair formats and offline comparison.

[Rehearsal next-generation framework design](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md)
records the twelve target decisions for multidisciplinary production. Current
execution remains governed by the adopted specifications below.

[Illustrated Word edition](superpowers/specs/Rehearsal-Framework-Design.docx)

[Engineering requirements and acceptance criteria](engineering-requirements.md)
cover the seven Section 4 problems and three cross-cutting gaps. These are
the criteria used to assess the roadmap.

[Framework capabilities](framework-capabilities.md) define the target behavior
and acceptance scenarios for each subsystem. The [traceability matrix](requirements-traceability.md)
maps them to all twelve decisions and 41 engineering criteria. Both documents are approved.

[Implementation roadmap](implementation-roadmap.md) sequences all ten milestones,
from source preservation through the end-to-end production rehearsal.

The [storage compatibility matrix](storage-compatibility.md) records the offline M01 checks and limits.

## Scope

Rehearsal coordinates game production from approved design to controlled
delivery. The core owns contracts, task boundaries, frozen tests, review
and budgets. Unity/C# is the first adapter. Examples such as `DinerState`
and `QueueReorderTests` illustrate that adapter.

`adapters.md` holds the line. Any Unity reference inside core logic is a bug.

| Doc | Answers |
|---|---|
| [boundary-contract.md](boundary-contract.md) | What crosses the Architect/graph line, and who decides what |
| [verification.md](verification.md) | How truth is established, and how blame is attributed |
| [loop-control.md](loop-control.md) | When to retry, escalate, or stop; what a run may cost |
| [unity-cli.md](unity-cli.md) | Dedicated Unity 6 host, CLI commands and callback verification |
| [adapters.md](adapters.md) | What varies per stack; core versus adapter |
| [decisions.md](decisions.md) | Decision log with rationale and rejected alternatives |
| [dev-environment.md](dev-environment.md) | Workstation setup: interpreter pinning, toolchain, dev server, Windows tuning |
| [runtime-resilience.md](runtime-resilience.md) | Model output, context, feedback and owner-reconciliation amendments |
| [antigravity-coder.md](antigravity-coder.md) | Subscription coder, authorization and remaining quota |
| [codex-worker-backend.md](codex-worker-backend.md) | Optional session isolation, usage and authorization |
| [delegated-apply.md](delegated-apply.md) | Target Apply routing, host binding and stop conditions |
| [backend-consolidation.md](backend-consolidation.md) | Backend composition, evidence handling and migration |

## Reading order

1. Read the [boundary contract](boundary-contract.md) for unit, contract,
   dossier, defect class and the two loops.
2. Follow the [architecture and requirements](#next-generation-architecture)
   through the traceability matrix to the milestone that owns the capability.
3. Check the [production rehearsal](production-rehearsal.md), [readiness audit](post-m10-readiness-audit.md)
   and [release baseline](release-baseline.md) for evidence and remaining limits.
4. For operations follow [delegated Apply](delegated-apply.md),
   [production controls](delegated-apply.md#shared-production-controls),
   [recovery](delegated-apply.md#resume-a-delegated-run) and
   [controlled delivery](controlled-delivery.md). Each action requires its own authority.

## Status

M01–M10 culminated in an accepted synthetic Windows rehearsal. M11.1
recorded baseline evidence and corrected blocker diagnostics. M11.2 covers
handoff guidance. Candidate qualification (M11.3) and repeatable target
onboarding (M12) are pending. See [handoff status](../HANDOFF.md#status)
for the exact revisions and local additions. D-19 through D-33 extend the
original D-01 through D-18 decisions.

Open items are listed at the end of each document and consolidated in
`decisions.md`.
