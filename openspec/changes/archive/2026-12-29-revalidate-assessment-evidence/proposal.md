# Proposal

## Why

M10 task 5.1 reproduced a readiness decision based on evidence that had become inaccessible. A subsequent assessment correctly blocked the affected capability and its dependent decision, but the first assessment had already accepted the simulated vote.

## What Changes

- Revalidate the complete evidence matrix and every claimed exclusion under current rights before offering an eligible report to its owner.
- Repeat validation after a positive decision. Reject changed records even if their resulting statuses are identical.
- Identify affected rows and dependencies without exposing private evidence. Require a new assessment and decision after invalidation.
- Keep stable assessments compatible with existing single-run and successor checks. Preserve all prior charges, reservations and decisions.

## Capabilities

### New Capabilities

- `assessment-evidence` governs the evidence and exclusion checks surrounding a human readiness decision.

### Modified Capabilities

None. The active production-rehearsal change defines the broader readiness outcome. Published successor lineage, retention and authority requirements remain unchanged.

## Impact

This corrective step supports M10 under HANDOFF.md, docs/implementation-roadmap.md and docs/production-rehearsal.md. Limit implementation to scripts/production_rehearsal.py, existing coverage rules in src/unity_coder/core/rehearsal.py if needed, operator documentation and new offline tests. Success requires reproducing both withdrawal timings and demonstrating refusal alongside a stable control. No new dependencies, model calls, production runs, ledger writes or delivery permissions.
