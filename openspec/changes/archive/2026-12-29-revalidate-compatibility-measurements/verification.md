# Compatibility measurement verification

## Baseline

HEAD a24b9937db4e4bc7a541727f673dc7cf7f6b52ab, index listing SHA-256 bfeb7787eeb6c5521bf9892642afb78e9e35e2ff3b2aebd369c8f7058423c139. Private cw3-start.json records 1119 tracked and untracked file hashes, manifest SHA-256 cd5203651cfd71b3dbe49e414df185f27087c4581aee701b87bf39c018b6af3d. Ledger SHA-256 c8bd4d4075ba55c411baa92d333da91a60ea9c72003b35de6d3868d2d4511961. All 239 existing frozen files matched d246eaeb7e050a1dde6515334949a2047c789b301698d4f0dba356e9c06b2d44. Python -B verified protocol inputs, clean-reference identity d7a76f59ff0a8a84d456b3339efc1c82d923c9fd and repair reference 0d268ba6866c7063f7c4579209c36228b1b5921adc145b1f73116d97bad59ef6.

Parent task 5.1 W3. All five generation controls refused float calls. Each altered copy reached one simulated vote on readback. Python container equality also admits boolean substitutions in zero and one counts. Parent remains 23/27.

## RED and freeze

uv run pytest -q tests/test_compatibility_measurements.py --tb=short --basetemp ../cw3red exited 1. 46 failed and 48 passed. The 44 missed rejections cover all five cases, either side and both sides together, nested counts and summary type substitutions. Two missing sections raised KeyError. Generation, genuine approvals, refusals and callback drift controls passed. Hypothesis confirmed by the difference between encoded generation checks and container equality on readback.

Frozen before operator edits. The private sorted SHA-256 manifest cw3freeze.json covers all 240 test files, fixtures and helpers including conftest.py. Manifest SHA-256 2b7045e3f51edaaa9673e897b03ae5fa266674a2d75c5e1b4cbd7ab3df7f271c. The previous 239 entries are identical to the baseline. Only tests/test_compatibility_measurements.py was added, SHA-256 30f5d74fdc3a64ef56b6dc08fe5fd12414ade037ad814981c652b0316c45c633.

## GREEN

uv run pytest -q tests/test_compatibility_measurements.py --tb=short --basetemp ../cw3green exited 0. Canonical encoding distinguishes booleans, integers and floats in the complete comparison. A missing section fails validation. Both routes reject altered inputs before voting and block decision drift without repeating a vote.

uv run python -B scripts/production_rehearsal.py pin exited 0. Independently enumerated source and lockfile hashes plus HEAD matched 51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557.

## Integration

uv run pytest -q tests/test_compatibility_measurements.py tests/test_rehearsal_costs.py tests/test_assessment_evidence.py tests/test_repair_measurements.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py --basetemp ../cw3focus --tb=short exited 0. All frozen hashes matched. The existing encoder handles comparison in one place, so no further refactoring was necessary.

## Inline self-review

Specification compliance. All three requirements and six scenarios are covered by the 94 new passing checks within the 210 passing focused checks.

- Equivalent numbers and incomplete cases. test_float_calls, test_generation_rejects_float_calls, test_invalid_field and test_incomplete_comparison cover either side, both sides, each simulated workload, altered arrays and missing evidence. Readback now rejects the same substitutions as generation.
- Unsupported sampling and misrepresented scope. The entire comparison includes the summary, exact count types, null variation, limitations and units. Missing evidence now takes the same safe rejection path.
- Genuine reordered reports and changes during review. test_reordered_report and test_type_change_during_review exercise both routes. Only key order is immaterial. Type drift invalidates a decision without a second callback.

Quality and boundaries. scripts/production_rehearsal.py:266–267 compares the trusted output to the submitted section with the same encoder used by the generator. No normalization, alternate protocol, payload disclosure, core changes or new dependencies. Existing matrix, measurement, repair and ledger checks stay in force. No outstanding review finding in scope. Strict delta validation passed. An initial sandboxed pin attempt failed to persist the uv cache. The successful rerun above used the M10 environment.

## Fresh comparison

uv run python -B scripts/production_rehearsal.py compare --pin 51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557 --reference ../ref10 --output ../cw3cmp exited 0. Measurement digest 3b07f2b85260f974dcc7e9df5c92a2264489a1c3001d50b13061e21bb9076803. Canonical equality with measurement 05b4e006 after replacing only the previous source pin. All five simulated pairs, including interrupted holds, and all three deterministic repair pairs reproduced.

Fresh Python -B W3 probe exited 0. The synthetic successor assessment with 122 rows allowed one simulated positive vote on the genuine control. Each candidate with float calls (including 1090.0 held input in the interrupted case) failed generation and assessment. Clean calls true or 2, repairs false, confirmed input 66.0, and sample counts true, 1.0 or 2 also failed assessment. All 12 altered copies produced zero votes. The original in-memory and on-disk digests remained unchanged.

## Final integration

- uv run pytest -q --basetemp ../cw3full --tb=short exited 1. 1827 passed, one PermissionError at src/unity_coder/core/storage.py:21 while flushing the guard in test_admission_race_under_one_grant.
- uv run pytest -q tests/test_authority_dispatch.py::test_admission_race_under_one_grant --basetemp ../cw3race --tb=short passed (one test). A subsequent private timing diagnostic timed out waiting for acquisition while the other thread held the guard. A separate probe synchronized two first flushes over 20 fresh disposable files without reproducing the permission error. Cause unconfirmed. Guard code and existing test unchanged.
- uv run pytest -q --basetemp ../cw3retry --tb=short exited 0. All 1828 passed in 2318.31s with the same frozen suite and source. Retain the initial Windows failure as an intermittent observation.
- uv run langgraph dev --allow-blocking --no-browser --port 20789 listed unity_coder and returned its compiled 13-node graph. Discovery probe exited 0 and stopped the temporary server.
- pnpm exec openspec validate revalidate-compatibility-measurements --strict exited 0.

All six W3 scenarios met. HEAD, index, 240 frozen files, source pin and usage ledger matched. Only the operator, operator guide, new suite, task list and this log changed. No live provider use, authority changes or delivery. No claim of owner readiness or M10 completion.

## OpenSpec Verify — 2026-12-29

Completeness passed. All five artifacts, ten tasks, three requirements and six scenarios accounted for. Correctness passed. scripts/production_rehearsal.py:266–267 validates both sides and the full summary by canonical encoded value. Lines 240–246 and 294–309 protect the report through review. tests/test_compatibility_measurements.py:27–78 covers type, structure, summary and missing evidence. Lines 81–118 cover key order, vote drift and independent generation. Coherence passed. The operator reuses the framework encoder without altering the protocol, core or authority.

Fresh rerun of the six integration suites above with --basetemp ../cw3verify passed 210/210 (exit 0). Strict change validation passed. Source, frozen inventory and ledger matched Apply. The 1828-test rerun and graph discovery are Apply evidence. The earlier intermittent Windows guard failure remains unexplained outside W3. No critical issues, warnings or suggestions for this correction. M10 readiness remains separate.
