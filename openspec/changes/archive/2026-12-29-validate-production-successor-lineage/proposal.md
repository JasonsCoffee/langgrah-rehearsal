# Proposal

## Why

The M10 rehearsal stopped at task 5.1 because assessment requires a restart and final delivery in one run. Two authorized revisions separate these events, and assigning the earlier checkpoint to the final run would falsify its origin.

## What Changes

- Keep existing single-run assessment and require independent proof that the interrupted and resumed observations belong to the same run.
- Allow a later verified completion only through an unbroken, authenticated series of owner revisions. Corroborate actual parents with ledger handoffs and versioned contracts.
- Bind reopened evidence to the assessment digest, reconcile charges once, retain holds and reject missing, ambiguous or altered records.
- Demonstrate both paths offline and check retained M10 evidence under current read permissions. Keep unproven claims open.

## Capabilities

### New Capabilities

- `production-successor-lineage` assesses continuity from a historical restart to a later reviewed and delivered run.

### Modified Capabilities

None. The production-rehearsal delta remains in the active parent change. Ledger, publication and delivery requirements retain their existing meanings.

## Impact

Under HANDOFF.md, docs/implementation-roadmap.md and docs/production-rehearsal.md, scope is the assessment in src/unity_coder/core/rehearsal.py, its trusted operator in scripts/production_rehearsal.py, offline regressions and operator guidance. Success requires a valid two-hop example, unchanged single-run outcomes and explicit rejection of false joins without altering accounting or granting authority. No dependencies, runtime format changes, live dispatch, new delivery or change to the approved matrix.
