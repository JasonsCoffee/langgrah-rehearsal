# M10 post-review revisions — Apply

## Preflight

OpenSpec status and instructions apply reported superpowers, ready, 0/18. Read-only Git inventory (worktree list --porcelain, rev-parse HEAD, ls-files -s and ls-files -mo --exclude-standard, exit 0) captured HEAD, index entries and file hashes across 22 checkouts before edits. The M10 branch is codex/rehearse-end-to-end-production at a24b993. Existing edits are inputs. The shared ledger SHA-256 was 360727d97aa6400482322db41a29952b114682f847a3357814793627f7921135. Offline disposable state only.

## RED and freeze

The default Windows temporary directory stalled during pytest configuration. Subsequent commands used UV_OFFLINE=1 and PYTEST_ADDOPTS. Argument parsing stripped Windows path separators. All seven new test output folders were moved intact outside the checkout after the runs. Use forward slashes in PYTEST_ADDOPTS. In the commands below $tests expands to the four test files below.

uv run --frozen pytest -q --tb=short $tests -k "reverse_shape or bounded_compile or missing_or_competing or registered_fourth_cycle" exited 1 (3 failures and 1 setup error). The reverse graph hit the upstream-only guard, converted final preview hit the incompatible obligation guard, and both compile and registered setup hit Cycle ceiling exceeded. The direct shape case isolates consumer eligibility from the earlier version check. Test ownership review covered the three boundaries and restart before production edits.

- tests/test_post_review_apply.py 146fa1aa048434e21c93f745b48bd4df2129a05f0d15dff0efda03834c6a8b4a
- tests/test_post_review_capacity.py f40846948625bb5687ef68141ada020273fd29192aeb76e7bb04e57ed6dd3755
- tests/test_post_review_consumer.py b5e41a2328c94836f0d92ddcec938199c7abf47c4859524df4faf3d90f2eefe1
- tests/test_post_review_cycles.py 5df10ca1fdf08a8a7b85909e37bdd72235434da28ebb595178c5129cc7572192

## Focused checks

Commands use uv run --frozen pytest -q --tb=short with the same isolated temporary directory policy.

- tests/test_post_review_cycles.py tests/test_contract_compiler.py passed 20, exit 0.
- tests/test_post_review_consumer.py tests/test_dependency_reuse.py tests/test_post_review_cycles.py passed 16, exit 0.
- tests/test_post_review_apply.py -x stopped at the first registered case, exit 1. The frozen prior verification names earlier while the revision grant names prior. Returned the fixture mismatch to planning. A mismatched source must remain denied.
- tests/test_post_review_capacity.py tests/test_successor_capacity.py tests/test_successor_capacity_restart.py passed 35, exit 0. Two fresh process reads retained 13 calls and 150632/17184 tokens. Four calls and 2049368/532816 tokens were spendable after protection. Retired projection bytes survived the interrupted publication.
- Pinned OpenSpec strict validation passed. This validates the change artifacts only.
- tests/test_post_review_consumer.py tests/test_dependency_reuse_apply.py passed 17, exit 0. Covers existing upstream integration, interrupted execution, protected findings and planner checks. The new downstream registered path still needs the fixture decision.
- All four frozen test hashes matched. No live dispatch, change to the live ledger or alteration to pre-existing Git indexes. Full regression and graph discovery remain pending.

## Approved fixture correction and refreeze

The owner authorized changing only the synthetic predecessor run ID from earlier to prior to match the grant. The request ID, assertions and production checks are unchanged. Verified the original frozen digest above before replacement. New freeze before retest follows.

- tests/test_post_review_consumer.py e8af51a8ded6304c9ab0f55a44dcc194af969ded8aca42690ba5079e2221975b

## Registered execution after refreeze

Offline mode and a fresh forward-slash --basetemp outside the checkout were used for each run.

- uv run --frozen pytest -q tests/test_post_review_apply.py --tb=short -x exited 0. All 7 passed. The fixture records plan admission as a simulated plan review and invokes offline coverage and final reviewers. Only A received green and refactor calls. G remained byte-identical. Reopening at human review did not repeat generation. Behavior alone stayed pending, adding visuals enabled completion and target Verify matched the exact approved parent.
- Five denial cases covered unrelated failures, missing coverage, invalid replacements, partial execution and revoked permission. Pending restart and a foreign edit followed by rollback stopped before final review.
- The initial isolated graph discovery stopped on Windows GBK decoding of the installed API schema. With PYTHONUTF8=1, uv run --project <worktree> --frozen langgraph dev --allow-blocking --no-browser --no-reload --port 60072 used a disposable copy of src and langgraph.json. POST /assistants/search returned HTTP 200 and listed unity_coder. Discovery harness exited 0 and stopped its own server.
- pnpm exec openspec validate support-post-review-revisions --strict and git diff --check passed.

- uv run --frozen pytest -q tests/test_post_review_consumer.py tests/test_dependency_reuse_apply.py exited 0 after refreeze, 17 passed. Combined with the seven registered cases above, both dependency directions and restart checks passed.

