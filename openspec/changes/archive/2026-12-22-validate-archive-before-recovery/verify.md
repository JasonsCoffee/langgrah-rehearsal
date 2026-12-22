# OpenSpec Verify and M03 closure

Change `validate-archive-before-recovery` on codex/reconcile-execution-ledger, 2026-12-22.

| Dimension | Result |
| --- | --- |
| Completeness | Five superpowers artifacts, 15/15 tasks, one modified execution-lifecycle requirement and 15 scenarios reviewed. |
| Correctness | The requirement is implemented. All 15 scenarios have offline coverage. The original W3 probe and four additional controls passed. |
| Coherence | Shared validation, callback rechecks and independent process fixtures follow the design. Existing ownership, record formats and lock ordering are preserved. |

All checks passed. Ready for archive. No critical issues, warnings, suggestions or skipped OpenSpec checks. This was an inline review.

## Requirement and scenario evidence

The scenario table in verification.md maps each case to tests. Paths below are relative to src/unity_coder/core unless specified.

- Scenarios 1–7 use transitions.py:52–123,146–233 and executor.py:225–275. The W1 suite refused invalid stage edits, conflicting decisions and terminal restarts. Authenticated review selected only its authorized successor. Recovery retained one effect across retirement interruptions.
- Scenarios 8–11 use resume.py:50–106,112–194 and budget.py:264–277. The W2 suite preserved both ledgers on refusal. Valid uncertain exposure remained fully reserved. Later drift retained verified charges without a successor.
- Scenarios 12–15 use transitions.py:125–165, executor.py:51–62,225–275, resume.py:125–193 and src/unity_coder/cli.py:34–58. The W3 suite checked current and later cycles, pending publication, callbacks, exact archive reuse, direct reconciliation, review and inspection. Complete result comparison distinguishes field types while allowing formatting differences. A missing archive before first retirement cannot excuse a missing active receipt.

The separate offline uv run python - probe exited 0. With an archive for another candidate, the worker preserved the ended checkpoint, all file bytes and either 20/5 active or 0/0 clear. Neither conflict invoked authorization or services. Matching evidence retained an unknown 20/5 hold or advanced to red with one preparation effect. Duplicate keys, a different run, missing active receipt and revoked retry authority all waited without changing bytes or entering services.

## Verification results

The 46-path SHA-256 c35050c996f40b74b70ba9cbc12e557dbe5106c9f05d102ac3b1e4ce7048cb3a, all 23 frozen hashes and all 15 worktree snapshots matched Apply at the start of Verify. The unchanged candidate's full offline result carries forward from verification.md with 994 passes and one existing TestResult collection warning. Fresh commands exited 0.

- uv run pytest -q tests/test_archive_before_recovery.py tests/test_operational_ledger_recovery.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short passed 148 in 111.05s. All three normalized restart comparisons independently reproduced the digests in verification.md.
- uv run pytest -q tests/test_ledger_admission.py tests/test_ledger_binding.py tests/test_ledger_grants.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_settlement.py --tb=short passed 40 in 15.33s. This includes binding tests also present in the integration command.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> returned unity_coder through local HTTP 200 discovery. Listener closure confirmed.
- pnpm exec openspec validate validate-archive-before-recovery --strict and git diff --check passed.

## Milestone decision

M03 is closed for the offline scope of docs/implementation-roadmap.md upon verified sync and archive of this change. This assessment resolves the open W3 qualification in authorize-before-ledger-recovery and retains the earlier binding, W1 and W2 corrections. The historical reports remain unchanged.

| Roadmap scope | Acceptance |
| --- | --- |
| EXE-002/004/005, F1/F2/H2 | Met through durable evidence, explicit reconciliation, exclusion of rival workers, conservative holds, late settlement and restart comparisons above. |
| EXE-003, F6 | Met through targeted repair, owned workspace recovery, resource deferral and preservation of conflicting user work. |
| RES-001/004, F3/F4/F5 | Met through shared limits, protected final review, replay-safe extensions, forecasts and allowance reporting. Successor renewal remains simulation only under D-33. |
| RES-002/006, J2 | Met through eligible subscription routing, denied unauthorized fallback, attributed accounting and explicit unavailable telemetry. |

No outstanding offline acceptance gap found. This assessment relies on a trusted host and exclusive lease. It grants no production renewal, live dispatch, release or publication authority. The candidate remains uncommitted on the M03 worktree.
