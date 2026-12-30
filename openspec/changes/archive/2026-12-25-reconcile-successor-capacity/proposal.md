# Proposal

## Why

M10 task 4.5 cannot fund a scoped successor because the shared call ceiling predates the approved role limits and each replaced run still protects a separate final review. The current feature extension cannot reconcile the entire path.

## What Changes

- Introduce an explicit owner-authorized transition for an exclusive replacement within one shared accounting path. Bind cumulative coder and Judge caps to the same history.
- Close superseded runs to further spending, preserve charges and unresolved exposure, and protect one successor final review before permitting other work.
- Report the transition and prove safe replay, refusal and crash recovery offline. Preserve existing extension and renewal behavior.

## Capabilities

### New Capabilities

### Modified Capabilities

- `execution-ledger` — Reconcile authorized shared call bounds and final review protection across superseded runs.

## Impact

BudgetLedger, execution_ledger, ledger_report, provider admission and recovery, offline tests and operator guidance. Follow docs/production-rehearsal.md, docs/engineering-requirements.md J2 and J4 and docs/decisions.md. Acceptance requires the reproduced eight-call history, seven remaining calls including one protected Judge, independent role enforcement and unchanged token ceilings after restart. No new dependencies, live migration, provider calls, policy renewal or game changes.
