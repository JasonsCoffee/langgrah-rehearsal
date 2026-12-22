# Brainstorm

## Outcome and acceptance criteria

Close M03 W1 in HANDOFF.md phase 5. Under docs/engineering-requirements.md F1 and F2 and docs/loop-control.md, a trusted host must recover a new direct reservation after a crash and settle it once with authenticated evidence.

## Current evidence and constraints

The archived reconcile-execution-ledger/verify.md probe enrolled a run, reserved 20 input and 5 output without a binding, then recovered under lease. budget.py stores the empty default. settle rejects that value and treats a substitute as a conflict. All 20/5 remained held. ModelCalls already binds the complete request. Frozen admission, grant and reporting tests exercise omitted bindings.

## Alternatives and trade-offs

Requiring explicit binding everywhere breaks existing direct callers. Relaxing settlement would weaken evidence checks. Deriving a local accounting identity at admission preserves both interfaces and requires a trusted read path after restart.

## Decisions and assumptions

The owner requested a corrective proposal. The proposed compatibility choice is to derive only for new direct shared admissions with the empty default. Existing unresolved records retain their exposure.

## Open questions

None for this correction. Any historical migration needs a separate evidence and authority decision.
