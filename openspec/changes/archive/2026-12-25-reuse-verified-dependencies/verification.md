# Dependency reuse verification

## Entry

M10 a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. Index listing SHA-256 560189dbf86dbc3521be33b3d59af4b826255ef1fd9b6c3f13dd4346f768d45e. Snapshot of HEAD, index and modified and untracked content across 22 worktrees. Parent task 4.5 remains open at preflight 31c82079. The old two passing tests still scheduled both units. Preserve 153 usage files with inventory digest 7c07c4a54bc422ab6136884123099c9357e4fbc72c7828331ab83654e0be58d5. Offline synthetic tests only, provider selection cleared. No live scope changes.
## Frozen tests

With uv offline and unique short pytest basetemp directories, `uv run pytest --collect-only -q tests/test_dependency_reuse.py` exited 0 with 12 cases. `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py --tb=line` exited 1 with 17 failures and 10 passes before implementation. The planner returned revise, readiness offered both A and G, and the registered consumer stopped at missing verified producer evidence. Other failures include the absent optional scope API. Initial Windows temporary directory stalls before collection were excluded.


- tests/test_dependency_reuse.py 4ded4e03b7d0e35bd72d333014fd74c5bf822ad88e55ce6f8f816ff0bc35b5ba
- tests/test_dependency_reuse_apply.py 2b5773ce876681e740b2b65e4b6efa0cfd2bc097c2983052ad64f8f50d0f1c7c

Frozen tests tree including helpers and fixtures, excluding bytecode caches, 221 files. SHA-256 of sorted JSON mapping relative POSIX paths to raw SHA-256 values f19939b21d6bf68cf38f21f096cb8f43bd45afeecc3a5b8b07d8710afa5fd0d2.

## Initial checks

After correcting an indentation error during collection, `uv run pytest -q tests/test_dependency_reuse.py tests/test_production_successors.py --tb=short` exited 0 with 16 passes. The registered route initially waited at refactor because the focused consumer selection left the scheduler with an old dependency revision. Full verification of the pair renewed that evidence. Both cases then reached ReviewGate.offer and failed with incomplete review guidance. The synthetic presentation contained an ID only. The protected finding test reached rework. Production review requirements remain intact.


## Interim evidence pending fixture reconciliation

Registered admission runs through delegated_apply.dispatch and ProductionExecutor.validate_entry before the durable Apply grant. The existing dispatcher already calls that hook. TDD records verified reuse as complete with explicit provenance so the existing ready_units filter excludes the dependency. The producer check in successor_writes resolves the decision again under the original assignment. No live enrollment.

- `uv run pytest -q tests/test_dependency_reuse_apply.py tests/test_delegated_apply.py tests/test_test_review_coverage.py tests/test_tdd.py tests/test_tdd_integrity.py tests/test_successor_handoff.py tests/test_successor_recovery.py tests/test_successor_writes.py -k "not test_registered" --tb=line` exited 0 with 85 passes and 3 deselections. This excludes the two new success cases and one existing registered handoff. No full-suite claim.
- `uv run pytest -q tests/test_dependency_reuse_apply.py -k "registered or protected" --tb=short` exited 1 with two incomplete-guidance errors and one protected finding routed to planning. The two success cases need a valid synthetic visual review package before further verification.
- `uv run langgraph dev --allow-blocking --no-browser --no-reload --port <private-port>` returned HTTP 200 and listed unity_coder. The probe stopped its server. Pinned CLI strict validation and `git diff --check` passed. The test tree and usage inventory still match entry. Read-only comparison of the private predecessor and draft recognized the scoped change. No live decisions or application to the rehearsal.


## Authorized fixture correction

The owner approved correcting only the synthetic review setup. The local fixture supplies a visual ReviewPackage for the existing consumer entry and verified upstream reference with instructions, interaction and limitations. Production review rules unchanged. All 16 assertion syntax trees match, and every test function is byte-identical. Only tests/test_dependency_reuse_apply.py changed from 2b5773ce876681e740b2b65e4b6efa0cfd2bc097c2983052ad64f8f50d0f1c7c to 100c8e352ebaf9910d9711335835a3d06394b2795a245d0fc176a840689784a3. Refrozen before further work, 221 files with the same inventory method, SHA-256 687f35122ea4966d7e9a11018615f3f4e2b410017fbea53fca71656041d93f3e.


