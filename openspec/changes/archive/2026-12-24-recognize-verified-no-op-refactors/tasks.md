# Tasks

## 1. Preserve the baseline and freeze regression coverage

- [x] 1.1 Record HEAD, index and changed-file hashes in openspec/changes/recognize-verified-no-op-refactors/verification.md. Confirm pnpm exec openspec list --json still reports rehearse-end-to-end-production at 16/27.
- [x] 1.2 In tests/test_no_op_refactors.py reuse the registered fixture from tests/test_successor_handoff.py with a reasoned empty producer refactor after the simulated call. Run uv run pytest -q tests/test_no_op_refactors.py and observe W1 after two sends, a passing final check at Green and zero dependent writes.
- [x] 1.3 Add missing, changed and pending evidence, foreign commit, active sibling and fresh-process restart cases in tests/test_no_op_refactors.py. Run uv run pytest -q tests/test_no_op_refactors.py and record the exact failures, request counts, ledger totals and file hashes.
- [x] 1.4 Freeze conftest.py and every tracked and untracked test file under tests/ before implementation. Compare the existing 217 hashes with the archived freeze and record the expanded manifest digest in openspec/changes/recognize-verified-no-op-refactors/verification.md. Return test or contract defects to planning.

## 2. Recognize completed history

- [x] 2.1 Update src/unity_coder/core/successor_writes.py to distinguish proven historical no-change receipts from current peers while retaining ordered proof. Run uv run pytest -q tests/test_no_op_refactors.py to GREEN. Verify four simulated sends, 20/8 tokens, no extra producer commit and pending human review in the registered path.
- [x] 2.2 Verify proof revalidation through restart and refusal before new spending on invalid evidence. Run uv run pytest -q tests/test_no_op_refactors.py tests/test_successor_recovery.py tests/test_authority_dispatch.py and confirm no repeated producer effect or budget renewal.
- [x] 2.3 Refactor only the owned successor checks after GREEN. Run uv run pytest -q tests/test_no_op_refactors.py tests/test_successor_writes.py tests/test_successor_handoff.py tests/test_successor_recovery.py and confirm the nonempty, parallel and legacy paths remain green.

## 3. Review and verify offline

- [x] 3.1 Review against openspec/changes/recognize-verified-no-op-refactors/specs/production-authority/spec.md first, then review code quality. Record all ten scenario outcomes, findings, resolutions and retests in openspec/changes/recognize-verified-no-op-refactors/verification.md.
- [x] 3.2 Record fresh uv sync --frozen, offline uv run pytest -q without Unity or external calls, uv run langgraph dev --allow-blocking with unity_coder listed, git diff --check and pnpm exec openspec validate recognize-verified-no-op-refactors --strict in openspec/changes/recognize-verified-no-op-refactors/verification.md. Confirm the freeze, original worktree contents and untouched live accounting.

## Workflow follow-up

- Verify, sync and archive separately. Recheck live M10 admission only under a subsequent instruction.
