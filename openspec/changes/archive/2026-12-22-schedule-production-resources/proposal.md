# Proposal

## Why

M05 established which assignments can run together. M06 must decide which can run safely now when multiple workers compete for a verifier, workstation headroom or provider capacity.

## What Changes

- Discover supported operations, version, mode and permissions through trusted adapters. Hold only work requiring a missing capability.
- Admit eligible graph units in deterministic order, reserving shared capacity before effects. Queue work on contention and report the cause and next authorized action.
- Serialize project access and protect human, shared and unknown sessions. Exercise cancellation, timeout and restart without duplicate dispatch.
- Exercise both delegated Apply schemas through the existing host checks and production execution path. Require parallel independent workers, exclusive verification and a dependent integrator gated on passing inputs.

## Capabilities

### New Capabilities

- `production-scheduling` — admission of graph work across shared workstation, provider and session constraints.

### Modified Capabilities

None. The existing production contract, lifecycle recovery, authority, ledger and parallel TDD guarantees continue to apply.

## Impact

First M06 change under docs/implementation-roadmap.md. Meet EXE-001, RES-005 and TOL-001/002 in docs/framework-capabilities.md and A2 in docs/engineering-requirements.md. Supply evidence for A1, A3 and A4 at the scheduling boundary. End-to-end shared controls and DEV-001 through DEV-003 remain with unify-production-controls.

Affects production execution, resume admission, delegated preflight, adapter discovery, private host state and offline tests. Preserve current runtime contract formats, review gates and user worktrees. No new dependencies, model selection policy, live tool execution, delivery or release authority.
