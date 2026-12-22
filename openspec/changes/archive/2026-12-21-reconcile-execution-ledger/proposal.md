# Proposal

## Why

A run can retain the correct total while leaving an operator unable to distinguish work in flight from a request whose outcome is unknown. Before M03 can resume authorized work, the framework needs consistent evidence for what was spent, what remains reserved and which decisions authorize further work across runs.

## What Changes

- Admit requests under all applicable limits in one decision, retaining capacity for mandatory final review.
- Distinguish confirmed non-dispatch, active reservations, unresolved exposure and actual usage. Settle late receipts once against the original identity even across revisions.
- Persist and replay separately authorized extensions without refunding previous work. Keep renewal conditional on policy approval. Require explicit owner reconciliation for unknown paid outcomes.
- Produce read-only resource reports, forecasts and before/after snapshots. Account for failures and avoid double allocation during authorized transfers.
- Prove race, interruption and compatibility behavior offline with separate processes and synthetic transports.

## Capabilities

### New Capabilities

- `execution-ledger` — Shared resource admission, settlement, grant history, attribution and reconciliation across execution boundaries.

### Modified Capabilities

None. Preserve the existing execution-lifecycle budget rules, production-authority gates, repair-evidence review protection and framework-compatibility requirements.

## Impact

First M03 change following 127afdf. Extend HANDOFF.md phase 5 accounting and recovery under docs/implementation-roadmap.md, docs/requirements-traceability.md, docs/framework-capabilities.md, docs/engineering-requirements.md and docs/decisions.md D-29 through D-32. See Q9 and Q11 of docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md.

Lead RES-001, RES-004 and the J2 accounting portion of RES-006. Exercise the ledger boundaries of EXE-002 and EXE-004 through F2, F4, F5 and relevant F1, F3 and H2 cases. Require one affordable winner, exact replay, conservative holds and a reproducible balance. Record remaining obligations explicitly.

The second change, resume-authorized-work, owns end-to-end restart, host and worktree recovery, repair routing and subscription selection (EXE-002 through EXE-005, RES-002, F1, F3, F6 and H2). Preserve inputs for later matched efficiency comparisons. This proposal changes no model route, runtime contract layout or production authority. It requires no new dependency, paid call or game project.
