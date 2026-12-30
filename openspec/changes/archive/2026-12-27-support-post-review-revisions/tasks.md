# Tasks

## 1. Reproduce and freeze offline

- [x] 1.1 Snapshot HEAD, index, dirty and untracked file hashes across existing worktrees and record the preflight in openspec/changes/support-post-review-revisions/verification.md. Use isolated synthetic state only and verify no live dispatch or ledger writes.
- [x] 1.2 Author tests/test_post_review_cycles.py for a third-to-fourth lineage, deterministic compile, publish, admission, restart and Verify. Include default three, missing, forged, revoked, expired and mismatched grants, skipped versions and cycle five. Map each refusal to the expected unchanged state.
- [x] 1.3 Author tests/test_post_review_consumer.py for both dependency directions, reviewed locale-only expected values, baseline failures, attribution, scheduling, fresh integrated proof, rollback and stale or weakened checks. Assert zero consumer effects and no implicit authority.
- [x] 1.4 Author tests/test_post_review_capacity.py with real temporary files for settled final rework, all charged totals, exact approvals, conflicting or incomplete evidence, unresolved exposure, competing operations, interrupted publication, two fresh reopens and old-run denial. Assert conservation at every accounting level.
- [x] 1.5 Author tests/test_post_review_apply.py for registered delegated Apply through a synthetic fourth contract. Assert two producer calls, three Judge calls including protected final, no consumer calls, fresh full suite, both human gates and exact target Verify. Include restart and refusal before dispatch.
- [x] 1.6 Run uv run --frozen pytest -q tests/test_post_review_*.py using explicit file names where the shell lacks glob expansion. Capture meaningful RED for each blocker, review coverage and freeze all test and fixture hashes in openspec/changes/support-post-review-revisions/verification.md before implementation. Return test defects to planning.

## 2. Bound the successor cycle

- [x] 2.1 After freeze, append the proposed narrow superseding decision to docs/decisions.md and document limits in docs/loop-control.md. Review against D-15, D-20 and D-29 and confirm previous entries unchanged.
- [x] 2.2 Bind trusted policy through src/unity_coder/core/contract_compiler.py, src/unity_coder/core/contracts.py and src/unity_coder/core/budget.py. Run uv run --frozen pytest -q tests/test_post_review_cycles.py tests/test_contract_compiler.py and check compile and admission cases pass.
- [x] 2.3 Check reopen and Verify paths in src/unity_coder/cli.py and src/unity_coder/delivery_planning.py. Propagate validated bounds where required and document replay in docs/boundary-contract.md. Require all tests/test_post_review_cycles.py cases green with defaults unchanged.

## 3. Preserve the downstream consumer

- [x] 3.1 Extend src/unity_coder/core/production_successors.py with distinct producer-change attribution. Run uv run --frozen pytest -q tests/test_post_review_consumer.py tests/test_dependency_reuse.py and verify planner cases and prior upstream behavior.
- [x] 3.2 Implement provisional scheduling and integrated proof in src/unity_coder/core/dependency_reuse.py, src/unity_coder/core/tdd.py and src/unity_coder/core/local_executor.py. Require uv run --frozen pytest -q tests/test_post_review_consumer.py tests/test_dependency_reuse_apply.py to pass including restart, invalidation and protected findings.
- [x] 3.3 Document the two verification orders and stopping conditions in docs/production-rehearsal.md. Check that baseline failure alone cannot authorize coding or satisfy the consumer.

## 4. Reconcile a settled review

- [x] 4.1 Add authenticated evidence resolution and a distinct preview in src/unity_coder/core/execution_ledger.py and src/unity_coder/core/budget.py. Check tests/test_post_review_capacity.py preview cases yield 13 charged of 18, two coder and three Judge calls left, one protected and unchanged token ceilings.
- [x] 4.2 Implement locked publication, replay and recovery in src/unity_coder/core/execution_ledger.py. Require uv run --frozen pytest -q tests/test_post_review_capacity.py tests/test_successor_capacity.py tests/test_successor_capacity_restart.py to pass with preserved history, no double spend and no stale dispatch.
- [x] 4.3 Update docs/production-rehearsal.md with eligibility, exact approval, balances and rollback. Verify ordinary converted-final refusal remains documented outside the new exception.

## 5. Integrate and review

- [x] 5.1 Exercise the registered boundary in src/unity_coder/delegated_apply.py and src/unity_coder/core/local_executor.py with uv run --frozen pytest -q tests/test_post_review_apply.py. Confirm GREEN through fresh acceptance and Verify entirely offline. Refactor only within affected modules and rerun all frozen cases.
- [x] 5.2 Review all scenarios under openspec/changes/support-post-review-revisions/specs/ against test evidence, then separately review code quality, adapter isolation, recovery and authority. Record findings and resolutions in openspec/changes/support-post-review-revisions/verification.md.
- [x] 5.3 Run uv run --frozen pytest -q, confirm unity_coder is listed with uv run --frozen langgraph dev --allow-blocking and run pnpm exec openspec validate support-post-review-revisions --strict. Record fresh results, frozen hashes, preservation checks and remaining live M10 limits in openspec/changes/support-post-review-revisions/verification.md. Leave the parent rehearsal open.