First focused GREEN after the approved refreeze, `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py --tb=short` exited 0 with 27 passes in 130.10 s. Both actual synthetic review records were pending with required decisions behavior and visual. No human acceptance was synthesized.


## Recovery and repeat verification

A second focused run after production review, `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py --tb=short`, exited 0 with 27 passes in 142.45 s. The 221-file refreeze matched. The comparison now limits the direct seed diff to published bundle paths, reopens the current compiler packets for comparison to the original receipt, checks the reviewer grant and preserves paths with spaces. It distinguishes recorded metadata-only completion from consumer integration. Review requirements and assertions unchanged.

The offline registered fixture exercises restarts with reopened services on real Git workspaces. For additional process isolation, ran `python -B <private-probe>/reopen.py <private-probe> first` then `python -B <private-probe>/reopen.py <private-probe> second` with the worktree virtual environment and tests on the import path. Both exited 0. First process 16168 released the lease after preparation and baseline. Second process 5836 acquired the lease, reopened the managed integration workspace, reconstructed the original policy, revalidated the decision and reconciled the saved baseline. No worker available and verifier configured to fail on replay. Proof e0dd80bab87f39c0a2659b5fc6d9da0d13983218ebb041adc3872401db4667fb stayed identical. Upstream complete, consumer ready, zero synthetic tokens. The probe exercised recovery only and issued no live authority.


The TDD and registered tests `uv run pytest -q tests/test_tdd.py tests/test_tdd_integrity.py tests/test_dependency_reuse_apply.py --tb=short` exited 0 with 39 passes. `python -B <private-probe>/interrupt.py <private-probe>` also exited 0. It interrupted the real fixture immediately before and after persisting dependency-decision. Both reopened the pending transaction with one baseline and one review, no prior worker, and unchanged accounting. After actual consumer integration an unexpected Git commit changing the reused output blocked the next verification with Unrecorded successor history. No final review or further verification was performed in that negative control.


`uv run pytest -q tests/test_dependency_reuse_apply.py tests/test_successor_handoff.py tests/test_successor_recovery.py tests/test_successor_writes.py --tb=short` exited 0 with 41 passes in 417.43 s, including the previously deselected handoff. The replay procedure and recovery stops are in docs/production-rehearsal.md.

## Inline specification review

Reviewed both deltas against the frozen controls and registered execution. This is maintainer self-review. Independent test and final reviews in the fixtures use synthetic providers.

| Capability and scenario | Evidence and result |
| --- | --- |
| Production contracts, consumer-only change | test_scoped_diff keeps A eligible for verification, G assigned for reintegration and H due for recheck. Read-only comparison of the parent draft also recognized the task, check and owner revision differences. |
| Shared feature attribution | test_block denies upstream, extra check, shared attribution, test changes and unknown inputs. Both plan digests and the exact changed IDs go to the trusted owner and independent review resolver. |
| Unsupported claims | test_block denies incomplete, stale, mismatched, unauthorized or unverified predecessor proofs. test_before_worker has zero provider work. |
| Ordinary planning | Legacy call in test_scoped_diff keeps the conservative result. Existing production successor and registered handoff suites pass. |
| Parallel TDD, both pass | test_ready_after_freeze and both test_registered cases select only G, including the control with consumer Red. No A workspace, worker call, grant, patch or accounting change. |
| Incomplete evidence | test_before_worker blocks failed, partial or unapproved cases. Existing TDD integrity checks reject skipped or ambiguous execution. Pinned review rejection and operational stops stay upstream of freeze. |
| Recover once | test_reconcile, separate-process lease recovery and both interrupted journal probes preserve the settled evidence. Loss, revocation or changed receipt prevents dispatch. |
| Drift after integration | test_reconcile rejects drift and byte-restoring foreign history. The additional post-integration control stopped before verification. |
| Final whole candidate | test_registered reaches pending human review after both tests and both units enter independent review. test_protected_finding returns rework. No synthetic human decision. |

