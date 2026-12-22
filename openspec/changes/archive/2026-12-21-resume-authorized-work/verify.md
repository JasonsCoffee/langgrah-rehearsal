# OpenSpec Verify — resume-authorized-work

## Summary

| Dimension | Evidence | Result |
| --- | --- | --- |
| Completeness | Superpowers, all five artifacts readable, 24/24 tracked tasks, five added requirements and one modification | Complete checklist |
| Correctness | Six implementations located, 17 scenarios mapped in verification.md and exercised offline | W1 affects the stale worker, review interruption and incomplete evidence cases |
| Coherence | Existing stage driver, private records, authority, adapter boundaries and test freeze retained | Re-entry proof is incomplete for inconsistent checkpoints |

The Verify result qualifies the earlier Apply assessment. No critical missing implementation or task, one warning, zero suggestions and no skipped checks. Ready to archive the planning change with W1 recorded. **M03 remains open** until the recovery defect is corrected and verified.

## Implementation and scenario review

Paths below are relative to src/unity_coder. See verification.md for the full scenario-to-test mapping, baseline and normalized traces.

| Requirement | Source evidence | Checks |
| --- | --- | --- |
| Recovery reconciles durable execution effects | core/resume.py:40–111, core/executor.py:149–205, core/journal.py:50–86 | Five scenarios. Child process exits, repeated Git and verifier recovery, rival owner, review and terminal receipts. See W1. |
| Continue authorized work independently of the interface | cli.py:33–52, delegated_apply.py:174–224, core/resume.py:119–181, core/progress.py:36–38 | Two scenarios. Independent ticks, host waits, unchanged reads, corrupted checkpoint limits below. |
| Recover only owned execution resources | core/workspaces.py:127–165, core/local_executor.py:549–579, core/resume.py:17–29 | Three scenarios. Verified isolated reconstruction, refusal on conflicting ownership and queued verification under simulated pressure. |
| Separate local retry from paid replacement | core/resume.py:184–231, core/model_calls.py:69–156, core/budget.py:201–277 | Three scenarios. Preserved charges, uncertain holds, single-use owner intent, unchanged binding and protected admission. |
| Resume targeted repair | core/repair_evidence.py:112–155, core/local_executor.py:411–437 | Two scenarios. Ownership, disclosure, repeated observations and interrupted repair. |
| Select an eligible route before dispatch | core/provider_routing.py:32–78, core/model_calls.py:104–153, delegated_apply.py:194–202 | Two scenarios. Deterministic preference, subscription eligibility and revocation before transport. The trusted host supplies fresh route and resource observations. |

All six design decisions reviewed. The coordinator reuses the lease and blocking service boundaries. Host callbacks provide resource and authorization evidence. The offline tests cover synthetic subscription and verifier observations. No live provider, Unity, production renewal, new acceptance or release authority was exercised.

## Warning W1 — A changed checkpoint stage can bypass the required re-entry decision

In core/resume.py:65–88, a transition from ended to a plausible resumed stage is classified as current using the prior outcome and stage alone. The retirement check is conditional on the field being present. core/resume.py:136–180 only runs operational reconciliation while the current stage is ended. cli.py:45–51 likewise consumes review only from ended. An unreconciled active result can therefore coexist with a new service operation.

Two private offline probes used tests/test_executor_graph.py fixtures and an active lease. No frozen files changed.

1. Finish prepare with an operational result as in test_operational_stop_needs_bound_proof. A normal worker waits for the owner. Change only the saved stage from ended to prepare. Inspection returns current. With general stage authorization and a one-step bound the worker calls v1-step2-prepare and reaches red. The original result.json remains, with no reconciliation proof.
2. Reach awaiting_human_review and change only ended to repair. Inspection again returns current. The synthetic service receives v1-step8-repair without review.json. It then waits because the fixture cannot complete repair. This demonstrates service entry, not successful repair, approval, delivery or a paid call.

Freeze both cases and require zero service calls and no mutation on inconsistent state. Validate the matching terminal result, retirement intent or archived result and decision evidence before re-entry. Preserve valid crash recovery on each side of the retirement writes in core/executor.py:155–166. Include genuine operational proof and authenticated review controls. Rerun F1, H2 and the M03 demonstration before closure. Do not treat the ordinary stage grant as proof of reconciliation.

## Verification evidence

The 39-path implementation fingerprint still matches the 910-pass Apply run in verification.md. All 17 frozen inputs matched. Fresh `uv run pytest -q tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py --tb=short` exited 0 with 50 passed in 66.57 seconds. The additional probes above expose a case absent from that suite. Strict change validation and git diff --check passed.

The earlier ledger and direct-binding correction remain intact. F2–F6 and J2 retain their scoped offline evidence and policy restrictions. The normal restart controls in F1 and H2 passed, but the negative re-entry case failed. EXE-002, EXE-004 and EXE-005 therefore need corrective evidence. Archive records the reviewed work without declaring the milestone complete.
