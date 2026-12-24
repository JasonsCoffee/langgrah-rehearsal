# OpenSpec Verify — integrate-production-retention

| Dimension | Assessment |
| --- | --- |
| Completeness | All five superpowers artifacts and 18/18 tasks complete. Four added requirements, eleven scenarios. |
| Correctness | 4/4 mapped. All eleven scenarios reviewed. W1 concerns automated coverage of the final reconciliation step. |
| Coherence | Host service and portable policy use existing confinement, adapter identity, publication and reclamation patterns. No new dependency or execution authority. |

## Evidence

- Lifecycle registration, owner decisions and uncertain imports — src/unity_coder/production_retention.py lines 81–147, core/production_retention.py lines 21–54, production_controls.py lines 18–24 and scripts/verify_character_preview.py lines 497–534. tests/test_production_retention.py exercises fresh handoff, restart, repeated registration, shared dependencies, aliases and ownership uncertainty. The private fixture preserves the r3 rejection, r4 acceptance and outstanding media hold.
- Workspace loss, interrupted preservation and damaged storage — host lines 197–241 and 325 onward, tests/test_retention_recovery.py. Rechecked all 324 distinct vault objects and 400 restored files against the trusted package pin in verification.md. Verified original approval, 55 calibration inputs, three scene references, 36 receipts and full build with both prior trees denied by the process read hook. Used the existing restore without reissuing observations.
- Preview and conflicting references — host lines 148–196, core usage and tests/test_retention_cleanup.py plus catalog tests. Reviewed identical preview hashes, deduplicated physical totals, holds, live references and unknown ownership.
- Approved execution, stale selection and interrupted cleanup — host lines 242–324 and core/knowledge_policy.py lines 35–55. Reviewed the prior one-file receipt. No additional Pip cleanup. The interrupted synthetic fixture retained one four-byte removal. An in-memory check using that pending state rejected an unavailable survivor without a save, then reconciled the intact survivor as skipped and replayed the same receipt without duplicate credit. Guard and save were substituted for this probe, leaving the on-disk hold intact.

## Findings

No critical issues. One warning. No suggestions or skipped checks.

W1 — tests/test_retention_cleanup.py lines 47–68 stops at the restart hold. Add a frozen regression exercising Store.reconcile with real catalog persistence, reopen after reconciliation, replay the original plan without a second removal and verify unexplained disappearance stays held. The in-memory probe checks the decision logic only.

Fresh offline focused run passed 41 with 1276 deselected. All 195 frozen inputs matched. Strict change validation and both Git whitespace checks passed. The 1317-test run and graph discovery are prior Apply evidence. No new creative execution. Ready for archive with W1 noted. M08 still has separate integrated media verification.

