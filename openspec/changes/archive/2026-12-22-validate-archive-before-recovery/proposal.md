# Proposal

## Why

A stopped run can have an archived result that contradicts its active result before recovery starts. The current check arrives too late to prevent ledger writes or a checkpoint that the next worker cannot resume.

## What Changes

- Check any existing archive for the current stopped operation before accounting, reconciliation or selection of a successor.
- Refuse malformed or conflicting evidence without consuming authority, publishing a decision, changing the checkpoint or entering a service.
- Recheck after callbacks. Keep legitimate accounting when a conflict appears later.
- Preserve ordinary first retirement, exact archive reuse, version isolation and crash recovery. Exercise both operational retries and authenticated review.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `execution-lifecycle` — Clarify when the stopped checkpoint requirement applies to an archive that predates the transition.

## Impact

HANDOFF.md phase 5 and docs/implementation-roadmap.md M03 govern the change alongside docs/runtime-resilience.md, docs/framework-capabilities.md EXE-002/004/005 and docs/engineering-requirements.md F1, F2 and H2. Scope is shared transition validation, executor and worker entry checks, offline regression fixtures and recovery guidance. Preserve existing record formats, ledger policy, review decisions and dependency set.

Acceptance requires byte-identical state on initial conflict, retained charges on later conflict, actionable refusal and one permitted effect across reconnects. No live requests, replacement authority or automated evidence repair.
