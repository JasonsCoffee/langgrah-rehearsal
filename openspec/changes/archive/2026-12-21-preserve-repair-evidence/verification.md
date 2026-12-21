# M02 repair evidence verification

## Baseline

git rev-parse HEAD returned 7021ead3e481d127bc075d61ae5781e2259c5d9c on codex/preserve-repair-evidence. git status --porcelain -uall contained only six new planning files for this change. The private manifest compares branch, HEAD, logical index, pending status and content hashes across the 13 other worktrees (39 pending paths). All matched the pre-proposal snapshot. Rollback uses an isolated checkout at this commit after stopping dispatch and reconciling outstanding effects. Preserve usage, authority and evidence. No cleanup of prior worktrees.

## Frozen inputs

uv run pytest -q tests/test_repair_evidence.py tests/test_repair_dispatch.py tests/test_repair_reviews.py tests/test_repair_convergence.py --tb=short exited 1. All 19 cases collected. 16 failed, 3 passed. The fresh Python child delivered {"gate": "compile", "failed": []} to the transport. Missing coordinates, finding history, grouping and final protection also failed as expected. Freeze before any production edits. SHA-256 follows.
- tests/test_repair_evidence.py 44A2CD72C27CC9A6D9155E1B68BD05353619D6A495C0A54D97D35E584E025711
- tests/test_repair_dispatch.py E9CD75054E4CABEBD9559312FAC92D71BDFA0F8044748A885287728F18B322ED
- tests/test_repair_reviews.py 04B935E21E8276DB6170F66347FC97DB0A52E8C70AE0A4095C17A650A7622638
- tests/test_repair_convergence.py 78337B396FD89EAD83EFA6A86A811FD7D0DBC04149FFBCDAF47C77EA059A69FB
- tests/fixtures/repair_evidence/originals.json C2672FCF4AEC7527CC7BA09461CCBC4B9E811F37E6EE16950F4ADD04CA761C85

## Evidence path

uv run pytest -q tests/test_unity_transport.py tests/test_verification.py tests/test_repair_evidence.py --tb=short exited 1 with 33 passes and the two pending archive cases, then exited 0 with 35 passes after implementing the archive.
uv run pytest -q tests/test_repair_dispatch.py tests/test_authority_disclosure.py tests/test_model_coding_workers.py tests/test_production_effect_recovery.py --tb=short exited 0 with 17 passes.

C1. The original compiler fixture and the decoded Coder transport after restarting Python agreed on E42, Runtime/Script/Queue/DinerState.cs, Move, line 1, column 4 and the full two-line message including quotes and Chinese text. The failed test list was empty. The excerpt was implemented and the recheck was recompile. The request included the verified candidate, request selection, requirement and owned scope. No Judge rationale was used. One fake call charged 8 input and 2 output.

C2. Synthetic assertion, region and timed frame references resolved for the pinned revision. Restricted optional media was omitted and required denial, corruption or revision mismatch stopped access. The earlier authority spies rejected unauthorized bytes without a transport call.
C3. The shared fixture retained U1-state as contract and U2-system as implementation on one finding. Preparation rejection implicated only U0-tests. Operational failure left attempts unchanged. Final and human repair sources remained identifiable.

## Review evidence

uv run pytest -q tests/test_repair_reviews.py -k 'group or independence' --tb=short passed three selected cases. The following commands exited 0.

- uv run pytest -q tests/test_repair_reviews.py tests/test_budget.py tests/test_authority_dispatch.py tests/test_recovery.py --tb=short passed 35 cases.
- uv run pytest -q tests/test_repair_convergence.py tests/test_final_review.py tests/test_authority_review.py --tb=short passed 21 cases.
- uv run pytest -q tests/test_repair_convergence.py tests/test_loop_control.py tests/test_local_executor.py --tb=short passed 27 cases.

