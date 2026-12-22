# M03 transition verification

## Baseline

Isolated codex/reconcile-execution-ledger at 127afdf6934f40d5b81981029e439fa24fda2357 plus existing uncommitted work. Captured git worktree list --porcelain, git rev-parse HEAD, git ls-files -s -z and git status --porcelain -z -uall with pending file hashes privately for all 15 worktrees. The 39-path manifest 8a031b57df694545e050de5d573664f70393cca0c97d1bb2b714b50741c0c234 and 17 existing pins match archived M03 evidence. Use this composite only for isolated rollback inspection. Keep live runs paused and retain all subsequent receipts, charges and decisions.

uv sync --frozen and uv run pytest -q tests/test_resume_worker.py tests/test_executor_operational_resume.py tests/test_executor_review_resume.py tests/test_resume_repairs.py --tb=short exited 0. All 22 passed in 74.21s including direct authenticated review and explicit reconciliation. Python via offline uv, credentials scrubbed, unique short sibling --basetemp for every invocation.

## RED and freeze

uv run pytest -q tests/test_resume_transitions.py tests/test_resume_transition_recovery.py --tb=short exited 1 with 26 failed and 16 passed in 40.22s. The worker called budget recovery followed by prepare v1-step2-prepare and repair v1-step8-repair in the two stage-only probes. Direct and CLI variants also entered forbidden operations. Conflicting archives, missing retirement results, changed decisions and historical drift were accepted. The uninterrupted reference, valid child cuts and authenticated decision route doubles already passed. Freeze the following additions alongside all prior tests before production edits.
- tests/test_resume_transitions.py 45AC512B19604AE6770040FA7C0E78C1BBFBBE99DFB7F499FABA16BA171A85D8
- tests/test_resume_transition_recovery.py 758228F1C4EF6319BDDD37D5C0FD65CE685B68D01013E82122AB58B594A70235
- tests/resume_transition_worker.py E44A52432F4A422F50DDBC8869D4CE8469BFBD18A1F6373439FA0E8245AD96C5

## Implementation checks and inline specification review

All groups below ran with uv run pytest -q followed by the listed paths and --tb=short. Each exited 0.

| Files | Result |
| --- | --- |
| tests/test_executor_operational_resume.py tests/test_executor_review_resume.py tests/test_coder_extension.py | 15 passed in 77.98s |
| tests/test_resume_transition_recovery.py tests/test_production_terminal_recovery.py | 15 passed in 48.49s |
| tests/test_resume_transitions.py tests/test_delegated_apply.py tests/test_resume_worker.py | 49 passed in 70.80s |
| tests/test_resume_transitions.py tests/test_resume_transition_recovery.py | 42 passed in 36.34s, then 42 passed in 74.40s after refactoring |
| tests/test_resume_compatibility.py tests/test_framework_compatibility.py tests/test_resume_transition_recovery.py | 25 passed in 55.23s |

The earlier W1 probes reached the service despite missing proof. In test_stage_only the worker, direct executor and CLI now refuse every stage-only change with no budget recovery, service step or reconciliation. The held-lease file snapshots match exactly before and after refusal.

| Scenario | Implementation under src/unity_coder | Evidence |
| --- | --- | --- |
| Operational stage changed without reconciliation | core/transitions.py classify and validate_transitions, core/resume.py run_worker | test_stage_only[worker-prepare] and direct and CLI variants wait or raise before effects. |
| Pending review changed to a work stage | core/executor.py validate_entry and advance, cli.py resume_local, delegated_apply.py dispatch | test_stage_only covers repair, rework and finalize. No inferred human decision. |
| Evidence belongs to a different transition | core/transitions.py _decision, _proof and _review_matches | test_contradictory_retirement and test_review_drift_after_authorization deny copied, conflicting, missing, stale or revoked evidence. |
| Authorized operational recovery | core/executor.py resume_operational, core/resume.py _prove | test_retirement and test_operational_stop_needs_bound_proof cover matching worker proof. Legacy direct callback and prior 25/10 reservation preserved. |
| Authenticated review selects the successor | core/executor.py resume_review and core/transitions.py issue | test_exact_successor uses synthetic decision records. test_executor_review_resume.py exercises the authenticated human review API with offline fixtures. |
| Crash during authorized result retirement | core/executor.py _retire and advance | test_retirement exercises real process exits before and after archive, active removal, marker clearance and pending publication, plus a terminal result before step completion. test_completion_commit_recovers_through_production_executor covers an interrupted accepted completion. |
| Incomplete history or final outcome | core/transitions.py classify and validate_transitions | test_final_outcome, test_contradictory_retirement[historical], test_resume_compatibility.py and test_framework_compatibility.py cover terminal exits, changed history and copy-only inspection. |

