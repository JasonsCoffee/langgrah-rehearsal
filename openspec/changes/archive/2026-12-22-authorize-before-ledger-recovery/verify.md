# OpenSpec Verify for authorize-before-ledger-recovery

| Dimension | Assessment |
| --- | --- |
| Completeness | All five superpowers artifacts readable, 15/15 tracked tasks, one modified requirement located. |
| Correctness | All 11 scenarios mapped to the tests in verification.md. W2 passes. A pre-existing archive conflict violates the different-transition scenario. |
| Coherence | The four design decisions are reflected in the split checks, leased accounting, guarded publication and frozen process tests. W3 qualifies the stop check. Existing naming, private storage and stack boundaries are preserved. |

No critical issues, one warning, zero suggestions and no skipped checks. Ready to archive this change with the finding recorded. **M03 remains open.** The finding qualifies Apply's EXE-004 and F1/H2 assessment.

## Evidence

Paths below are relative to src/unity_coder/core. The first seven scenarios use transitions.py:52–211 and executor.py:132–169,214–262. test_resume_transitions exercises edited stages, conflicting decisions, review drift and terminal history. test_resume_transition_recovery checks each authenticated successor and interrupted retirement. test_operational_ledger_recovery covers the four additional scenarios through resume.py:50–106,129–186 and budget.py:264–277. The owner sees a detached request once per attempt, outside accounting locks. The worker checks stage permission and proof before accounting and checks again before committing the transition.

Replayed the four W2 fixtures from validate-resume-transitions with offline uv run python -. Missing recovery, changed proof and revoked preparation left all files identical and 20/5 active. Valid recovery alone changed the two ledgers and preserved 20/5 as unknown. All four waited with zero service calls. The tests also preserved verified 5/1 usage on later cancellation or drift. Repeated settlement and two fresh reconnects produced a single effect. Both normalized comparisons reproduced the digests in verification.md.

## Warning W3 — archive conflict before retirement

On an isolated stopped preparation fixture from test_operational_ledger_recovery, copy the current result to resumed-results/step1.json under the run folder **before** calling run_worker. For the conflict variant change only the archived candidate_revision to other. Keep valid owner proof for baseline, a held lease, all stage permissions and limit 1. Repeat with an unmatched 20/5 reservation and with no reservation. Observed using a separate offline uv run python - probe.

| Existing archive | Reservation | Observed outcome | Service calls |
| --- | --- | --- | --- |
| Exact | Active | Owner wait, both ledgers updated to unknown with 20/5 held | 0 |
| Different candidate | Active | Same two writes despite contradictory result evidence | 0 |
| Exact | None | Reused archive, preparation advanced to red | 1 |
| Different candidate | None | Waited after writing reconciled proof, transition and prepare checkpoint | 0 |

transitions.py:125–140 skips the current ended step until a successor exists. executor.py:132–136 validates the active result. resume.py:56–74 checks proof and transition receipts but misses the archive for this still-stopped step. The existing test_contradictory_retirement archive case creates the conflict after resume_operational. Here the conflicting file already exists before authorization. The later guard blocks service entry too late to preserve accounting or the original checkpoint. No charge was lost and no paid service ran.

Freeze the four cases above in a corrective change. Validate any existing archive for the stopped operation against its exact result before accounting and again before publishing a decision, including changes during callbacks. Cover shared operational and review entry paths, exact reuse, absent archives and crash recovery. Require unchanged files on initial conflict and retention of legitimate charges on later drift. Rerun the M03 gates before closing.

## Candidate and scope

The 45-path fingerprint ab47d39d0d5f1bb441d9207470c3a757e919fb82aac6371235ca029683acc861 and all 22 frozen pins match Apply. The identical candidate's full offline result carries forward at 972 passes with one existing TestResult collection warning. Fresh checks exited 0.

- uv run pytest -q tests/test_operational_ledger_recovery.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short passed 126 in 99.92s.
- uv run pytest -q tests/test_ledger_admission.py tests/test_ledger_binding.py tests/test_ledger_grants.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_settlement.py --tb=short passed 40 in 15.59s.
- uv run langgraph dev --allow-blocking with local discovery returned HTTP 200 and unity_coder. The probe closed its listener.
- pnpm exec openspec validate authorize-before-ledger-recovery --strict and git diff --check passed.

The ledger, binding, routing, resource, reporting and repair controls remain green. D-33 remains simulation only. No live integration, spending, production renewal or release approval is inferred.
