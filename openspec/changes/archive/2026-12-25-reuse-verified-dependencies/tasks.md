# Tasks

## 1. Reproduce and freeze before implementation

- [x] 1.1 Record the M10 starting state and parent preflight in openspec/changes/reuse-verified-dependencies/verification.md. Confirm the parent task 4.5 remains open and capture HEAD, index, dirty files and offline accounting controls.
- [x] 1.2 Author tests/test_dependency_reuse.py with consecutive plans, identical upstream bytes, separate mappings in one feature and a consumer-only live change. Cover missing, forged, stale, shared and unclassified evidence and unchanged legacy behavior. Verify collection with `uv run pytest --collect-only -q tests/test_dependency_reuse.py`.
- [x] 1.3 Author tests/test_dependency_reuse_apply.py through registered delegated Apply with synthetic providers, fresh review and blocking verification. Cover both passing baselines, changed consumer Red, missing coverage, failed or partial checks, revoked authority, restart before and after persistence, integrated drift, rollback, review findings and lost proof. Assert one writable consumer, zero dependency work or charges and full final gates.
- [x] 1.4 Run `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py`. Record meaningful RED for broad invalidation and unwanted dispatch or stalled review, excluding setup errors. Freeze all cycle tests, helpers and fixtures with SHA-256 in openspec/changes/reuse-verified-dependencies/verification.md. Return defects to planning.

## 2. Prove eligibility and bind current evidence

- [x] 2.1 After freeze extend src/unity_coder/core/production_successors.py to verify trusted lineage, authority, scoped differences and input closure. Run `uv run pytest -q tests/test_dependency_reuse.py tests/test_production_successors.py` and verify selective eligibility and conservative refusal.
- [x] 2.2 Bind the optional proof through src/unity_coder/delegated_apply.py and src/unity_coder/core/local_executor.py. Verify the registered route rejects stale or unsupported scope before worker effects and preserves normal admission with `uv run pytest -q tests/test_delegated_apply.py tests/test_test_review_coverage.py` and the new admission cases.
- [x] 2.3 Document required inputs, refusal reasons and legacy behavior in docs/production-contracts.md. Check the documented synthetic example against tests/test_dependency_reuse.py.

## 3. Execute and recover without dependency writes

- [x] 3.1 Update src/unity_coder/core/tdd.py and src/unity_coder/core/dispatch.py to require fresh mapped passes, independent coverage and freeze before recording reuse. Verify the scoped consumer alone becomes ready even when both old tests pass. Run `uv run pytest -q tests/test_tdd.py tests/test_tdd_integrity.py tests/test_dependency_reuse_apply.py`.
- [x] 3.2 Integrate the recorded exception with src/unity_coder/core/local_executor.py and src/unity_coder/core/executor.py. Verify fresh-process recovery, descendant checks and invalidation in tests/test_dependency_reuse_apply.py. Assert no repeated calls, altered holds, fabricated receipts or authority expansion.
- [x] 3.3 Verify registered execution reaches full-suite checks and independent review over both units, stops for human decisions and routes protected findings back to planning. Run `uv run pytest -q tests/test_dependency_reuse_apply.py tests/test_successor_handoff.py tests/test_successor_recovery.py tests/test_successor_writes.py`. Document the offline replay and stop conditions in docs/production-rehearsal.md.
- [x] 3.4 Confirm GREEN with `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py`. Refactor within production ownership if warranted, repeat the command and compare frozen hashes in openspec/changes/reuse-verified-dependencies/verification.md.

## 4. Review and verify

- [x] 4.1 Review compliance against openspec/changes/reuse-verified-dependencies/specs/production-contracts/spec.md and openspec/changes/reuse-verified-dependencies/specs/parallel-tdd/spec.md. Map each scenario to evidence and resolve blocking gaps.
- [x] 4.2 Then review code quality in src/unity_coder/core/local_executor.py and all touched files for trust boundaries, replay, portability and adapter isolation. Record findings, fixes and rerun results in openspec/changes/reuse-verified-dependencies/verification.md.
- [x] 4.3 Record fresh `uv run pytest -q`, graph discovery with `uv run langgraph dev --allow-blocking`, `pnpm exec openspec validate reuse-verified-dependencies --strict` and `git diff --check` in openspec/changes/reuse-verified-dependencies/verification.md. Include exits, evidence limits, preservation checks and pending M10 gates. Require no live providers or installed engine.

## Workflow follow-up

- Verify, sync and archive separately. Revalidate the private successor, permissions, source pins and shared accounting before resuming the parent rehearsal.
