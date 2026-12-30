# Successor capacity verification

## Baseline and freeze

Snapshot of 22 worktrees at entry, M10 base a24b993. Private 153-file accounting inventory 7c07c4a54bc422ab6136884123099c9357e4fbc72c7828331ab83654e0be58d5. No live transition.

- uv run pytest -q tests/test_successor_capacity.py -k reproduce --tb=short exited 0. One reproduction passed. All three dormant protections plus the target leave zero spendable calls and an ordinary amendment fails.
- uv run pytest -q tests/test_successor_capacity.py tests/test_successor_capacity_restart.py --tb=line exited 1. RED with 19 failures on missing successor preview and one passing reproduction.
- Frozen before production edits. SHA-256 over sorted JSON of relative POSIX path to SHA-256 for 223 files under tests excluding __pycache__ and pyc equals 6ac59b27174c0cf159f29becb723b900f8666a61ae7ab2e4f73d42264ae645cd.
- tests/test_successor_capacity.py e0fa694c10614da4ece81bdaa84d210d5f0a1db6ec0ff0792e45468c1b36f369
- tests/test_successor_capacity_restart.py 5f107b5330074ed0ace6fa7601574ec661e8a84645e3fbeedcb1f824afd8592c

## GREEN and specification review

Inline self-review. No independent Judge or model dispatch. Commands ran in the isolated framework worktree with offline dependencies and a private temporary directory.

- uv run pytest -q tests/test_successor_capacity.py tests/test_successor_capacity_restart.py --tb=short exited 0 with 20 passed. After review and refactoring the same selection without --tb=short exited 0 with 20 passed.
- uv run pytest -q tests/test_ledger_grants.py tests/test_ledger_admission.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_binding.py --tb=short exited 0 with 35 passed. Repeated without --tb=short after refactoring, 35 passed, exit 0.
- Approved aggregate limits and exhaustion by role. test_handoff preserves the eight entries including a rejected output and all five levels. Seven calls remain, six spendable with one protected. Four coder and two nonfinal Judge reservations succeed. Excess, invalid and over-limit requests fail. Final conversion leaves zero protection and refuses a second review.
- Missing or stale authority and ineligible sources. test_refuse covers denied, expired, changed and stale terms, active and unknown requests, converted protection, siblings, weaker envelopes and source mismatches. Denials preserve the shared bytes.
- Dormant predecessors and superseded resume. test_handoff and test_old_process verify the report, single envelope, failed old reservations, dispatch and recovery, with zero offline transport sends.
- Interrupted and competing handoff. test_restart, test_race and test_missing_projection cover three publication cuts, two fresh readers per cut, one race winner, lost evidence and conflicting replay.

## Code quality review

- The existing RunLease owns the whole state root. One target lease covers all participants. The lease guard pins it during publication. Authorization runs outside the shared guard. The shared snapshot digest and expiry are checked again before mutation.
- Hardened pending recovery to check other projections before finishing the target, checked the converted envelope and rejected downgraded format markers. Repeated both GREEN selections and checked all 223 frozen hashes.
- Additional disposable Python checks exited 0. The original HEAD decoder accepted the pre-transition image and refused version 2. Preview was byte-preserving. Proven non-dispatch retained four coder calls. A second successor followed by replay of the original grant preserved two transitions and six spendable calls. Reversing only the new model gateway check, appended guide and task ticks in memory reproduced all three prior file hashes.
- The implementation deliberately requires a single exclusive accounting path, matching predecessor histories and an authenticated trusted host. The preview itself is insufficient authority. Shared siblings, incomplete histories or independent review obligations need separate handling. A host must validate actual approval, rights and dormant workers. No live migration, role policy changes, acceptance or task 4.5 completion claimed.

## Final checks

- uv run pytest -q --tb=short exited 0. All 1,554 offline tests passed in 1,699.06 seconds. Frozen tree digest unchanged.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --port 56999 started successfully. POST /assistants/search returned HTTP 200 with unity_coder. Discovery harness exited 0 after stopping its own server.
- pnpm exec openspec validate reconcile-successor-capacity --strict and git diff --check exited 0. openspec validate --all --strict passed 24 of 24 items.
- Compared 22 worktrees including HEAD, index, tracked modifications and untracked files. Only the four scoped core files, two new test files, operator guide and this change's tasks and verification records differ. The private 153-file inventory matches the starting digest. No provider use or live enrollment.
- All seven offline scenarios met. Separate OpenSpec Verify and any owner-authorized live transition remain pending. Parent M10 task 4.5 remains open.

## OpenSpec Verify

All checks passed. Ready for archive. No critical issues, warnings or suggestions.

- Completeness. Five artifacts, eleven completed tasks, two requirements and seven scenarios reviewed. No skipped checks.
- Correctness. Fresh uv run pytest -q tests/test_successor_capacity.py tests/test_successor_capacity_restart.py tests/test_ledger_grants.py tests/test_ledger_admission.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_binding.py --tb=short exited 0 with 55 passed in 35.18 seconds. Frozen 223-file digest unchanged. The full 1,554-test and graph results above are Apply evidence.
- Coherence. Checked execution_ledger.py lines 220–424 for source eligibility, cumulative roles, replacement protection, durable replay and report balances. Checked budget.py, model_calls.py:78 and ledger_report.py:83 for old process exclusion and reporting. The scenario mapping above matches the frozen tests and design.
- Strict change validation and git diff --check passed. This is offline framework verification only. The live owner decision, migration, provider bindings and parent task 4.5 remain outstanding.
