# Proposal

## Why

M10 task 4.5 cannot proceed under the approved single-writer scope. Changing a consumer's visual check marks its unchanged dependency for coding, and the registered executor requires both implementations to finish before final review.

## What Changes

- Let the planner distinguish an explicitly authorized consumer-only change from global or uncertain impact using verified predecessor and current evidence.
- Require a fresh, independently reviewed baseline before satisfying the unchanged dependency without coding. Keep the changed consumer on the normal path even when its older tests pass.
- Persist the reason and supporting pins. Recheck them on restart and candidate changes. Block stale reuse without expanding permissions or replaying work.
- Demonstrate a consumer-only run through registered delegated Apply with zero dependency coding calls and normal final verification, independent review and human gates.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-contracts` — Establish which successor differences allow a read-only dependency to be considered for reuse.
- `parallel-tdd` — Make verified reuse a recorded scheduling outcome with fresh checks and durable invalidation.

## Impact

Affects successor analysis, trusted host inputs, TDD coordination, execution checkpoints, scheduling and candidate verification. Preserve runtime contract layout, ownership, authority and accounting. No new libraries, project data or live calls. Existing runs without reuse evidence keep their current behavior.

Governed by HANDOFF.md, docs/production-contracts.md, docs/boundary-contract.md and docs/production-rehearsal.md. This correction supplies offline evidence only. The parent rehearsal still requires a real successor and all remaining gates.
