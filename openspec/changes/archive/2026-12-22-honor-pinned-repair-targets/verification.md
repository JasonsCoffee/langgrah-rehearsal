
# Verification for honor-pinned-repair-targets

## Starting state

git worktree list --porcelain, git rev-parse HEAD, git ls-files -s and git status --porcelain -uall with private content digests matched the proposal snapshot across 16 worktrees. M04 on codex/scope-worker-context at b8c1bb0b78f715b48a7ae2851c9725b9d0eee612 had 40 pending files including the archived scope-worker-context, its synced capability and implementation. No stash or index changes.

## Baseline and freeze

uv sync --frozen and uv run pytest -q tests/test_scoped_context.py tests/test_compact_edits.py tests/test_context_efficiency.py --tb=short exited 0. All 23 baseline tests passed. uv run pytest -q tests/test_pinned_repair_targets.py --tb=short exited 1 before production edits. Eleven cases collected. Six failed and five passed. Both encodings, transport and executor failed on the whole-target rejection. The mixed batch never reached transport. The dependency alias was accepted. The method guard conflates mandatory read and editable extent and the dependency stage omits the target collision check.

Frozen SHA-256 values before implementation

    1c0f09911e5905da87612cead9540c07e36c703182c22f0c4c6ccc6bfb290784  tests/test_pinned_repair_targets.py
    d85f633fb32b3e0b8fc7c16e47f87c3bcf9ac26d13bc226d646f083429147935  tests/worker_context_probe.py
    9d522f4a2af686dfe19d5d9e4a0048f56fd96f0f429d0d14d0a19e6e227550f6  tests/fixtures/worker_context/repair.json
    943eedc19d2abf12ab6f2d95aac7fb79bc0ccca9d45f68f49a7a32e948452b05  tests/fixtures/contracts/valid.json
    4ec6e03b158854c037f28b1b1f3e5288879926ace8b0168e2e006d7e99a269a7  tests/test_contracts.py
    56d5ddb06418603b3aafdca406087bb0cf6a1998bd3e42a1151fdbd65799ab3f  tests/test_workspaces.py
    ffe89e7ffcde171e496b2f47892a458e68367669276254093efb50eba7d93242  tests/test_local_executor.py
    d03373f9594f8f03405c2d65476df0c9fe1d1a4077174bf4fef7561ce3ce14f1  tests/test_antigravity.py
    52859429423791859fb0fb83681ae12d8c7f25a4a7ef66e3b16175c8cd65bbfb  tests/test_model_coding_workers.py

## Targeted results

Commands below ran offline and exited 0 unless otherwise noted. The new test path is tests/test_pinned_repair_targets.py.

- uv run pytest -q tests/test_pinned_repair_targets.py -k selection --tb=short passed 3.
- uv run pytest -q tests/test_pinned_repair_targets.py -k "transport or edit" --tb=short passed 7.
- uv run pytest -q tests/test_scoped_context.py tests/test_context_efficiency.py --tb=short passed 18.
- uv run pytest -q tests/test_pinned_repair_targets.py -k replay --tb=short exited 1 after selection was corrected. The second executor was comparing the integrated file to the original as an ordinary mandatory input. The identical command passed 1 after checking the target separately using the saved snapshot and effect records.
- uv run pytest -q tests/test_pinned_repair_targets.py tests/test_compact_edits.py tests/test_production_effect_recovery.py tests/test_resume_effects.py --tb=short passed 28 before and 28 after extracting the evidence check to DurableEffects and verifying the original snapshot against the plan. Frozen hashes rechecked.
- uv run pytest -q -s tests/test_context_efficiency.py tests/test_scoped_context.py --tb=short passed 18. The three ordinary offline pairs retained 3713/1751 broad versus 580/80 scoped lexical counts, no scoped sibling marker, version 1, unchanged prompt and result hashes. Mandatory whole-target requests account for the extra text. No savings claim for that route.

## Inline specification self-review

| Scenario | Evidence | Assessment |
| --- | --- | --- |
| Local repair | worker_context.select, test_actual_transport and test_matched_repair | D2/J3 met. Unpinned excerpts remain bounded. |
| Progressive expansion | select, test_selection_progression and test_selection_rejects_alias_and_dependency_collision | D2 met. No skipped steps or dependency aliases. |
| Missing mandatory input | ModelCodingWorkers.prepare, test_transport_blocks_before_send and test_transport_exact_cost_and_one_short | D2 met. Stale, absent, revoked, normalized and oversized inputs stop before dispatch. |
| Mandatory target with a method repair | select and code_prepared, test_selection_separates_full_read_from_method and test_transport_exact_cost_and_one_short | D2/D3 met. Whole text with separate raw offsets and exact hashes, including BOM and CRLF. |
| Readable text outside the assignment | compact_edits.reconstruct and test_edit_rejects_entire_batch | D3 met. No patch emitted for a mixed batch. |
| Recover a completed repair | LocalExecutionServices._code, DurableEffects.repair_target_current and test_replay_exact_proof_before_any_write | Second executor retained the same integrated commit, one intercepted request and a single simulated charge of 11000/90. |
| Conflicting recovery evidence | Same replay test with denied batch writes | Revocation, target or required peer edits, missing intent, altered worker output, conflicting base and expected tree stopped before writes. |

The replay test uses disposable Git repositories, a synthetic test freeze and archived diagnostic. Transport and provider usage are simulated. The original blocking verification path is unchanged.

## Inline code quality self-review

Reviewed worker_context.py, coding_workers.py, prompt_context.py, compact_edits.py, local_executor.py and effects.py under src/unity_coder/core after scenario mapping. The selector uses adapter comparison for ambiguity and exact spelling for the target. Existing manifest and preparation logic already verify complete text and framed cost, recheck authority and restrict reconstruction to the editable interval. They required no edits. Replay compares normalized plan text and raw target bytes separately, verifies the worker and apply identities and Git history, and retains checks on unrelated pins. A completed repair cannot be explained by a matching text hash alone. Existing resolve_apply is used for interrupted integration. This can incur extra Git reads during replay. No blocking findings remained. No new dependencies or live service calls.

## Final checks

All commands below exited 0. Ran offline with credential environment variables filtered, UV_OFFLINE enabled and short isolated pytest temporary directories.

- uv sync --frozen checked 93 packages. uv run pytest -q passed 1031 tests in 869.58 seconds. One existing collection warning for TestResult in tests/test_human_review.py.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> listed unity_coder via HTTP 200 from /assistants/search. The probe closed its own server and verified listener shutdown.
- pnpm exec openspec validate honor-pinned-repair-targets --strict and git diff --check passed.
- Repeated the archived reproduction through the local Python interpreter with the original synthetic U unit, approved method, worker_context_probe.py source, 40000 allowance and UTF-8 length plus 1024 framing estimate. Unpinned selection reserved 2760 and pinned selection reserved 7957. Both returned the same half-open editable byte interval [49,112). Only the pinned case included complete target bytes. Neither included the sibling marker. This resolves the archived selection warning in the offline fixture.
- Repeated worktree inventory and SHA-256 checks. The other 15 checkouts matched the baseline. M04 HEAD and index were unchanged. Only worker_context.py, local_executor.py, effects.py, docs/worker-context.md, the new test and this change’s tasks and evidence differ from the starting inventory. All frozen hashes matched.

All seven corrective scenarios met offline. No live requests, editor run, merge, commit or push. Formal OpenSpec Verify and archive remain separate. M04 publication and invalidation remain open.
