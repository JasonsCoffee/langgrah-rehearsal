# Proposal

## Why

M09 Verify found that an archived frame can still be retrieved after a companion file changes and inspection rejects the evidence. A reviewer could rely on an image whose measurements no longer match the approved capture.

## What Changes

- Require inspection and direct media requests to validate the files covered by the selected capture receipt, including raw frames and measurements.
- Refuse disclosure on missing, extra, substituted or unverifiable dependencies, including changes during reads or after earlier success. Keep errors free of private data.
- Preserve playback of intact originals, existing permissions and the read-only archive boundary. Demonstrate the correction with synthetic regressions and a retained study replay.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `playable-review` — specify the capture integrity required for each archived media read, independently of prior inspection and approval state.

## Impact

M09 corrective work under docs/implementation-roadmap.md, docs/framework-capabilities.md and docs/engineering-requirements.md. DEV-004 and the E5 evidence checks require consistent denial plus unchanged valid replay. Scope covers the study host, media authorization boundary, offline tests and operator guidance. Reuse existing receipt formats and the integrated-media and production-assets policies. No new dependency, model call, Unity run, replacement approval or delivery. Controlled delivery remains separate.
