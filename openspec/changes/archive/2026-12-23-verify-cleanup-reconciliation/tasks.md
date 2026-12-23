# Tasks

## 1. Establish the coverage gap

- [x] 1.1 Record HEAD, index, pending file hashes and W1 from openspec/changes/archive/2026-12-23-integrate-production-retention/verify-report.md in openspec/changes/verify-cleanup-reconciliation/verification.md. Verify all prior test digests against openspec/changes/archive/2026-12-23-integrate-production-retention/test-freeze.json and run uv sync --frozen offline.
- [x] 1.2 Run uv run pytest -q tests/test_retention_cleanup.py. Trace calls to Store.reconcile in src/unity_coder/production_retention.py during the baseline using a temporary Python profile hook without replacing behavior. Record the passing hold check and failing coverage expectation of at least one reconciliation call in openspec/changes/verify-cleanup-reconciliation/verification.md. Distinguish this coverage RED from a runtime defect.

## 2. Author and freeze the regression

- [x] 2.1 Create tests/test_cleanup_reconciliation.py using the existing host helper in tests/test_production_retention.py. Run uv run pytest -q tests/test_cleanup_reconciliation.py -k receipt. Verify interruption, denied reconciliation, authorized completion, reopened receipt and exact replay without further removal, mutation or duplicate credit.
- [x] 2.2 Add a separate missing-survivor case in tests/test_cleanup_reconciliation.py. Run uv run pytest -q tests/test_cleanup_reconciliation.py -k missing. Verify unexplained absence blocks reconciliation and replay across restart without a completed receipt or additional credit. Compare displaced bytes.
- [x] 2.3 Review fixture isolation and finalize test-only refactoring in tests/test_cleanup_reconciliation.py. Record actual first results and reruns in openspec/changes/verify-cleanup-reconciliation/verification.md. Compare original hashes and freeze conftest.py and all files under tests/ in openspec/changes/verify-cleanup-reconciliation/test-freeze.json. Recompute every digest. Stop for planning if a production fix or frozen test edit is needed.
- [x] 2.4 Run uv run pytest -q tests/test_retention_cleanup.py tests/test_cleanup_reconciliation.py with the same observation hook. Require passing tests and observed Store.reconcile calls for both branches. Record GREEN in openspec/changes/verify-cleanup-reconciliation/verification.md. Do not modify production code.

## 3. Verify integration

- [x] 3.1 Map assertions to the interrupted cleanup scenario in openspec/specs/production-retention/spec.md and the authority boundaries in docs/production-retention.md. Then review test quality in tests/test_cleanup_reconciliation.py for real guards, durable storage and scoped interruption. Record both reviews in openspec/changes/verify-cleanup-reconciliation/verification.md.
- [x] 3.2 Run uv run pytest -q offline without Unity and uv run langgraph dev --allow-blocking on an isolated port. Confirm unity_coder discovery and stop only the listener started here. Record results in openspec/changes/verify-cleanup-reconciliation/verification.md.
- [x] 3.3 Run pnpm exec openspec validate verify-cleanup-reconciliation --strict and git diff --check. Recheck both test manifests, HEAD, index and prior pending hashes. Document exits, W1 evidence and remaining M08 work in openspec/changes/verify-cleanup-reconciliation/verification.md.

## Workflow follow-up

- Request OpenSpec Verify and archive separately. No specification sync is needed for this test-only change.