JDG-001 and C4. One grouped request answered two compatible questions. Missing, repeated and extra keys failed. Different gates, access or risk split requests. Deterministic optional work was skipped. A documented dispute selected a distinct review. Two concurrent contenders left only one 40/30 reservation against 100/80. Final used 60/50 once across replay and settled at 10/10, leaving 50/40 total including the unknown first hold. The third Judge call was refused.
JDG-002. With complete original material, four unsafe sessions produced zero sends and no charges. Only the independent session dispatched. Existing authority review cases verified the private reader audit and mutation denial.
JDG-003. The restarted transport comparison above covers the actual recipient. JDG-004. Duplicates and preferences separated from the one new mandatory issue. Technical conflicts route to the Architect, creative and scope conflicts to the human. Stall and retry limits remain active.


## Scenario review

The four frozen modules passed 19/19 before and after refactoring with all five hashes unchanged. The inline review covered the scenarios in spec order.

1. Compiler restart matched the decoded request in C1.
2. Two diagnostics differed. Recurrence on a new candidate retained issue identity and both occurrences.
3. Synthetic media resolved locally. Review found that additional originals still needed projection into the actual request.
4. Corruption and restriction checks passed locally. Recheck authorization when projecting additional evidence.
5. Shared responsibility retained both classes. Narrow assertion messages for unrelated test owners.
6. Only the test author received preparation feedback. Frozen changes remain a planning concern.
7. Final and human sources remained distinct. Operational interruptions consumed no attempt.
8. Compatible questions grouped with exact keys. Bind replay to the original verification content as well as the candidate.
9. Ledger contention and replay matched the C4 totals above.
10. Independent review and separate human acceptance were exercised in the earlier authority change. Recheck all authority modules in the full suite.
11. Duplicate, mandatory and optional observations left one blocker.
12. An additional offline adjudication and replay probe produced one mock send at 9 input and 2 output. Technical disputes went to the Architect and creative decisions to the human.
13. Stall, regression, restoration and exhaustion checks passed. No fresh budget followed escalation.

Reviewed the archived enforce-production-authority verification for role, grant, disclosure, decision and steering boundaries. The open implementation findings above belong to task 4.2.



## Caller review and recheck

The second review bound question receipts to the verification digest and checked the occurrence and candidate against each finding reference. Test messages are matched to the exact failed test before routing. Ambiguous multi-test messages stop for attribution. Additional originals now use explicit host references and current recipient rights. A synthetic probe through LocalExecutionServices and ModelCodingWorkers blocked required access at 0/0, omitted optional motion, then delivered three original values matching the fixture, their digests and reproduction text in one fake request at 8/2. The outgoing evidence list excluded private archive paths. Reversed assertion messages arrived under their own tests.

Reviewed durable call guards, authority and ledger acquisition, unknown holds, grouped result identities, retry history and final receipts. The ledger guard serializes capacity and admission. Authority does not remain locked during model I/O. Repeated final reservations reuse the same identity. The four frozen modules passed again, 19/19 in 55.49s, with all five hashes intact. No dependency or contract format change.



## Integrated exit evidence

Python 3.12.16, uv 0.13.9 and pinned OpenSpec 2.0.0. Ran uv sync --frozen and uv run pytest -q with offline dependency resolution, short isolated test roots and provider credential variables removed. All 804 tests passed in 848.60s. One pre-existing PytestCollectionWarning concerns the imported TestResult dataclass in tests/test_human_review.py.

uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> returned HTTP 200 for assistant search with unity_coder. Stopped the verification server and confirmed the listener closed. pnpm exec openspec validate preserve-repair-evidence --strict and git diff --check passed.

The uncommitted implementation over the baseline has 19 modified or new files under src, tests and docs. SHA-256 of the manifest is afd078699eedab900042277c96469b2265644cf70cbcf75f4b69253d910b4f8f. Sort unique Git paths and concatenate one line per file with lowercase SHA-256 of working bytes, two spaces, Git path and LF. OpenSpec records are excluded. HEAD and logical index remained unchanged. All 13 other worktree snapshots matched, including 39 pending paths. Only task checkboxes changed among the six original planning files.

