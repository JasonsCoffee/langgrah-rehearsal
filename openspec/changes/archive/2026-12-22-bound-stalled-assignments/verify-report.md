# OpenSpec Verify — bound-stalled-assignments

2026-12-22. Ready for sync and archive. No critical findings, warnings, suggestions or skipped checks. This resolves the D4 warning in the archived compile-production-contracts report.

| Dimension | Result |
| --- | --- |
| Completeness | All five Superpowers artifacts present, 10/10 tasks complete, one modified requirement implemented |
| Correctness | All five scenarios covered. The original changing-label sequence stops before worker B with an actionable split and unchanged candidate, usage and ceilings |
| Coherence | One assignment-scoped progress decision in shared preflight. No new counter, authority, adapter dependency or budget reset |

## Scenario evidence

The relevant implementation is in src/unity_coder/core/assignment_sizing.py lines 32–70. The compiler uses it during planning at contract_compiler.py lines 162–166 and again at dispatch lines 242–258.

| Scenario | Passing tests |
| --- | --- |
| Distinguish local and excessive demand | test_assignment_sizing.py — test_local_and_split and test_dimension |
| Stop repeated truncation | test_bounded_repair and test_candidate_change_preserves_truncation_guard |
| Diagnostics change after approval | test_stalled_assignments.py — test_label_does_not_reset_stall and test_history_after_publication |
| Mixed unsuccessful outcomes | test_mixed_window_preserves_older_charges |
| Respect the current window | test_history_after_publication, test_candidate_change_preserves_truncation_guard and test_mixed_window_preserves_older_charges |

Fresh Verify ran `uv run pytest -q tests/test_production_planning.py tests/test_assignment_sizing.py tests/test_contract_compiler.py tests/test_production_checks.py tests/test_production_successors.py tests/test_contract_rehearsal.py --tb=short tests/test_stalled_assignments.py tests/test_game_design.py tests/test_design_sync_history.py tests/test_cycle_transition.py tests/test_ledger_grants.py -W error::pytest.PytestCollectionWarning` with 92 passes, exit 0. Strict change validation and git diff --check passed. A separate offline enumeration checked bounds 1 through 3, lengths zero through bound plus one, two candidate identities, distinct diagnostic labels and all sequences of stalled, failed, truncated and successful outcomes. All 5,339 decisions, split availability and usage totals matched expectations (774 blocked and 4,565 eligible). The 160-file freeze matched. The unchanged Apply candidate passed 1,118 tests and LangGraph discovery as recorded in verification.md.

## M05 exit

All 13 roadmap capabilities and six engineering criteria meet their M05 offline scope.

- ARC-002 and GDM-001 through GDM-005 cover synthetic specialist registration, source normalization, owner decisions and stable identities through edits and reordering. The archived retain-unresolved-design-identities verification resolved the GDM-004 warning. The human GDM-003 demonstration was accepted.
- PLN-001 through PLN-005 and VER-001/005 cover deterministic graph and contract generation, cycle and scope rejection, source-to-check traceability, frozen V1–V7 applicability and blocking checks. The archived compile-production-contracts evidence covers B1–B4 and the eight-unit successor with five preserved units, one revision, one reintegration and one recheck.
- D1 and D4 cover sizing, actionable splitting and bounded retries. Both diagnostic histories retain charges of 24 input and 16 output and permit zero additional B calls.

No unresolved M05 criteria. Evidence is offline. Live renewal, paid execution and subsequent milestones are outside this acceptance.
