# Proposal

## Why

M08 Verify found W1 in integrate-production-retention. The existing interrupted cleanup test proves the initial hold, but a regression that lost the reconciliation receipt on restart could still pass.

## What Changes

- Add offline regression coverage for interrupted cleanup using real private catalog files and independent Store instances.
- Prove a separate reconciliation grant is required, an intact survivor remains present and replay after reopening cannot remove it or credit the confirmed removal twice.
- Prove unexplained loss cannot mint a successful receipt, release the hold or grant another execution.
- Keep the archived tests and freeze intact. Record a new freeze for this change.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The existing production-retention scenario “Reconcile interrupted cleanup” and worker-context protection rules cover these outcomes. This change opts out of a specification delta.

## Impact

Limit Apply to tests/test_cleanup_reconciliation.py and local change evidence. Follow docs/production-retention.md, Q10, KNW-006 and the F6 and G4 boundaries. Acceptance requires durable receipt and hold checks after reopening, unchanged existing tests and a passing offline suite. No new dependencies, runtime changes, real cleanup or alterations to Pip. M08 integrated media verification remains separate.
