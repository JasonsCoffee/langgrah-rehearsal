# OpenSpec Verify — validate-resume-transitions

## Assessment

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, 5/5 artifacts, 16/16 tracked tasks, one added execution-lifecycle requirement |
| Correctness | Seven scenarios reviewed. The two W1 stage-only probes now stop before effects. W2 remains for the combination of an operational stop and an open shared reservation. |
| Coherence | The shared validator and guarded retirement follow the design. W2 is an ordering exception to design decision 3. |

No critical omissions, one warning, no suggestions or skipped checks. Ready to archive the planning record with W2 documented. **M03 remains open.** The earlier ledger binding correction and W1 stage-only fix remain verified. No changes to production code or frozen fixtures during Verify.

## Scenario evidence

Source paths relative to src/unity_coder. See verification.md for the original control traces and scope.

- Operational stage changed without reconciliation. core/transitions.py:125–206 and core/resume.py:90–97 reject the missing decision link before budget recovery. tests/test_resume_transitions.py:66 exercises worker, CLI and direct entry.
- Pending review changed to a work stage. cli.py:33–52, delegated_apply.py:190 and core/executor.py:70–78,171–195 validate before work. The same test covers repair, rework and finalization without a decision.
- Evidence belongs to a different transition. core/transitions.py:30–123 verifies the operation, result, candidate, decision, evidence and successor. tests/test_resume_transitions.py:84,130 cover conflicting or missing evidence and revoked permission after issuance. W2 concerns the earlier interval before issuance.
- Authorized operational recovery. core/resume.py:49–74,123–131 and core/executor.py:252–262 bind the retry. tests/test_resume_transition_recovery.py:26 confirms the original 25/10 reservation survives.
- Authenticated review selects the successor. core/executor.py:222–243 checks the review and core/transitions.py:37–78 binds it. tests/test_resume_transition_recovery.py:52 exercises all three routes with doubles. The matching Apply suite also exercised tests/test_executor_review_resume.py.
- Crash during retirement. core/executor.py:154–195 and tests/test_resume_transition_recovery.py:26 exercise the control and nine process cuts with two fresh reconnects and independent effect markers.
- Incomplete history or final outcome. core/transitions.py:89–112,125–206 and tests/test_resume_transitions.py:75,84 cover forbidden terminal exits and historical mismatch. No authority backfill.

## Warning W2 — Ledger recovery precedes operational proof and retry authority

A private offline probe used the executor and stopped fixtures from tests/test_executor_graph.py and tests/test_resume_transitions.py. After an operational stop at prepare, enroll the shared ledger and reserve 20 input and 5 output for U1-state without dispatch. Invoke run_worker with a one-step bound and permission for ended. Compare snapshots and record which stage permissions were queried.

| Recovery input | Permission queried | Reservation before and after | Service calls |
| --- | --- | --- | --- |
| No recovery object | ended | active to active | 0 |
| Evidence bytes differ from supplied hash | ended | active to unknown | 0 |
| Permission would deny prepare | ended | active to unknown | 0 |
| Matching proof and permission | ended | active to unknown | 0 |

In all cases the full 20/5 remained reserved. In the last three cases the run budget and shared execution ledger changed. The worker waited for held usage without checking prepare or the supplied proof. No paid request, lost charge or unauthorized service execution was observed.

core/resume.py:105–131 checks for a recovery object, then calls budget.recover before checking retry authority and proof. core/budget.py:264–277 correctly preserves unresolved exposure when authorized to reconcile. The gap is in when the caller initiates that mutation. This fails the unchanged-accounting refusal requirement and the ordering in design.md section 3. It qualifies the earlier Apply assessment for EXE-004 and the negative F1/H2 cases.

Freeze the four cases above. Require a read-only check of the original operation, candidate, proof and current retry permission before ledger mutation. Preserve valid ledger reconciliation and mandatory waits for uncertain usage. Publish no decision on refusal. Revalidate before successor entry and compare both ledger files and service counts across reconnects. Rerun the M03 gates before closing the milestone.

## Verification scope

The 43-path SHA-256 manifest ecc28cdae5d7422bfc258a4c0ae00972443032d67fd214bf8c422d93c3e85906 and all 20 frozen hashes matched the previous 952-pass Apply run. The full suite and graph discovery are carried forward from that identical candidate. Fresh command `uv run pytest -q tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short` exited 0 with 106 passes in 88.80s. The supplemental four-case probe ran separately via offline uv run python - and exited 0. Strict change validation and git diff --check passed. No live integration or approval was inferred.
