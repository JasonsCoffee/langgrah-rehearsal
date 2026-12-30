# Revalidate revision authority

## Why

W1 lets a previously approved fourth contract pass standalone Verify after its grant is revoked. M10 task 4.6 needs current owner authorization before relying on proof of the successor.

## What Changes

- **BREAKING** Fourth-cycle callers must supply a trusted source for fresh verification. Refuse a missing, expired, revoked or mismatched grant even when a caller raises a numeric ceiling or presents a cached pass.
- Bind authority to the actual predecessor, approved revision, successor run and published inputs. Preserve independent assessment, human decisions and completion checks.
- Keep authorized historical inspection available without turning an archive receipt into authority for a new action. Preserve ordinary versions one through three.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-contracts` requires evidence of current authority at each fourth-cycle verification boundary.
- `controlled-delivery` distinguishes historical inspection from current verification during reconciliation and delivery.

## Impact

Enforce the existing D-33 decision under HANDOFF.md, docs/loop-control.md and docs/boundary-contract.md. Affects openspec_verify, delivery_planning, their host callers and offline tests. No new dependencies, runtime contract format, live operations, ledger migration or change to acceptance authority.

Acceptance requires the reproduced stale success to become a denial, valid Verify to survive restart and checkbox reconciliation, and historical evidence and usage to remain intact. This change does not close M10.
