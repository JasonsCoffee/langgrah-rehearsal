# Brainstorm

## Outcome and acceptance criteria

Close the remaining M02 review work from docs/implementation-roadmap.md. Apply Q8 and Q9 of the approved next-generation design and JDG-001, JDG-003 and JDG-004 in docs/framework-capabilities.md. Prove C1 through C4 in docs/engineering-requirements.md at the offline boundary. Preserve the archived authority checks including JDG-002.

The decisive observation is what an authorized repair worker receives after restart. Require original evidence, correct recipients and a bounded path back to independent review.

## Current evidence and constraints

At 7021ead, evaluating the feedback expression in core/local_executor.py line 542 with a compile violation E42, src/a, bad operand and no failed tests produced only `{"gate": "compile", "failed": []}`. This reproduced the projection loss in isolation. The verifier retains violations and the Judge sees their fields. The shared feedback string reaches coding_workers.py without those fields. Violation currently lacks separate line and column fields. Final review, human feedback and test preparation also use distinct formats.

## Alternatives and trade-offs

Sending the full transcript costs tokens and risks disclosing private notes. A Judge summary can lose diagnostic detail. Prefer immutable originals with small, authorized excerpts per recipient and stable references. Combine compatible review work to save calls while preserving independent gates and the final allowance.

## Decisions and assumptions

The owner requested planning in isolation and preservation of pending work. The published authority change and its human decision remain the baseline. Proposed implementation choices include a private finding record and synthetic media fixtures. No live production, new spending policy or acceptance of a future candidate is assumed.

## Open questions

No scope decision is outstanding. Missing runtime rights, attribution or capacity must cause explicit stops under the existing policy.
