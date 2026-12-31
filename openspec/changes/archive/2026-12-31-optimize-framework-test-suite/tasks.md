# Tasks

## 1. Establish the reference and freeze the checks

- [x] 1.1 Record checkout, index, pending files and candidate digests in openspec/changes/optimize-framework-test-suite/verification.md. Verify 8a2a07f, conftest.py, pyproject.toml, uv.lock and all original tests against the retained manifest. Keep qualification records untouched.
- [x] 1.2 Profile a clean provisioned Asus reference with uv run --offline --no-sync pytest -q -vv --durations=0 and fresh short scratch. Match all 1,848 IDs, log phase and subprocess costs, rank hotspots and estimate the serial floor in openspec/changes/optimize-framework-test-suite/verification.md.
- [x] 1.3 Author tests/test_framework_test_execution.py for exact ID and input drift, added cases, filtered runs, duplicate or missing phases, skips, prior results, worker isolation, scheduling, interruption, cleanup and the strict two-run timing boundary. Use disposable miniature suites and deterministic clocks.
- [x] 1.4 Run uv run --offline --no-sync pytest -q tests/test_framework_test_execution.py. Demonstrate that a naive successful exit accepts incomplete evidence and observe meaningful RED for missing safeguards. Record the failure and freeze all tests and inputs in openspec/changes/optimize-framework-test-suite/verification.md before implementation. Return fixture defects to planning.

## 2. Build the complete execution path

- [x] 2.1 Implement inventory and outcome reconciliation in scripts/run_framework_tests.py. Run the frozen tests in tests/test_framework_test_execution.py for inventory and drift. Verify unchanged originals plus newly discovered cases and reject same-count substitutions.
- [x] 2.2 Add private per-phase evidence and fresh-process review to scripts/run_framework_tests.py. Exercise the interruption cases in tests/test_framework_test_execution.py. Verify the original traceback survives worker loss and incomplete work exits unsuccessfully.
- [x] 2.3 Implement exclusive groups and bounded independent workers in scripts/run_framework_tests.py. Run the frozen isolation tests with reordered groups. Confirm fresh writable resources, no orphan processes and exclusive scheduling of tests/test_production_observation_cancel.py and tests/test_authority_dispatch.py.
- [x] 2.4 Compare one, two and four workers on representative modules including tests/test_review_rollback.py and tests/test_final_review.py. Reduce measured overhead in scripts/run_framework_tests.py, record the selected limit and stop if further savings require changing frozen checks.
- [x] 2.5 Implement elapsed-time and repeat checks in scripts/run_framework_tests.py. Run uv run --offline --no-sync pytest -q tests/test_framework_test_execution.py to GREEN. Reject exactly 900 seconds and one slow run hidden by averaging. Refactor only owned tooling and repeat GREEN.
- [x] 2.6 Document the opt-in command, environment, evidence review, limitations and serial fallback in QUICKSTART.md and docs/framework-test-execution.md. Exercise the documented commands on a disposable fixture.

## 3. Verify the full candidate

- [x] 3.1 Check compliance against openspec/changes/optimize-framework-test-suite/specs/framework-test-execution/spec.md. Then review scripts/run_framework_tests.py for correctness, isolation, portability and maintainability. Resolve findings before pinning final bytes.
- [x] 3.2 Run the unfiltered uv run --offline --no-sync pytest -q -vv serial reference on the final pinned content. Match the original inventory and all additions. Record warnings, exit, source hashes and timing in openspec/changes/optimize-framework-test-suite/verification.md.
- [x] 3.2a Freeze additive boundary tests in tests/test_framework_test_budget.py after observing RED. Update scripts/run_framework_tests.py and docs/framework-test-execution.md for the owner-approved 20-minute inclusive limit. Verify both policies, then repeat review and the full serial reference at the revised pin.
- [x] 3.3 On Asus run uv run --offline --no-sync python scripts/run_framework_tests.py twice consecutively with identical pinned configuration and new scratch. Independently time each full process tree through cleanup. Reopen both reports, compare every phase and ID with the serial reference and require each elapsed time at or below 1,200 seconds. Preserve failed attempts.
- [x] 3.4 Verify graph discovery per QUICKSTART.md with uv run langgraph dev --allow-blocking --no-browser and local assistants search. Confirm unity_coder and stop only the launched server. Run strict OpenSpec change and repository validation and git diff --check. Recheck preservation and record fresh results and limits in openspec/changes/optimize-framework-test-suite/verification.md.

## Workflow follow-up

- Request separate Verify, sync and archive after successful Apply. Leave M11.3 qualification and promotion decisions separate.