### Authority regressions and redacted access audit

The full run includes the following earlier checks. See the archived enforce-production-authority verification for the original owner decision.

- AUT-001 covers role boundaries, owned edits, foreign and frozen refusal and denied unbound hosts.
- AUT-002 covers grant contention, replay, revocation and retained unknown reservations.
- AUT-003 covers destination, upstream rights, required evidence and optional withholding.
- AUT-004 covers the previously accepted offline demonstration and the repeated partial approval, changed candidate, separate decisions and scoped transfer tests. The prior approval applies only to that demonstration.
- AUT-005 covers status, pause, reconciliation, cancellation and unaffected work.

JDG-002 audit from test_independent_originals_and_mutation_denial shows reader, session-2, model-judge, independent and read-only. The request carried criteria, spec, evidence and candidate. Optional author notes were omitted. Required restricted capture failed. Write, test edit, acceptance and release were denied. No private content is reproduced here.

Together with the JDG-001, JDG-003, JDG-004 and C1 through C4 traces above, these results satisfy the M02 offline exit checks. Media and model responses were synthetic. Live captures remain due at M08. No paid provider, live engine, delivery or release was exercised. Recovery and renewal work remains scoped to M03. Apply leaves the change open for separate OpenSpec Verify and archive.



## OpenSpec Verify

This review supersedes the earlier exit assessment for scenario 13. The tested 19-file manifest and five frozen hashes matched. The four repair modules passed again, 19/19 in 46.88s. The earlier 804-test result and graph discovery apply to this same implementation.

| Dimension | Result |
| --- | --- |
| Completeness | All five artifacts and 21 of 21 tracked tasks complete. Five added requirements located. |
| Correctness | Five requirements mapped. Twelve scenarios supported and one partially satisfied. |
| Coherence | Private storage, authority, guarded admission and adapter separation follow existing patterns. Decision 4 has a rollback gap. |

Implementation references below are relative to src/unity_coder/core. Scenario numbers follow the delta in order.

| Requirement | Evidence |
| --- | --- |
| Preserve actionable findings (1–2) | repair_evidence.py:86–110 and local_executor.py:344–405. test_repair_evidence and test_repair_dispatch cover occurrences and the restarted compiler payload. |
| Deliver only verifiable evidence (3–4) | repair_evidence.py:49–83 and 112 onward, local_executor.py:406–420. Synthetic transport probe above complements test_mixed_sources_and_tampering and authority disclosure tests. |
| Attribute and route repairs per unit (5–7) | local_executor.py:676–713 and 799–904. test_review_shared_routing, test_repair_dispatch and preparation tests exercise shared blame, interruption, author and review feedback. |
| Select independent reviews by need (8–10) | review_policy.py:22–45, local_executor.py:641–674 and budget.py:98–161. test_repair_reviews and test_authority_review cover grouping, capacity, refusal and human decisions. |
| Bound follow-up and disputes (11–13) | review_policy.py:47–66, local_executor.py:603–639 and 715–797, loop_control.py:76–113. test_repair_convergence and the adjudication probe cover triage, routing and policy limits. See warning below. |

**One warning, no missing requirements or incomplete tasks.** Scenario 13 requires restoration on regression. In a supplementary offline probe the first final review returned one blocking issue. Calling the same executor's final review again with a second issue produced restore_retry from RetryPolicy.evaluate, zero calls to the observed effects.apply and next stage code. The probe isolated the handler using the same verified input. The mechanical failure path at local_executor.py:690–700 restores files. The final and human handlers at lines 780–797 and 815–826 only inspect classification. The frozen policy test checks the action value alone.

Follow up with frozen executor tests covering both review paths on revised candidates, first and second regressions and replay. Require the correct owned snapshot to be restored through the authorized durable effect before retry or escalation. Keep history and accounting intact. M02 remains open on that check. This archive records the owner's sync and archive instruction and grants no exception to the requirement.

