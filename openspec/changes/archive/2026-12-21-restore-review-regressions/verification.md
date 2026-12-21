
# Review regression correction

## Baseline

git rev-parse HEAD returned 7021ead3e481d127bc075d61ae5781e2259c5d9c. git status --porcelain -uall reported 33 pending paths on codex/preserve-repair-evidence. The 19-file working manifest matched afd078699eedab900042277c96469b2265644cf70cbcf75f4b69253d910b4f8f from the archived change. Private SHA-256 snapshots covered pending bytes, logical indexes, branches and HEADs for 14 worktrees. All 66 paths present before proposal matched. Preserve the six new planning paths too, except task checkboxes. Baseline includes uncommitted work.


## RED and freeze

uv run pytest -q tests/test_review_rollback.py --tb=short exited 1 with 14 failures and 2 passes. The real final and human cycles respectively kept refactor-1 and green-1 instead of refactor-0 and green-0. Progress and stall passed. During fixture preparation aligned the synthetic gate with the offline reviewer identity. uv run pytest -q tests/test_review_rollback.py -k "reconcile or revoked" --tb=short exited 1 with all 5 selected failures. No restore reached the interruption hooks or admission guard. Both handlers discard the retry action kind.

Before production edits, Get-FileHash tests/test_review_rollback.py returned SHA-256 11514FDB42A283AC92494B7C9AA670453973797E1A24A76472EB0F09860B79CB. This is the only new cycle test file. All five previous frozen hashes matched. No changes to previously frozen tests.



## Baseline recovery

An offline uv run python - probe reopened the service after a human repair with two intervening changes and a nested final review. For the same current revision the human reference resolved to baseline and the final reference to refactor. Exit 0. With baseline capture alone, uv run pytest -q tests/test_review_rollback.py --tb=short still exited 1 as expected with the 14 handler failures and two passes.


## Test planning checkpoint

uv run pytest -q tests/test_review_rollback.py tests/test_loop_control.py tests/test_human_review.py --tb=short exited 1 with 52 passes, one failure and the existing collection warning. Both full cycles passed. The nested case reached the third failed attempt (human, final, final), correctly restored and escalated, then tried to submit a fourth decision. The default limit is three. The initial RED failure had stopped at the earlier byte comparison. The initial hash remained intact.

A separate uv run python - probe with four synthetic attempts exited 0. The third decision restored intermediate and allowed code. The fourth restored absence and routed to rework with two regressions. uv run pytest -q tests/test_production_effect_recovery.py tests/test_authority_dispatch.py --tb=short exited 0 with 11 passes. No production policy change.



## Authorized fixture correction

The owner approved changing only test_nested_human_and_judge_baselines. Set that fixture's max_attempts to four and assert the third decision permits coding. All earlier assertions remain. Production defaults and retry policy are unchanged. Loaded the saved pre-fix local_executor.py (SHA-256 06ab25a484c3fa4222a2c3f093fa088f21becd1a6579d696e71d6b5040833421) in a separate uv run python - process via importlib and invoked pytest -q tests/test_review_rollback.py -k nested --tb=short. Exit 1, one failure, 15 deselected. The third decision permitted retry but left regressed instead of intermediate. Refrozen SHA-256 4A13298E747CBEDBC9C82161C42CB78D5ED6563B2B5CBBF65973CCA626DBCD03. All five earlier repair inputs matched.



## Initial GREEN

- uv run pytest -q tests/test_review_rollback.py tests/test_loop_control.py tests/test_human_review.py --tb=short exited 0 with 53 passes and the existing collection warning.
- uv run pytest -q tests/test_review_rollback.py tests/test_production_effect_recovery.py tests/test_authority_dispatch.py --tb=short exited 0 with 27 passes.

The two groups overlap. Both exercised the corrected nested test. The third decision restored intermediate before code and the fourth restored absence before contract referral. No change to the three-attempt default. Existing durable effects supported the interrupted operations without changing the journal format.



## Post-refactor results

Extracted ordered receipt reconciliation, required original verification and Judge receipts for final restoration replay and checked human review scope. Documented missing and corrupt baseline handling in docs/storage-compatibility.md. Both GREEN commands above exited 0 again (53 passed in 229.76s with the same warning and 27 passed in 253.00s). All six frozen hashes matched.

## Inline self-review of specification compliance

Compared the eight scenarios in specs/repair-evidence/spec.md with the handlers and observations. The first two retain existing policy behavior. The remaining checks address the archived No progress warning.

1. Duplicate, violation and preference. test_repair_convergence.py separates a duplicate and advice from the new blocker. The handlers evaluate blocking findings per unit.
2. Material dispute. Existing dispute routing and independence checks remain intact. No adjudication policy changes.
3. No progress. Progress produces no restoration. Stall escalates directly. Exhausted regression restores before referral. The policy still owns attempt limits.
4. Final Judge. test_full_repair_cycle observes refactor-0 after refactor-1, retaining the peer's revised bytes through a shared test and keeping frozen tests intact.
5. Human. The authenticated cycle with unchanged refactor restores green-0 after green-1, rejects old acceptance and returns both participants to coding. A nested Judge repair restores its own intermediate state before human rework restores the original absence.
6. Escalation. Both cycles observe safe bytes inside the dossier boundary on the second regression. Mixed actions preserve the non-regressing peer. Neither escalation schedules another retry.
7. Interrupted restoration. Reopened services reconcile before apply, after commit, between units and before the service receipt. The same stage receipt returns twice with unchanged HEAD, review calls, totals and two attempts per participant.
8. Unproven restoration. Missing legacy state, corrupt reference, revoked permission, changed ownership and a foreign commit all refused restoration without overwriting the candidate.