No outstanding corrective requirement found. Parent live execution remains outside the offline checks.


## Inline quality review

Reviewed the two deltas first, then inspected production_successors, dependency_reuse, tdd, local_executor, executor, successor_writes, both frozen test modules and the host documentation. This was self-review.

- The host must authenticate attribution and independent review. The planner keeps conservative handling when no explicit binding exists. The initial implementation compared owned contents but could miss other source changes. The direct Git seed diff now confines changes to published bundle paths. The registered executor resolves both the compiler packet and the reviewer grant again. File comparisons use original paths and NUL-delimited Git names.
- The checkpoint stores the scope and the separately persisted evidence. Reconciliation requires the saved proof, current rights and the exact reviewed inputs. Full verification after consumer coding renews the scheduler's view of the dependency. Unexpected history fails closed, while the metadata-only completion route checks the recorded intent and approved parent.
- The existing delegated entry already invokes executor validation before the Apply grant, and dispatch already excludes completed units. Those two existing hooks were reused without editing delegated_apply.py or dispatch.py for this correction. The coordinator records a reasoned exception without a fictional patch or Green snapshot. Successor writes consume it only for the bound consumer.
- No new dependency, engine import, runtime contract format, ledger change or worker authority. The initial scope remains one upstream implementation and its one consumer with separate mapped tests. More complex graphs keep conservative handling. No live host was enrolled.

## Final Apply checks

All commands below exited 0. The environment used offline uv with dependency sync disabled, no live provider selection and fresh private short pytest directories. The long-running server was stopped by the discovery probe after the successful response.

- `uv run pytest -q --tb=short` passed 1,534 tests in 1,824.11 seconds, including the complete registered handoff, frozen review and recovery suites.
- `uv run langgraph dev --allow-blocking --no-browser --no-reload --port <private-port>` with local POST to `/assistants/search` returned HTTP 200 and listed unity_coder.
- `pnpm exec openspec validate reuse-verified-dependencies --strict` and `git diff --check` passed.
- All 221 frozen files match the authorized refreeze. All 22 worktree heads and indexes match the resume snapshot. Content differences are confined to the authorized review fixture, two reuse implementation modules, rehearsal instructions, this report and its task checklist. All 153 private usage files match the entry digest. Zero live dispatches. No commit, push, sync or archive.

Apply criteria met for this correction. The parent rehearsal remains open at 4.5. Live successor admission, execution, real review, owner decisions, delivery and M10 closure remain separate.



## OpenSpec Verify

| Dimension | Evidence | Result |
| --- | --- | --- |
| Completeness | Superpowers 5 of 5 artifacts, 14 of 14 tracked tasks, two added requirements across two existing capabilities | Pass |
| Correctness | All nine scenarios mapped above. Fresh focused tests exercised selective planning, registration, consumer-only writes, missing or changed proof, recovery and final review | Pass |
| Coherence | Existing admission, authority, freeze, journal and review boundaries remain in place. The ordinary scheduling path remains available when reuse is absent | Pass |

Reviewed src/unity_coder/core/production_successors.py:110 and dependency_reuse.py:16,44 against the planning delta. The current tests and evidence are rechecked at dependency_reuse.py:75,119, then local_executor.py:1316 records the exception at freeze. executor.py:74 checks restored scope and successor_writes.py:111 consumes the proof under the original assignment. The registered controls at tests/test_dependency_reuse_apply.py:129-197 cover the two baseline outcomes, missing evidence, restart, altered history and protected findings. The separate process and interruption probes are Apply evidence.

Fresh offline command `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py tests/test_production_successors.py --tb=short` exited 0 with 31 passes in 126.68 seconds. The 221-file refreeze matched. Strict change validation and `git diff --check` passed. The previous 1,534-test and graph results are from Apply.

No critical issues, warnings, suggestions or skipped corrective checks. Ready for sync and archive. This verifies the two-unit correction only. The parent rehearsal still needs live successor admission and execution, independent review and separate human decisions.
