# Tasks

## 1. Reproduce W3 and freeze evidence

- [x] 1.1 Record HEAD, index, tracked and untracked hashes, frozen inventory, ledger digest and parent W3 from openspec/changes/rehearse-end-to-end-production/verification.md in openspec/changes/revalidate-compatibility-measurements/verification.md. Confirm the existing protocol and reference pins before testing.
- [x] 1.2 Author tests/test_compatibility_measurements.py using tests/test_assessment_evidence.py. Cover all five cases on both sides, matching substitutions, booleans, floats, outcomes, counts, confirmed and held arrays, structural errors, missing comparison, summary fields and swapped distinct array elements. Check safe rejection before voting and unchanged input.
- [x] 1.3 In tests/test_compatibility_measurements.py test genuine and reordered objects, identical digests, both decision outcomes and mutation during resolution or voting for single and successor paths. Confirm generation rejects the mismatched outcomes independently.
- [x] 1.4 Run uv run pytest -q tests/test_compatibility_measurements.py. Record meaningful false acceptance failures and passing controls in openspec/changes/revalidate-compatibility-measurements/verification.md. Freeze all tests, helpers and fixtures before implementation. Return test or contract defects to planning.

## 2. Enforce the pinned comparison

- [x] 2.1 Update scripts/production_rehearsal.py to check the complete compatibility section against the trusted canonical expectation. Run uv run pytest -q tests/test_compatibility_measurements.py to GREEN. Confirm no invalid input reaches a vote and no vote is repeated.
- [x] 2.2 Document exact representations, safe failure and fresh recovery in docs/production-rehearsal.md. Run uv run python -B scripts/production_rehearsal.py pin and independently check the candidate digest.
- [x] 2.3 Refactor only scripts/production_rehearsal.py if needed. Run uv run pytest -q tests/test_compatibility_measurements.py tests/test_rehearsal_costs.py tests/test_assessment_evidence.py tests/test_repair_measurements.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py. Require GREEN and unchanged frozen hashes.

## 3. Review and integrate

- [x] 3.1 Review all six scenarios in openspec/changes/revalidate-compatibility-measurements/specs/compatibility-measurements/spec.md, then review code quality and boundaries. Record findings, resolutions and affected reruns in openspec/changes/revalidate-compatibility-measurements/verification.md.
- [x] 3.2 Run uv run python -B scripts/production_rehearsal.py compare --pin <reviewed-pin> --reference <clean-reference> --output <fresh-private-directory>. Require five matched cases, correct holds and three unchanged repair pairs. Repeat W3 in a fresh process with deep copies. Require zero votes for altered inputs and unchanged genuine evidence.
- [x] 3.3 Run offline uv run pytest -q --basetemp <fresh-short-directory>, uv run langgraph dev --allow-blocking and pnpm exec openspec validate revalidate-compatibility-measurements --strict. Record exit results, unity_coder discovery and compilation, acceptance limits and preservation checks in openspec/changes/revalidate-compatibility-measurements/verification.md.

## Workflow follow-up

- Verify, sync and archive separately when authorized. Resume parent task 5.1 before any milestone readiness decision.
