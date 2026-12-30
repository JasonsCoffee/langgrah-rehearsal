# Brainstorm

## Outcome and acceptance criteria

M10 task 5.1 needs a truthful account of a restart followed by owner revisions. Under HANDOFF.md, docs/implementation-roadmap.md and docs/production-rehearsal.md, preserve the original interruption and demonstrate an authorized path to the reviewed completion. Reject gaps and keep the single-run case working.

## Current evidence and constraints

The original rehearsal remains active. In a read-only control, the three settled operations from greet3 at steps 1, 3 and 5, checkpoint a784e959 and an equal copy of that normalized observation reached journey with the actual greet5 Verify proof. It raised Unreconciled restart. The copy isolates a predicate and cannot prove a restart. The guard in src/unity_coder/core/rehearsal.py compares the restart run to the final proof run. Both reopen and assess in scripts/production_rehearsal.py call it. tests/test_rehearsal_journey.py models one run.

The ledger groups greet1 through greet3 as sources for greet4, then greet4 for greet5. A shared budget alone cannot select the actual parent.

## Alternatives and trade-offs

Relabeling the checkpoint breaks attribution. Accepting any retired source admits unrelated attempts. Select an explicit predecessor per revision and corroborate it with the shared ledger, frozen inputs and retained decisions. This adds read checks while preserving existing runtime authority.

## Decisions and assumptions

The owner requested a proposal only. Assume trusted host readers can reopen retained evidence. Missing evidence blocks assessment. No new work or approvals are implied by historic decisions.

## Open questions

None for scope. Whether the private history is sufficient remains an evidence check during Apply.
