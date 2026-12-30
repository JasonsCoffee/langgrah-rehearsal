# Tasks

## 1. Reproduce and freeze

- [x] 1.1 Snapshot HEAD, index, tracked and untracked hashes. Record the scope and baseline in openspec/changes/validate-reuse-references/verification.md. Keep the parent task and live ledger untouched.
- [x] 1.2 Author tests/test_reuse_references.py using two real compiler snapshots and public compatibility. Cover presentation alone, profile alone, both and neither. Expect a pending read-only consumer with fresh verification and an exact authorized comparison.
- [x] 1.3 In tests/test_reuse_references.py reject aliases, missing or extra fields, bad hashes, path swaps, environment drift and inconsistent plan and contract pins. Exercise changed on-disk content at admission, stale authority, changed obligations and unaffected upstream and ordinary paths. Ensure failures reach their intended checks.
- [x] 1.4 Run `uv run pytest -q tests/test_reuse_references.py` offline. Record meaningful RED for all three approved changes in openspec/changes/validate-reuse-references/verification.md. Freeze all cycle test and fixture hashes before production edits. Return fixture defects to planning.

## 2. Correct downstream validation

- [x] 2.1 In src/unity_coder/core/production_successors.py implement the scoped structural and binding checks in design.md. Preserve independent authorization and existing verification. Repeat 1.4 for GREEN.
- [x] 2.2 Refactor only within src/unity_coder/core/production_successors.py as needed. Run `uv run pytest -q tests/test_reuse_references.py tests/test_post_review_consumer.py tests/test_post_review_apply.py tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py tests/test_revision_authority.py`. Expect all passing with unchanged frozen hashes.
- [x] 2.3 Document the downstream exception, host attribution responsibilities and blocked cases in docs/production-contracts.md. Confirm the documented focused test command passes offline.

## 3. Review and verify

- [x] 3.1 Review compliance against openspec/changes/validate-reuse-references/specs/production-contracts/spec.md. Map every scenario to results in openspec/changes/validate-reuse-references/verification.md.
- [x] 3.2 Then review src/unity_coder/core/production_successors.py and tests/test_reuse_references.py for false positives, overbroad exceptions and ownership. Record findings and resolve blockers within scope.
- [x] 3.3 Run `uv run pytest -q` offline without Unity and `uv run langgraph dev --allow-blocking` for graph discovery. Confirm passing suite and listed graph. Run `pnpm exec openspec validate validate-reuse-references --strict` and `git diff --check`.
- [x] 3.4 Record fresh results, freeze comparison, preserved prior edits and accounting, and remaining live limits in openspec/changes/validate-reuse-references/verification.md. Leave task 4.6 pending in openspec/changes/rehearse-end-to-end-production/tasks.md.
