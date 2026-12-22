# Tasks

## 1. Reproduce W1 and freeze acceptance tests

- [x] 1.1 Record HEAD, logical indexes and pending file hashes across worktrees in private storage. Compare existing ledger tests and fixture with openspec/changes/archive/2026-12-21-reconcile-execution-ledger/verification.md. Protect all existing edits and record baseline results in openspec/changes/bind-direct-reservations/verification.md.
- [x] 1.2 Add tests/test_ledger_binding.py covering omitted and empty bindings, exact replay, distinct runs and operations, final Judge scope, explicit identifiers, model digest preservation and malformed input. Assert invalid requests change neither ledger bytes nor protected capacity.
- [x] 1.3 In tests/test_ledger_binding.py reproduce W1 with 20/5 reserved, two leased fresh-process recoveries, read-only lookup, successor revision and duplicate authorized 5/1 settlement. Assert one charge, zero sends, denial without authorization and blocking on conflict in separate cases.
- [x] 1.4 In tests/test_ledger_binding.py exercise copied synthetic historical records with missing and empty bindings. Assert diagnostic lookup, retained holds, blocked dispatch and no backfill. Confirm unshared callers keep their existing behavior.
- [x] 1.5 Run uv run pytest -q tests/test_ledger_binding.py --tb=short offline. Observe RED on the persisted empty binding independently of missing API failures. Record SHA-256 of all new test inputs and failure evidence in openspec/changes/bind-direct-reservations/verification.md before production edits. Return test defects to planning.

## 2. Bind direct reservations and support owner lookup

- [x] 2.1 Implement shared admission validation and deterministic identity in src/unity_coder/core/budget.py using src/unity_coder/core/execution_ledger.py helpers. Run uv run pytest -q tests/test_ledger_binding.py tests/test_ledger_admission.py and require admission and replay cases to pass. Track lookup cases for 2.2.
- [x] 2.2 Add guarded request_binding lookup in src/unity_coder/core/budget.py and handle historical evidence gaps in src/unity_coder/core/execution_ledger.py and its callers. Run uv run pytest -q tests/test_ledger_binding.py tests/test_ledger_restart.py tests/test_ledger_settlement.py tests/test_model_calls.py tests/test_authority_dispatch.py to GREEN. Confirm original receipt matching and owner checks remain mandatory.
- [x] 2.3 Document direct binding lookup and owner proof in docs/delegated-apply.md and historical hold handling in docs/storage-compatibility.md. Compare examples with tests/test_ledger_binding.py. After implementation-only refactoring repeat both groups to GREEN and recheck frozen hashes.

## 3. Review and verify

- [x] 3.1 Map all seven scenarios in openspec/changes/bind-direct-reservations/specs/execution-ledger/spec.md to observed balances, denied effects and replay results. Record compliance findings in openspec/changes/bind-direct-reservations/verification.md.
- [x] 3.2 Review src/unity_coder/core/budget.py and src/unity_coder/core/execution_ledger.py for lock ordering, scope isolation, stale revisions and evidence leakage. Resolve findings within scope and rerun affected frozen cases.
- [x] 3.3 Run uv sync --frozen, uv run pytest -q offline without Unity, uv run langgraph dev --allow-blocking, pnpm exec openspec validate bind-direct-reservations --strict and git diff --check. Require passing tests, unity_coder discovery and clean validation. Record fresh evidence, W1 disposition, unchanged unrelated worktrees and remaining M03 scope in openspec/changes/bind-direct-reservations/verification.md.
