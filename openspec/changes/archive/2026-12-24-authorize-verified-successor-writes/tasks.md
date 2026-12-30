# Tasks

## 1. Preserve the paused run and freeze independent controls

- [x] 1.1 Snapshot HEAD, index and changed files in openspec/changes/authorize-verified-successor-writes/verification.md. Confirm the original openspec/changes/rehearse-end-to-end-production/tasks.md remains at 16/27 and record the held task and available allowance.
- [x] 1.2 In tests/test_successor_writes.py build independent disposable Git fixtures using the real scheduler, execution host and authority. Run uv run pytest -q tests/test_successor_writes.py and observe the original write succeed, the permitted successor fail and an edited policy remain rejected.
- [x] 1.3 In tests/test_successor_handoff.py exercise delegated Apply with a verified producer, dependent writer and nonempty refactor. Include stale dependency, unrelated intermediate commit, sibling race, path alias, frozen change, wrong branch and actor. Run uv run pytest -q tests/test_successor_handoff.py and record behavioral RED and send counters.
- [x] 1.4 In tests/test_successor_recovery.py cover expiration, revocation, allowance exhaustion, changed proof, missing evidence, interruption before and after effects and legacy reopening. Verify controls with uv run pytest -q tests/test_successor_recovery.py and identify expected failures.
- [x] 1.5 Freeze conftest.py and all tracked and untracked test files under tests/ before implementation. Independently compare path and byte hashes in openspec/changes/authorize-verified-successor-writes/verification.md. Return test or contract defects to planning.

## 2. Bind authority to the verified base

- [x] 2.1 Add opt-in successor scope and durable identity checks in src/unity_coder/core/authority.py. Verify ordinary grants stay exact, original limits remain cumulative and old policies reopen using uv run pytest -q tests/test_successor_writes.py -k authority tests/test_production_authority.py.
- [x] 2.2 Reconstruct the base, producer outputs and verified checks from src/unity_coder/core/effects.py and src/unity_coder/core/workspaces.py using src/unity_coder/core/successor_writes.py. Run uv run pytest -q tests/test_successor_writes.py -k lineage and verify negative controls reject unproven history.
- [x] 2.3 Guard single and batch effects in src/unity_coder/core/execution_host.py under the bound proof. Run uv run pytest -q tests/test_successor_writes.py tests/test_workspaces.py to GREEN and verify denied files are unchanged.
- [x] 2.4 Document enrollment, proof inputs and refusal reasons in docs/delegated-apply.md. Check that every documented scope field maps to an exercised authority control in tests/test_successor_writes.py.

## 3. Connect scheduling, spending and recovery

- [x] 3.1 Bind the coordinator snapshot and proof before worker invocation in src/unity_coder/core/local_executor.py and recheck before reservation and send in src/unity_coder/core/model_calls.py. Verify no new cost for stale work using uv run pytest -q tests/test_successor_handoff.py tests/test_authority_dispatch.py.
- [x] 3.2 Revalidate sibling compatibility and operation identity before integration in src/unity_coder/core/local_executor.py and src/unity_coder/core/effects.py. Confirm the full staged handoff and nonempty refactor pass with uv run pytest -q tests/test_successor_handoff.py tests/test_scheduled_execution.py.
- [x] 3.3 Reopen the original operation under live authority in src/unity_coder/core/successor_writes.py and src/unity_coder/core/local_executor.py. Run uv run pytest -q tests/test_successor_recovery.py tests/test_ledger_restart.py tests/test_resume_authority.py. Prove one debit, retained holds and no repeated write or integration.
- [x] 3.4 Document compatibility, rollback and resume checks in docs/storage-compatibility.md and docs/delegated-apply.md. Verify I1–I3 against the legacy and interrupted fixtures in tests/test_successor_recovery.py.
- [x] 3.5 Refactor owned implementation only after GREEN. Run uv run pytest -q tests/test_successor_writes.py tests/test_successor_handoff.py tests/test_successor_recovery.py and compare all frozen hashes against openspec/changes/authorize-verified-successor-writes/verification.md.

## 4. Verify the correction independently of live production

- [x] 4.1 Review compliance with openspec/changes/authorize-verified-successor-writes/specs/production-authority/spec.md, then review code quality. Record findings, resolutions and affected retests in openspec/changes/authorize-verified-successor-writes/verification.md.
- [x] 4.2 Record fresh uv sync --frozen, offline uv run pytest -q, uv run langgraph dev --allow-blocking with unity_coder listed, git diff --check and pnpm exec openspec validate authorize-verified-successor-writes --strict in openspec/changes/authorize-verified-successor-writes/verification.md. Recheck preservation, no paid calls and all scenario outcomes.

## Workflow follow-up

- Verify, sync and archive the correction under separate instruction.
- Recheck the held M10 worktree, measured source pins and task 4.2 before any authorized continuation. Revalidate grants and evidence. Do not replay requests or infer approval from this correction.
