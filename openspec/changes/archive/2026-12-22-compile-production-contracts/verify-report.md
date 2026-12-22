# OpenSpec Verify — compile-production-contracts

## Decision

Archive the completed planning change with one warning. M05 remains open. This review supersedes the D4 conclusion in verification.md. The other offline results stand.

| Dimension | Result |
| --- | --- |
| Completeness | Five artifacts complete, 24 of 24 tasks checked, eight requirements and 20 scenarios mapped |
| Correctness | Seven requirements satisfied, one partially satisfied (Size and bound assignments). Zero critical findings, one warning |
| Coherence | Specialist resolution, graph construction, sizing, compilation, successor planning and verification follow the design except for the progress check below |

## Warning — D4 / PLN-003

In `src/unity_coder/core/assignment_sizing.py` lines 52–61 the no-progress check groups attempts by both candidate and failure label. A diagnostic change can therefore reopen an unchanged assignment. The frozen `test_bounded_repair` covers stable labels.

Using the synthetic journeys fixture, publish an approved bundle and give B two stalled attempts at the configured bound. Keep the candidate unchanged, input 12 and output 8 per attempt. Vary only the diagnostic labels.

| Labels | Expected | Observed at assessment and compiler dispatch |
| --- | --- | --- |
| x, x | Block | no-progress, split proposed, zero callbacks |
| x, y | Block | No denial, dispatch included B |

Both probes used local callbacks. No paid request was sent. Freeze a regression for changing diagnostics at both boundaries. Track progress against the assignment and candidate, require evidence of an authorized changed approach before retrying stalled work, and preserve charges, ceilings and the verified candidate. Recheck the split proposal and dispatch denial before closing M05.

## Evidence

Fresh Verify passed strict change validation and 84 focused tests including design history, cycle transitions and ledger grants. All 159 frozen files matched. Apply recorded 1,110 passing offline tests and LangGraph discovery of unity_coder. See verification.md for the full rehearsal and evidence. Successor renewal was simulated. No live D-33 reset was enabled.

Within `src/unity_coder/core/` the implementation maps as follows.

| Implementation | Coverage |
| --- | --- |
| specialists.py lines 21–45 | ARC-002 role resolution |
| production_graph.py lines 10–103 | PLN-001 and PLN-002 journeys, ownership, dependencies and critical path |
| assignment_sizing.py lines 10–70 | PLN-003 and D1 sizing, partial D4 retry control |
| contract_compiler.py lines 22–105 and 125 onward | PLN-004 canonical compilation, publication and dispatch |
| production_successors.py lines 17 onward and cycles.transition_cycle | PLN-005 and B1–B4 compatibility, selective reuse and recovery |
| production_checks.py lines 22 onward | VER-001 and VER-005 frozen checks and blocking verdicts |

## Scenario coverage

The named cases passed. The additional probe above exposes a gap in the repeated-attempt scenario.

| Scenario | Test evidence |
| --- | --- |
| Register a synthetic discipline | test_specialist_resolution |
| Isolate unavailable or ambiguous matches | test_specialist_resolution |
| Share a foundation | test_journey_shared |
| Reject untraceable work | test_journey_denials |
| Prepare parallel work | test_journey_shared |
| Reject unsafe integration | test_journey_denials |
| Distinguish local and excessive demand | test_local_and_split and test_dimension |
| Stop repeated truncation | test_bounded_repair |
| Reproduce and load | test_canonical_round_trip |
| Refuse incomplete or altered inputs | test_missing_grant, test_changed_bundle and test_missing_checks_or_unsafe_output |
| Classify the intervention | test_compatibility_classify |
| Reuse selectively | test_compatibility_closure and test_contract_rehearsal |
| Widen uncertain impact | test_compatibility_closure |
| Recover one authorized transition | test_compatibility_recovery |
| Deny invalid successors | test_revision_refusal and test_compatibility_recovery |
| Inspect the frozen plan | test_freeze and test_missing_grant |
| Reject altered verification | test_freeze and test_changed_bundle |
| Aggregate mixed verdicts | test_blocking |
| Preserve an authorized alternative | test_authorized_exclusion_and_manual |
| Recheck before acceptance | test_repair_and_final and test_contract_rehearsal |