In the repeated GREEN group each private run started with a stopped preparation and an existing 25 input, 10 output reservation. Each child cut exited 23. Two subsequent fresh processes retained the single v1-step1-prepare permission, one v1-step2-prepare effect, cancelled control outcome and identical reservation, with no new charges or real approvals. The second reconnect left every fixture file byte-identical. Independent comparison across the uninterrupted control and nine interrupted runs gave the same digest without normalization. SHA-256 of concatenated binary SHA-256 values for budget.json, executor-v1.json, result.json, resumed-results/step1.json, transitions/v1-step1-prepare.json, the one reconciliation record, permission and effect was 83f07a8d9fbaf90b1aa044fe3663486cea029c0ba9a7e23e2840b9e316b03919.

Inline self-review found coverage for all seven scenarios. Existing lease, human decision, authority and accounting policies remain in force. No live integration claim.

## Inline code quality review

Reviewed checkpoint classification, decision issuance, result retirement, CLI and delegated callers after specification review. The lease precedes the executor guard and transition checks add no locks or external authorization callbacks. The worker rechecks the checkpoint after its host callback. Guarded advance checks linked decisions before any retirement and again before entering the service. The previously unconditional archive write now preserves an identical copy and refuses conflicting evidence. Service reconciliation still owns ambiguous pending operations. Stage changes alone cannot trigger ledger recovery or service entry.

Transition receipts use the original versioned operation ID. Cycle one keeps its result paths and later cycles use separate directories. Earlier steps validate their immutable decision snapshots. The current successor also checks live decision material. The existing trust boundary matters. The private run store must be protected by the host. Digests alone cannot authenticate an attacker-controlled store. No proof is inferred for old incomplete transitions. No blocking findings remain from this inline review. The focused group ran twice across the retirement and dispatch refactor. The integrated and full runs below exercise the final sources.

## Integration

uv run pytest -q tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short exited 0 with 106 passed in 185.57s. The transition digest matched the focused run across all ten cases. Repeating the normalized comparison in the archived resume-authorized-work verification gave the same SHA-256 69e807ad58752e936f0c6c474b050e80ed6de91ff68fdd99a92b0e02e324bb30. Control and seven completed restarts retained tree 8abe7f2d9555c1f8fabf1d58d5389cfb949f3707, one send, Git update and verifier, 5/1 confirmed usage and pending human review. The two ambiguous cases retained 20/5 each, zero or one send marker respectively and no integration. No new paid request was made.

A supplemental offline uv run python - probe on an isolated copy of the control exited 0. A terminal restart, missing historical link, future receipt version, changed reconciliation actor and altered archived candidate were each rejected. Inspection did not change the files. Restoring the original bytes made the copy readable as current again.

## Final offline gates

Candidate is the uncommitted M03 composite on the baseline HEAD. The 43-path fingerprint is ecc28cdae5d7422bfc258a4c0ae00972443032d67fd214bf8c422d93c3e85906 before and after completion of the full suite. Compute SHA-256 over sorted unique paths from git ls-files --modified --others --exclude-standard -- src tests docs, each represented by lowercase SHA-256 of its bytes, two spaces, relative Git path and LF in UTF-8. The planning checklist and evidence are separate.

- Python 3.12.16. uv sync --frozen exited 0 with 93 packages checked. uv run pytest -q exited 0 with 952 passes in 1505.00s. One existing PytestCollectionWarning concerns the TestResult dataclass imported in tests/test_human_review.py. Offline fixtures only, with credentials scrubbed. No live Unity or provider use.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> compiled unity_coder. POST /assistants/search returned HTTP 200 and listed that graph. Probe exited 0 after stopping its own process tree and checking listener closure.
- pnpm exec openspec validate validate-resume-transitions --strict and git diff --check exited 0. All 17 earlier pins and three new test hashes matched. All 15 worktree HEADs and logical indexes matched. Other worktrees and unrelated pending files were unchanged. In-memory reversal of the exact edits to the four overlapping Python files, two documentation files and task markers reproduced their original hashes. No commits or staging.

## Acceptance

EXE-002 and F1 met for the corrective offline scope. Decision and archive consistency is checked before service entry and across retirement interruptions. EXE-004 met for W1. Ordinary stage authorization cannot stand in for operational proof or an authenticated review. EXE-005 and H2 met through independent reconnects with equivalent control traces and explicit waits. Both W1 probes are green. The earlier ledger and direct binding checks remain green. No outstanding Apply blocker for the seven scenarios.

This is inline self-review of an offline candidate. It does not demonstrate live provider or production editor integration, enable renewal or confer release authority. Formal OpenSpec Verify, sync and archive remain separate.
