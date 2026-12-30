# Tasks

## 1. Capture the failure and freeze tests

- [x] 1.1 Record HEAD, index, tracked and untracked hashes, existing frozen inputs and the parent W1 finding from openspec/changes/rehearse-end-to-end-production/verification.md in openspec/changes/revalidate-assessment-evidence/verification.md. Confirm the parent remains at 23/27. Preserve all prior accounting and private records.
- [x] 1.2 Author tests/test_assessment_evidence.py using real coverage over all 122 rows and synthetic readers. Exercise ART-002 withdrawal while resolving G4 and during simulated approval. Assert blocked ART-002 and Q6, zero premature votes and no accepted stale digest on either execution path.
- [x] 1.3 Extend tests/test_assessment_evidence.py with revoked exclusions, denied access, changed bytes, valid replacement records with unchanged outcomes, stable approval, refusal and outstanding holds. Check exact digest, bounded reads, callback counts, safe diagnostics and unchanged accounting.
- [x] 1.4 Run uv run pytest -q tests/test_assessment_evidence.py. Record meaningful RED results for both withdrawal windows and passing stable controls in openspec/changes/revalidate-assessment-evidence/verification.md. Resolve setup errors first.
- [x] 1.5 Freeze SHA-256 hashes for tests/test_assessment_evidence.py and any new helpers. Check prior frozen tests and fixtures against their recorded hashes. Record the complete set in openspec/changes/revalidate-assessment-evidence/verification.md before implementation. Return test or contract defects to planning.

## 2. Guard both decision boundaries

- [x] 2.1 Update scripts/production_rehearsal.py to bind original records and revalidate eligibility before requesting a decision using src/unity_coder/core/rehearsal.py coverage. Run uv run pytest -q tests/test_assessment_evidence.py and confirm no stale report reaches the callback.
- [x] 2.2 In scripts/production_rehearsal.py recheck evidence, exclusions and the exact report after a positive vote for both execution paths. Preserve successor and ledger checks. Run uv run pytest -q tests/test_assessment_evidence.py to GREEN with no repeated votes.
- [x] 2.3 Document reader consistency, decision timing, blocked results and recovery in docs/production-rehearsal.md. Check against both control paths and confirm uv run python -B scripts/production_rehearsal.py pin returns a source digest.
- [x] 2.4 Refactor only within scripts/production_rehearsal.py and src/unity_coder/core/rehearsal.py as needed. Run uv run pytest -q tests/test_assessment_evidence.py tests/test_rehearsal_matrix.py tests/test_rehearsal_journey.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py tests/test_successor_lineage.py tests/test_rehearsal_costs.py. Require GREEN and unchanged frozen hashes.

## 3. Review and verify

- [x] 3.1 Review all six scenarios in openspec/changes/revalidate-assessment-evidence/specs/assessment-evidence/spec.md for compliance. Then review code quality, access boundaries and mutation risks. Record findings, verified resolutions and affected reruns in openspec/changes/revalidate-assessment-evidence/verification.md.
- [x] 3.2 Reproduce both W1 probes in a fresh offline process. Repeat uv run python -B scripts/production_rehearsal.py compare --pin <reviewed-pin> --reference <clean-reference> --output <new-private-directory>. Require five equivalent pairs and three unchanged repair pairs. Record the measurement digest without live dispatch.
- [x] 3.3 Run offline uv run pytest -q with a fresh short private --basetemp, uv run langgraph dev --allow-blocking and pnpm exec openspec validate revalidate-assessment-evidence --strict. Record commands, exit codes, unity_coder compilation and listing, frozen hashes, preservation checks and remaining limitations in openspec/changes/revalidate-assessment-evidence/verification.md.

## Workflow follow-up

- Verify, sync and archive separately when authorized. Resume M10 task 5.1 after the correction, keeping milestone acceptance separate.
