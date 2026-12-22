# Proposal

## Why

M03 Verify warning W1 exposed a direct reservation that the owner could never settle after a crash. Close this gap before resume-authorized-work so unresolved usage can be reconciled safely.

## What Changes

- Give newly enrolled direct requests a durable accounting binding when omitted. Preserve explicit identifiers and ModelCalls request digests.
- Let the trusted host retrieve the original binding after restart or contract revision. Require separate evidence and owner authorization for settlement.
- Reject malformed bindings before any debit. Preserve historical unknown holds and unshared behavior.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `execution-ledger` — Require a recoverable binding for every new shared admission.

## Impact

HANDOFF.md phase 5, docs/engineering-requirements.md F1/F2, docs/framework-capabilities.md RES-001 and EXE-004, docs/loop-control.md and docs/storage-compatibility.md govern this correction. Limit changes to BudgetLedger, supporting ledger helpers, host documentation and new offline tests. Accept when the 20/5 hold survives two restarts, authenticated settlement charges 5/1 once, conflicts remain blocked and prior tests stay frozen. No new dependencies, migration, authority changes or paid calls.
