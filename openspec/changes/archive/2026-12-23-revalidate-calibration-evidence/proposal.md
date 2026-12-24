# Proposal

## Why

M08 review W1 showed that a character handoff could pass replay after a retained calibration frame disappeared. Integrated media verification needs to distinguish intact evidence from an incomplete historical record before it relies on either.

## What Changes

- Require candidate validation, live exercise and handoff replay to verify each file referenced by the approved conversion report against its recorded digest.
- Stop on missing, changed, unreadable or invalid evidence before affected actions. Identify the failing relative path or report without exposing machine paths.
- Preserve valid historical replay and prior approvals. Never repair or regenerate evidence as a side effect of validation.
- Demonstrate the original failure offline, prove denial before side effects and replay the intact accepted study read-only when available.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `character-preview` — Extend preservation of the editable revision to require calibration evidence checks when reusing a candidate or replaying its handoff.

## Impact

This corrective change sits between produce-character-preview and verify-integrated-media in docs/implementation-roadmap.md. It supports ART-002, ART-003 and DEL-001 in docs/framework-capabilities.md and evidence integrity under E3, E4 and I3 in docs/engineering-requirements.md.

Scope is scripts/verify_character_preview.py, focused offline regression tests and docs/character-preview.md. Reuse existing portable checks. No dependencies, format migration, creative changes, approval reset or new production run. Acceptance requires intact replay, rejection of nested drift with outer pins unchanged, and zero unauthorized launches, writes or receipts. M08 remains open.
