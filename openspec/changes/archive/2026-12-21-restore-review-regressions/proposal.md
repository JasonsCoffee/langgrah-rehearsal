# Proposal

## Why

M02 Verify reproduced a final Judge regression that returned to coding without restoring the affected unit. The authenticated human-review handler also discards the policy's restore instruction, leaving subsequent work exposed to a known regression.

## What Changes

- Require both review handlers to complete authorized restoration of the affected implementation files before retry or contract escalation when the retry policy orders it.
- Preserve the pre-repair baseline through intervening Green, refactor and review steps. Invalidate dependent evidence and retain unrelated work.
- Prove the resulting file contents and action order across revised candidates, interruptions, denial and replay. Preserve attempts, findings, charges and human decision boundaries.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `repair-evidence` — Make the rollback obligation in Bound follow-up and disputes explicit for final Judge and authenticated human regressions.

## Impact

This is a corrective follow-up to preserve-repair-evidence under M02 and HANDOFF.md phase 5. Apply docs/implementation-roadmap.md, docs/loop-control.md, docs/decisions.md D-13 and D-23, and JDG-004 in docs/framework-capabilities.md. Acceptance requires actual restoration before one eligible retry or escalation, with no duplicate effects after restart.

Scope covers the local executor, private checkpoint data, durable integration effects and offline tests. Keep parallel-tdd, execution-lifecycle and production-authority semantics unchanged. No new dependency, provider call, contract format, policy change or target project work.
