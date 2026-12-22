# Tasks

## 1. Establish the baseline and freeze tests

- [x] 1.1 Capture git worktree list --porcelain, git rev-parse HEAD, git ls-files -s and git status --porcelain -uall with private pending file hashes. Record the M04 starting state in openspec/changes/honor-pinned-repair-targets/verification.md. Confirm the archived scope-worker-context changes are present.
- [x] 1.2 Run uv sync --frozen and uv run pytest -q tests/test_scoped_context.py tests/test_compact_edits.py tests/test_context_efficiency.py. Require all existing controls to pass offline before adding cases.
- [x] 1.3 Author selection and transport cases in tests/test_pinned_repair_targets.py using tests/worker_context_probe.py. Inspect actual serialized text, source and excerpt hashes, CRLF, BOM, independent rules pins, unrelated markers, signature restrictions and adapter aliases. Include exact-fit, overflow, stale, missing and revoked cases with zero denied dispatches.
- [x] 1.4 Add edit and replay cases in tests/test_pinned_repair_targets.py with disposable Git fixtures from tests/test_local_executor.py. Require byte-equivalent method repair, whole-batch refusal for an outside edit, one request and charge across restart, and no writes on altered target, changed rules, missing or conflicting records or revoked access.
- [x] 1.5 Run uv run pytest -q tests/test_pinned_repair_targets.py --tb=short. Confirm collection and meaningful RED on the valid mandatory target through the current worker. Record failures and SHA-256 hashes of the new tests and reused fixtures in openspec/changes/honor-pinned-repair-targets/verification.md. Freeze before implementation. Return test or contract defects to planning.

## 2. Supply required text and preserve method boundaries

- [x] 2.1 After freeze, update src/unity_coder/core/worker_context.py to distinguish the canonical mandatory target from optional expansion and conflicting aliases. Run uv run pytest -q tests/test_pinned_repair_targets.py -k selection. Require valid whole text and unchanged method offsets.
- [x] 2.2 Check src/unity_coder/core/coding_workers.py and src/unity_coder/core/prompt_context.py against the new cases, changing only necessary production paths. Run uv run pytest -q tests/test_pinned_repair_targets.py -k "transport or edit". Assert full framing cost, no sibling transmission, no outside writes and no fallback.
- [x] 2.3 Clarify the required target exception in docs/worker-context.md. Compare the guidance to the tested ordinary excerpt, mandatory target and refused overflow cases. Verify unpinned controls with uv run pytest -q tests/test_scoped_context.py tests/test_context_efficiency.py.

## 3. Recover the exact completed operation

- [x] 3.1 Revalidate required pins in src/unity_coder/core/local_executor.py using existing src/unity_coder/core/effects.py identities. Run uv run pytest -q tests/test_pinned_repair_targets.py -k replay. Require one authorized call and unchanged totals after recovery, with no fresh dispatch or overwrite on drift.
- [x] 3.2 Document the original snapshot, current permissions and matching integration records in docs/worker-context.md. Check the recovery steps against the positive and denied replay cases.
- [x] 3.3 Run uv run pytest -q tests/test_pinned_repair_targets.py tests/test_compact_edits.py tests/test_production_effect_recovery.py tests/test_resume_effects.py. Record GREEN, refactor only within production ownership, repeat and verify every frozen hash.

## 4. Review and verify integration

- [x] 4.1 Map all seven scenarios in openspec/changes/honor-pinned-repair-targets/specs/worker-context/spec.md to tests and implementation in openspec/changes/honor-pinned-repair-targets/verification.md. Check D2, D3 and J3 including unchanged ordinary repair measurements.
- [x] 4.2 After compliance review, inspect src/unity_coder/core/worker_context.py, src/unity_coder/core/coding_workers.py and src/unity_coder/core/local_executor.py for path handling, byte fidelity, authority, cost and replay. Record findings, resolve blocking defects and rerun affected frozen tests.
- [x] 4.3 Run uv sync --frozen, uv run pytest -q offline without credentials or Unity, uv run langgraph dev --allow-blocking, pnpm exec openspec validate honor-pinned-repair-targets --strict and git diff --check. Require passing tests, unity_coder discovery and clean validation.
- [x] 4.4 Finish openspec/changes/honor-pinned-repair-targets/verification.md with fresh commands, exits, hashes, limitations and the archived warning reproduction after correction. Compare the worktree inventory and confirm preservation of unrelated pending changes. Leave publication and invalidation for publish-production-artifacts.
