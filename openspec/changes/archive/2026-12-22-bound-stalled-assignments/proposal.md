# Proposal

## Why

M05 Verify found that two stalls on the same candidate can permit a third identical assignment if the failure label changes. This leaves D4 open and risks wasting paid calls.

## What Changes

- Require the same stop for stable and changing diagnostics at the configured bound, including mixed unsuccessful outcomes on an unchanged candidate.
- Exercise both direct assessment and dispatch of an approved bundle after the host records new history.
- Retain existing truncation, capacity and authority checks. Preserve the verified candidate, all charges and ceilings and report an actionable split.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-contracts` — clarify when “Size and bound assignments” must block repeated work.

## Impact

M05 under docs/implementation-roadmap.md, PLN-003 in docs/framework-capabilities.md and D4 in docs/engineering-requirements.md. Limit implementation to the shared assessment in src/unity_coder/core/assignment_sizing.py and offline regression coverage. Verify compiler behavior through its existing API. No new dependency, policy field, ledger migration, authority change or live request.