## Inline self-review

### Specification compliance

- Contract bounds (2 scenarios). test_post_review_cycles covers deterministic publication, host admission, default refusal, invalid grants and skipped or fifth versions. test_registered_fourth_cycle covers reopening and target Verify. The successor needs an independent owner grant. A version in project data grants no rights.
- Attribution (6 scenarios). test_dependency_reuse covers ordinary planning, consumer-only changes, shared attribution and unsupported claims. test_post_review_consumer covers the reverse edge, unchanged outputs, prior evidence, exact check selection and revocation. The host remains responsible for semantic equivalence of each localized replacement.
- Execution (4 scenarios). test_post_review_apply covers attributed baseline failures, pending state, integrated full checks, reopen, drift and refusal without consumer coding. test_dependency_reuse_apply exercises the common protected-finding and recovery paths. A foreign commit and its reversal cannot restore recorded provenance.
- Capacity (7 scenarios). test_successor_capacity and test_successor_capacity_restart cover unused obligations, unresolved work, stale processes, races and interrupted publication. test_post_review_capacity exercises separately approved settled handoff, retained totals, invalid proof and two fresh reopens. An offline callback models authentication. No live transition is installed.

### Code quality and authority

Reviewed the compiler grant, host admission, Git history checks, verification receipts, protected finding routing and shared ledger publication after the scenario review. Stack behavior remains behind adapters. An unchanged consumer cannot be scheduled from its failed baseline. Only a complete mapped pass after producer refactoring records satisfaction. The ledger retains the converted charge and binds settled history to version 3. Current host evidence is required for new transitions. The fixture mismatch was resolved by the approved single ID edit. No production check, assertion or grant was changed on resumption. No further blocking finding in this inline review.

## Final Apply evidence

uv run --frozen pytest -q exited 0 with 1580 passed in 1856.58 seconds. The full run included all four frozen files. Post-run hashes matched the original Apply, capacity and cycles entries and the approved consumer refreeze above. Graph discovery, strict validation and the offline acceptance checks passed.

HEAD and index matched the resumption snapshot. The only changed files since resumption were tests/test_post_review_consumer.py and this change's tasks.md and verification.md. All other pending edits remained intact. Live ledger SHA-256 still matched the preflight digest. No live calls, budget changes or transfers.

All corrective Apply tasks are satisfied offline. The parent rehearsal remains open at task 4.6. This does not authenticate a live fourth-cycle grant, reconcile a live budget, implement localization or accept a new candidate.

## OpenSpec Verify - 2026-12-27

| Dimension | Result |
| --- | --- |
| Completeness | 18/18 tasks, all five artifacts, two added and two modified requirements. No removals or renames. |
| Correctness | 4/4 mapped, 19 scenarios reviewed. Current fourth-cycle authorization at standalone Verify has a gap (W1). |
| Coherence | Compiler, protected consumer, ledger and adapter patterns follow the design except for W1. |

Fresh uv run --frozen pytest -q tests/test_post_review_apply.py tests/test_post_review_capacity.py tests/test_post_review_consumer.py tests/test_post_review_cycles.py --tb=short passed 26 tests, exit 0. OpenSpec strict change validation passed. The full 1580-test run and graph discovery above are Apply evidence.

- Production contracts (eight scenarios). core/production_successors.py _producer_change and compatibility preserve the existing upstream policy and check reversed dependencies. core/contract_compiler.py:127 and core/local_executor.py:174 bind the consecutive revision during compilation and execution. See the planner, registration and refusal cases above.
- Parallel TDD (four). core/dependency_reuse.py:129-182 and core/local_executor.py:1360-1387 keep the consumer pending until integrated verification. Registered tests exercise mapped failures, reopens, proof drift and denied work.
- Execution ledger (seven). core/execution_ledger.py _check_review, _terms and reconcile_successor bind settled usage, current owner approval, replay and retirement. Fresh settlement and restart cases supplement ordinary handoff, stale process and race evidence above.

### W1 - Current revision authority at Verify

In a fresh disposable test_post_review_apply.rig, run test_registered_fourth_cycle, then replace the host grant authorizer with a callback returning False. RevisionGrant.check refused the same bundle. Repeating target_verify with the checked tasks, original state and completion still returned approved parent e46d3ace. The initial compiler admission probe was inconclusive because task checkboxes had changed. The direct grant probe isolated revocation.

src/unity_coder/openspec_verify.py:82-104 validates recorded identities without resolving current authority. src/unity_coder/delivery_planning.py:113-121 also makes the fourth-cycle resolver optional when a numeric bound is supplied. Require a trusted fresh resolver at fourth-cycle Verify, including delivery history, with denial tests for missing, revoked and mismatched grants. Keep historical inspection read-only and distinct from current authorization. See docs/loop-control.md under Post-review revision. No live dispatch or delivery occurred.

No critical issues, one warning, zero suggestions. Ready for archive with W1 recorded. Correct this gap before relying on standalone Verify for the live fourth cycle. The parent rehearsal remains open.