The archived scenario 13 defect is resolved at the offline executor boundary. No archived artifact was edited.



## Inline code quality self-review

Checked local_executor.py against the pre-change copy and effects.py. The shared restore operation preserves existing mechanical operation IDs. Review baseline references are distinct per source and unit, checked against the originating plan, archive digest, ancestry, ownership and frozen paths. Restore plans bind decisions and unit actions. Their receipt chain must match the reviewed revision and current head. Existing durable admissions retain operation identity across restart. No additional changes to effects.py or retry policy were required.

Verified the missing-receipt guard with an additional uv run python - probe. After an interruption immediately after integration, withholding either the verification receipt or final review receipt separately blocked replay. Once both were available, recovery kept two total review calls across two decisions, 25 input and 10 output tokens of prior usage, two failed attempts and one restore grant. Shared participants returned to coding and stale verification was cleared. Exit 0.

Observed SHA-256 for the affected file before repair, after regression and after recovery, in order.

- 8ba8496a2525ae171ffd104d632dede6ef418d9b95962a9d88e2fcdbc8d48d24
- 9eadc6bef640e299e48ee024d2a21272fe57fd07877fdf54c2fc0b9e7dd94fe6
- 8ba8496a2525ae171ffd104d632dede6ef418d9b95962a9d88e2fcdbc8d48d24

The post-review uv run pytest -q tests/test_review_rollback.py --tb=short exited 0 with 16 passed in 178.82s. All frozen hashes matched. No unresolved blocking finding in the scoped review.



## Integrated M02 exit

- uv sync --frozen exited 0 with 93 packages checked. Python 3.12.16, offline dependency resolution and isolated short temporary roots. Provider credential variables were removed from child processes.
- uv run pytest -q exited 0 with 820 passed in 957.77s. One known PytestCollectionWarning remains for the imported TestResult dataclass in tests/test_human_review.py.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> served unity_coder on assistant search (HTTP 200). The discovery probe exited 0 after stopping its server and checking that the listener closed.
- pnpm exec openspec validate restore-review-regressions --strict (OpenSpec 2.0.0) and git diff --check exited 0.

The final manifest over 20 pending files under src, tests and docs has SHA-256 9fc5904e95b961c82f07a6b3e328332babdc35bac3c668e1726632c52f645090 using the archived manifest procedure. All 13 other worktrees matched their private snapshots. In this worktree the starting index and HEAD were unchanged. Changes relative to the Apply baseline extend local_executor.py and storage-compatibility.md, mark tasks and add the cycle tests and this report. The archived records, other pending changes, previous five frozen files and refrozen cycle hash stayed intact. Both executor and policy defaults remain three attempts.

All applicable M02 offline gates in docs/implementation-roadmap.md are met. The full suite retains AUT-001 through AUT-005 and JDG-001 through JDG-004 coverage, including the earlier C1–C4 comparison, independent access audit and bounded review evidence. This correction closes the outstanding rollback behavior in the archived Verify report. The prior human authority demonstration remains limited to its original scope. No live provider or engine, release or new acceptance was exercised. Real capture verification remains assigned to M08. This Apply record leaves formal Verify, sync and archive separate.


## OpenSpec Verify and M02 closure

| Dimension | Result |
| --- | --- |
| Completeness | Five artifacts complete, 13 of 13 tracked tasks complete and one modified requirement accounted for. |
| Correctness | Bound follow-up and disputes mapped to both handlers. All eight scenarios covered. |
| Coherence | The implementation follows the four design decisions, uses private snapshots and existing durable effects, and preserves production retry limits. |

The 20-file manifest matched the integrated run above. The six frozen inputs matched. A fresh uv run pytest -q tests/test_review_rollback.py tests/test_repair_convergence.py --tb=short passed 19 cases in 141.04s (exit 0).

- Scenarios 1–3 map to src/unity_coder/core/review_policy.py:46–66, local_executor.py:603–639 and loop_control.py:76–113 in the same directory. tests/test_repair_convergence.py:11–49 and tests/test_review_rollback.py:153–171 cover filtering, escalation and limits.
- Scenarios 4–6 map to local_executor.py:707–750, 770–805, 886–896 and 911–939. tests/test_review_rollback.py:54–103 and 133–171 check revised file bytes, missing files, intervening refactors, nested sources, shared work and ordering before referral.
- Scenarios 7–8 map to local_executor.py:752–805 and 898–914 with effects.py:81–128. tests/test_review_rollback.py:197–280 and the receipt probe above cover interruptions, refusal and replay without duplicate work.

No critical issues, warnings or skipped checks in this review. The known pytest collection warning in the earlier full run is unrelated. The synchronized repair-evidence requirement retains the original three scenarios and adds five. This closes the outstanding scenario 13 warning from preserve-repair-evidence and completes the M02 offline scope. No production approval, deployment or live media result is implied.
