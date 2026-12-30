# Tasks

## 1. Establish the independent control and freeze

- [x] 1.1 Record HEAD, index, tracked and untracked hashes, frozen test inventory and parent W2 from openspec/changes/rehearse-end-to-end-production/verification.md in openspec/changes/revalidate-repair-measurements/verification.md. Confirm parent progress and ledger digest remain unchanged.
- [x] 1.2 Independently derive tests/fixtures/production_rehearsal/repair-reference.json from tests/worker_context_probe.py and tests/fixtures/worker_context/repair.json. Check original and expected bytes, both prompts and responses, lexical counts, marker, version, repetitions, units and spread against retained measurement a2b98a42 and a fresh offline replay. Record the reviewed digest.
- [x] 1.3 Obtain separate authorization before correcting only measurement setup in tests/test_assessment_evidence.py, tests/test_successor_assessment.py and tests/test_successor_feature_binding.py. Preserve previous hashes and confirm assertions and negative controls remain identical. If denied, return to planning. Run uv run pytest -q on the three listed files and verify the existing controls pass.
- [x] 1.4 Author tests/test_repair_measurements.py covering all six W2 alterations, one-sided mismatch, changed prompt, sample count, swapped sides, invalid scalar types, marker and version drift, positive and negative votes, mutation during callbacks and stable control. Check precise safe diagnostics and unchanged ledger and callback counts.
- [x] 1.5 Run uv run pytest -q tests/test_repair_measurements.py. Record meaningful RED failures for false acceptance and passing genuine controls in openspec/changes/revalidate-repair-measurements/verification.md. Freeze all test and helper hashes including the new reference before production edits. Return test defects to planning.

## 2. Enforce comparison integrity

- [x] 2.1 Validate the approved reference and complete repair envelope at generation and readback in scripts/production_rehearsal.py. Run uv run pytest -q tests/test_repair_measurements.py and confirm altered inputs cannot reach a decision.
- [x] 2.2 Bind the original measurement digest across matrix and owner callbacks in scripts/production_rehearsal.py. Repeat the focused suite to GREEN. Verify a changed measurement never produces acceptance or repeats a vote.
- [x] 2.3 Document reference review, counting rules, privacy, blocked reports and recovery in docs/production-rehearsal.md. Check uv run python -B scripts/production_rehearsal.py pin and verify the documented commands remain usable.
- [x] 2.4 Refactor only scripts/production_rehearsal.py as needed. Run uv run pytest -q tests/test_repair_measurements.py tests/test_context_efficiency.py tests/test_rehearsal_costs.py tests/test_assessment_evidence.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py. Require GREEN and identical frozen hashes.

## 3. Review and integrate

- [x] 3.1 Review all six scenarios in openspec/changes/revalidate-repair-measurements/specs/repair-measurements/spec.md, then review code quality and boundaries. Record findings, verified resolutions and affected reruns in openspec/changes/revalidate-repair-measurements/verification.md.
- [x] 3.2 Run uv run python -B scripts/production_rehearsal.py compare --pin <reviewed-pin> --reference <clean-reference> --output <fresh-private-directory>. Check all five compatibility cases and three repair pairs. Repeat W2 in a new process and require rejection of each altered copy without modifying the genuine report.
- [x] 3.3 Run offline uv run pytest -q with fresh short private --basetemp, uv run langgraph dev --allow-blocking and pnpm exec openspec validate revalidate-repair-measurements --strict. Record results, unity_coder compilation and discovery, preservation checks and limits in openspec/changes/revalidate-repair-measurements/verification.md.

## Workflow follow-up

- Verify, sync and archive separately when authorized. Resume M10 task 5.1 and keep the owner readiness decision separate.
