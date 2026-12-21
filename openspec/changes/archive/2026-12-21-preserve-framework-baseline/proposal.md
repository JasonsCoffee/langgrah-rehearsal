# Proposal

## Why

The M01 handoff needs a reproducible source reference before regression measurement. A clean design branch cannot establish that pending recovery edits, untracked sources and unrelated user work are recoverable.

## What Changes

- Add a read-only inventory and isolated reconstruction workflow with private recovery material, separately hashed layers and a redacted review record.
- Account for every branch delta and pending path. Preserve original checkouts and stop on drift, missing bytes, unsafe paths or uncertain ownership.
- Identify a clean committed reference and rollback points for the second M01 proposal. Prove two isolated source reconstructions and reject contamination.

## Capabilities

### New Capabilities

- `framework-source-preservation` — Inventory, reconstruct and reconcile framework sources without modifying original worktrees.

### Modified Capabilities

None. Runtime ownership, recovery, spending, acceptance and presentation remain governed by existing specs.

## Impact

Use docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/engineering-requirements.md, docs/requirements-traceability.md and docs/decisions.md. This first M01 change covers ARC-003, G1, G2 and G4, with G3 and H1 evidence continued by verify-framework-compatibility. Keep tooling outside the runtime graph. No runtime API, production data, paid execution, canonical promotion, policy activation or cleanup is included.
