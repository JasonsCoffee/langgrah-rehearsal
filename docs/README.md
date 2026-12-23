# Design specs

Adopted design for the Codex/OpenSpec Architect ⇄ LangGraph pipeline. These documents are the
contract; code is written against them, not the other way round.

Starting cold, or another agent taking over? Read `../HANDOFF.md` first — it gives
status, reading order, build order and the traps. This file is the index into the
specs themselves.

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
approved criteria for future changes.

[Framework capabilities](framework-capabilities.md) define the target behavior
and acceptance scenarios for each subsystem. The [traceability matrix](requirements-traceability.md)
maps them to all twelve decisions and 41 engineering criteria. Both documents are approved.

[Implementation roadmap](implementation-roadmap.md) sequences all ten milestones,
from source preservation through the end-to-end production rehearsal.

The [storage compatibility matrix](storage-compatibility.md) records the offline M01 checks and limits.

## Scope

This is a **general frame for AI coding**, not a pipeline for one game. The core —
contract, ownership, test freeze, defect classes, two loops, budget — is
stack-agnostic. Unity/C# is the **first adapter**, and the examples throughout
(`DinerState`, `QueueReorderTests`, `Assets/_Project/...`) are illustration from
that adapter, not assumptions in the design.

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

Start with `boundary-contract.md`. Everything else assumes its vocabulary:
**unit**, **contract**, **dossier**, **defect class**, **inner loop**, **outer loop**.

## Status

Application began 2026-11-16. D-19 through D-32 adopt the reviewed extensions;
the original D-01 through D-18 entries remain unchanged historical decisions.
HANDOFF.md records actual implementation and acceptance status. The original
wireframe was retired. The current package contains the active executor.

Open items are listed at the end of each document and consolidated in
`decisions.md`.
