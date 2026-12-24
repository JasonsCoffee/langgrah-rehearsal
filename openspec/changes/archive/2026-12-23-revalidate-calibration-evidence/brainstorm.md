# Brainstorm

## Outcome and acceptance criteria

Close W1 from the archived produce-character-preview review before M08 integrated media verification. Require the retained calibration files to match their recorded hashes whenever a candidate is used or a handoff verified. Preserve historical records. Follow docs/implementation-roadmap.md M08, docs/framework-capabilities.md ART-002, ART-003 and DEL-001, and docs/engineering-requirements.md E3, E4 and I3.

## Current evidence and constraints

All 55 files named by the accepted conversion.json reopened correctly. In a read-only reproduction, substituting FileNotFoundError for just the wave4.png read made reopen return false. candidate still returned deb52751 and audit accepted handoff 81f5d8c1. No files changed. In scripts/verify_character_preview.py, plan checks the nested pins. candidate verifies the replacement manifest and the conversion report itself but never follows the report's paths. exercise and audit rely on candidate. tests/test_character_preview.py covers direct source drift only.

## Alternatives and trade-offs

Flattening calibration paths into replacement.json would change an approved digest and leave existing handoffs exposed. An audit-only check would still permit tool launches. Reuse the existing conversion pins at candidate validation and before consequential effects. The additional local reads are bounded by the recorded file set.

## Decisions and assumptions

The owner requested a proposal and preservation of pending changes. Assume existing valid evidence remains readable under the original pins and corrupt evidence remains available for diagnosis. No new approval, schema, provider or production run is needed for this plan.

## Open questions

None affecting scope. Integrated comparison and performance acceptance remain with verify-integrated-media.
