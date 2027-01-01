# Tasks

Use fresh private scratch for every attempt. Below, the evidence record is `openspec/changes/synchronize-cancellation-readiness/verification.md`. Keep raw logs external. Each group depends on the prior group.

## 1. Establish the defect and freeze the acceptance checks

- [x] 1.1 Record HEAD, index, pending files, the original three IDs, inventory and runner pins in the evidence record. Compare `tests/test_production_observation_cancel.py` with dfc81ee and verify the RETURN-6 and RETURN-7 timing distinctions against the design.
- [x] 1.2 Obtain explicit owner approval for the frozen observation fixture exception, reviewed limits and inventory transition. Record allowed files and unchanged assertions before editing. Stop if the scope differs.
- [x] 1.3 As test author, add `tests/test_cancellation_readiness.py` with controlled delayed preparation and staggered arrivals. Demonstrate RED on the unchanged fixture with `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py -k delayed`. Require the missed readiness failure before cancellation and retain the trace. Import or setup failure is insufficient.
- [x] 1.4 Add controls in `tests/test_cancellation_readiness.py` for duplicate, missing, foreign and wrong-stage arrivals, premature completion, raised errors, stalled cleanup and drift. Specify expected diagnostics, release and termination using short injected bounds. Record independent acceptance hashes and check readback.
- [x] 1.5 Have the test owner wire the approved coordination interface in `tests/test_production_observation_cancel.py` and freeze the successor test files before helper implementation. Verify all original IDs and behavioral assertions against the prior version, including heartbeat and the real two-party barrier in `tests/test_local_executor.py`. Route defects back to planning.

## 2. Implement test-only coordination and verify the successor freeze

- [x] 2.1 Implement the readiness and release protocol in `tests/cancellation_readiness.py`. Run `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py -k "delayed or arrival"`. Require two distinct green callbacks before cancellation and single verifier readiness. Reject invalid arrivals.
- [x] 2.2 Complete deadline handling, diagnostic capture and owned process supervision in `tests/cancellation_readiness.py`. Run `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py`. Require GREEN, original exceptions, bounded hang failure in negative controls and no surviving child. Recheck frozen bytes.
- [x] 2.3 Pin reviewed helper and test bytes in `scripts/framework_test_inventory.json` and update only the corresponding MANIFEST digest in `scripts/run_framework_tests.py`. Compare the manifest diff with its predecessor. Preserve original module ID hashes and cost policy. Verify stale and tampered copies fail and intact inputs pass.
- [x] 2.4 Document supervision, freeze transition and focused commands in `docs/framework-test-execution.md`. Check the commands against the focused cases and confirm the separate Asus budget is unchanged. Refactor only within approved ownership and repeat focused checks after any change.

## 3. Review and collect independent focused evidence

- [x] 3.1 Review compliance against `openspec/changes/synchronize-cancellation-readiness/specs/framework-test-execution/spec.md` first. Map every scenario to evidence. Use `uv run --offline --no-sync pytest --collect-only -q` to compare the 1,873 prior IDs plus new cases and confirm exclusive scheduling without launching the suite.
- [x] 3.2 Review code quality in `tests/cancellation_readiness.py` and the approved fixture diff for races, exception masking, Windows path limits, child leaks and false passes. Record findings and verify no production or unrelated deadline changes.
- [x] 3.3 After review, prepare a portable focused check for OptiPlex with exact byte pins. On Asus and OptiPlex run `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py tests/test_framework_test_execution.py tests/test_framework_test_budget.py` without Unity, network dependencies or retries. Require independent passing results and preserved negative-control traces. Keep this task open if either host lacks evidence.
- [x] 3.4 Complete the evidence record with fresh outcomes, exit codes, limitations and preservation checks. Run `pnpm exec openspec validate synchronize-cancellation-readiness --strict`, `pnpm exec openspec validate --all --strict` and `git diff --check`. Inspect untracked files and require no unrelated changes.

## Workflow follow-up

- Request Verify, sync and archive separately. Do not start fresh serial or optimized suites, hardening probes, qualification section 4, candidate promotion or delivery from this change.
