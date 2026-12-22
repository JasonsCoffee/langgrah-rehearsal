# OpenSpec Verify for reconcile-execution-ledger

| Dimension | Result |
| --- | --- |
| Completeness | All 5 superpowers artifacts complete, 21/21 tasks and 5 added requirements mapped. |
| Correctness | All 16 scenarios reviewed against the scenario table in verification.md and the frozen ledger tests. One recovery edge case remains. |
| Coherence | Shared guard ordering, storage, explicit grants, offline successor calculation and read-only reporting follow the five design decisions. The direct reservation interface permits incomplete evidence. |

## Implementation evidence

Paths below are relative to src/unity_coder/core. The matching test modules live in tests.

- Shared admission and final protection use budget.py:105–209 and execution_ledger.py:120–228. See test_ledger_admission.py.
- Usage and proof handling use model_calls.py:43 onward and budget.py:210–250,297–324. See test_ledger_settlement.py.
- Amendments and renewal boundaries use execution_ledger.py:229–291, coder_extension.py:101–165 and ledger_report.py:89 onward. See test_ledger_grants.py. Renewal remains simulation only.
- Forecasts, resource attribution and transfers use ledger_report.py:6–88 and execution_ledger.py:229–291. See test_ledger_reporting.py and test_ledger_admission.py.
- Recovery and compatibility use execution_ledger.py:30–114,292 onward and budget.py:251–265. See test_ledger_restart.py.

The implementation fingerprint still matches the 846-test Apply run. The six frozen hashes matched. The union of the six targeted groups in verification.md passed again with 125 tests in 87.05 seconds. Strict change validation and git diff --check passed.

## Warning W1 — Missing binding prevents owner settlement

A private synthetic probe used the default empty binding in budget.py:131–162, reserved 20 input and 5 output, then recovered with the matching lease. Settlement in budget.py:220–249 rejected an empty binding as incomplete and a supplied binding as conflicting. The run remained waiting with the full hold. The ModelCalls path supplies a digest. Direct hosts should supply a stable nonempty binding on every enrolled request.

Before integrating resume-authorized-work, freeze a regression for direct enrollment, crash and authenticated settlement. Require a nonempty binding at shared admission or derive a durable identity that the owner can recover. Preserve existing unresolved holds for explicit review.

No critical issues, one warning, no skipped checks. Ready for archive with W1 recorded. M03 remains open.
