# Brainstorm

## Outcome and acceptance criteria

Resolve W1 in openspec/changes/archive/2026-12-23-index-production-assets/verify-report.md before the second M07 change. Preserve KNW-003, KNW-004 and E1 under docs/framework-capabilities.md and docs/engineering-requirements.md. A request must withhold its result if the authority used for an earlier member becomes stale while processing another. A fresh request can use the remaining permissions.

## Current evidence and constraints

Reproduced both cases with the offline library on codex/index-production-assets at 3c270db plus the pending M07 files.

- Revoke model during the adaptation check for variant. Selection returned reuse for model. The next query recommended adaptation of variant.
- Warm a sheet ordered model then icon. Revoke model on the final icon check. The same cached labels and bytes returned with one hit. The next lookup refused access. No external transfer occurred.

Library.select and Library._members evaluate permissions sequentially. AssetIndex.require_current checks only SQLite inventory identity. Neither policy revocation nor a change to a published pin necessarily advances that generation. Previews.get repeats member checks, but each pass still has a last member.

## Alternatives and trade-offs

Repeating individual callbacks moves the race to a later callback. A single lock across rendering would delay revocation and risk blocking nested host operations. Prefer a host-issued revision covering all applicable decisions, with short checks at the points that use those decisions. Deny a changed request and let the caller initiate a fresh one. This avoids replaying renders or packet preparation.

## Decisions and assumptions

The owner requested a corrective proposal and preservation of pending work. The proposed host contract requires a reliable authorization revision. Only the synthetic host constructs Library in this checkout. Plan its setup migration before the new test freeze, retaining every existing assertion. No implementation, scope expansion or production grant is authorized here.

## Open questions

None for this offline correction. Hosts that cannot prove a consistent authorization decision must withhold results.
