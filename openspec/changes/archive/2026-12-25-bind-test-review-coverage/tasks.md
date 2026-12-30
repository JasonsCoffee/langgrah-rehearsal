# Tasks

## 1. Reproduce and freeze the review boundary

- [x] 1.1 Compare docs/production-contracts.md, docs/boundary-contract.md and openspec/specs/parallel-tdd/spec.md. Record the mutable and pinned paths and initial file inventory in openspec/changes/bind-test-review-coverage/verification.md.
- [x] 1.2 Author tests/test_test_review_coverage.py using a synthetic admitted plan, overlapping mappings and unrelated private material. Run uv run pytest -q tests/test_test_review_coverage.py and observe the missing live obligations in the original prompt. Cover omitted automated assertions, changed pins, missing resolver, rights and replay.
- [x] 1.3 Author tests/test_pinned_test_rejection.py using registered Apply, disposable Git and offline transports. Run uv run pytest -q tests/test_pinned_test_rejection.py and observe the unwanted return to preparation. Cover exhausted cycles, missing files, editable tests, malformed replies, unknown holds and fresh-process recovery.
- [x] 1.4 Before implementation, hash tests/, conftest.py and all added helpers and fixtures from git ls-files --cached --others --exclude-standard. Record the frozen manifest digest and meaningful RED evidence in openspec/changes/bind-test-review-coverage/verification.md. Return test defects to planning.

## 2. Bind coverage and route rejections

- [x] 2.1 Bind the admitted projection and fail closed on missing or stale evidence in src/unity_coder/core/contract_compiler.py, src/unity_coder/delegated_apply.py and src/unity_coder/core/local_executor.py. Run uv run pytest -q tests/test_test_review_coverage.py -k admission and verify denied cases incur no sends.
- [x] 2.2 Pass the authorized subset through src/unity_coder/core/coding_workers.py and bind its identity in src/unity_coder/core/local_executor.py. Run uv run pytest -q tests/test_test_review_coverage.py and verify deterministic scoped prompts, no author cues, no additional calls and all live gates pending.
- [x] 2.3 In src/unity_coder/core/local_executor.py preserve per-unit contract findings and stop immutable rejections before authoring. Run uv run pytest -q tests/test_pinned_test_rejection.py and verify the expected dossier or exhausted-cycle result, unchanged test bytes, no new claims and no replay.
- [x] 2.4 Document host binding, disclosure, editable preparation, recovery and rollback in docs/delegated-apply.md. Compare the guide with docs/boundary-contract.md and verify both new test files pass together before and after any refactor confined to the listed implementation paths.

## 3. Verify integration

- [x] 3.1 Review specification compliance against openspec/changes/bind-test-review-coverage/specs/parallel-tdd/spec.md, then review code quality. Verify every scenario, inspect the diff for scope and recheck the frozen file hashes. Record findings and resolutions in openspec/changes/bind-test-review-coverage/verification.md.
- [x] 3.2 Run uv run pytest -q offline and uv run langgraph dev --allow-blocking. Require a passing suite and a discoverable unity_coder graph. Run pnpm exec openspec validate bind-test-review-coverage --strict and git diff --check. Record fresh commands, outcomes, limitations and acceptance status in openspec/changes/bind-test-review-coverage/verification.md.

## Workflow follow-up

- Keep parent task 4.3 blocked until a separate recovery decision covers the retained transaction, current pins, authority and review budget.
