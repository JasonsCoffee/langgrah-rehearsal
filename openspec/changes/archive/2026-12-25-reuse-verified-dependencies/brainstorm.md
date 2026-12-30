# Brainstorm

## Outcome and acceptance criteria

Unblock scoped successor work in M10 rehearsal task 4.5. A reviewed read-only dependency stays byte-identical, gets fresh checks and consumes zero coding calls. Its consumer alone receives write authority. Preserve the final review and human gates in docs/production-rehearsal.md, the successor rules in docs/production-contracts.md and the runtime boundary in docs/boundary-contract.md.

## Current evidence and constraints

Parent verification records offline preflight 31c82079. Both implementation units passed existing tests. Only the presentation consumer has a new size requirement. production_successors.compatibility reports both as revise because context and check_digest changed globally. TDDCoordinator.record_baseline sets already_satisfied on both. dispatch.ready_units still offers both after freeze. Local execution requests work authority for each and loops back to code while any implementation remains incomplete. Omitting a grant cannot complete the cycle. The predecessor is verified for these tests and still awaits final review.

## Alternatives and trade-offs

- Grant another writer. This expands scope and can mutate verified output.
- Skip all passing units. The changed consumer also passes the old tests and would be skipped.
- Require evidence of local equivalence plus a fresh verified baseline and explicit reuse scope. This costs verification time and preserves the requested ownership boundary.

## Decisions and assumptions

The owner requested a panel-only revision and authorized proposing a correction with live dispatch paused. Proposed conservative initial scope is an unchanged upstream dependency with separately mapped tests. Shared or ambiguous obligations block reuse. Preserve the existing review allocation and accounting.

## Open questions

None for planning. A later Apply must demonstrate the registered route with offline evidence before a live retry.
