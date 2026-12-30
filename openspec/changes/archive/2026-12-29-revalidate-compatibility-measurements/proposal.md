# Proposal

## Why

M10 task 5.1 found that the assessment accepts simulated counts that the pinned comparison rejects. That discrepancy lets altered evidence reach a readiness decision.

## What Changes

- Require exact JSON values and types for both sides of every simulated case and the comparison summary.
- Block unsupported evidence before voting and retain the existing decision checks for later changes.
- Add offline controls for all five cases, single-run and successor assessments, and valid reports with reordered keys.

## Capabilities

### New Capabilities

- `compatibility-measurements` governs the evidence accepted when reading a simulated comparison for assessment.

### Modified Capabilities

## Impact

HANDOFF.md, docs/engineering-requirements.md J1–J4 and docs/production-rehearsal.md govern this correction. Limit implementation to scripts/production_rehearsal.py, a new offline test suite and operator guidance. Preserve the M01 runner, protocol, W2 reference, all frozen tests, provider ledger and report format. No new dependencies or execution authority. Success requires zero owner callbacks for invalid input and unchanged results for fresh genuine comparisons.
