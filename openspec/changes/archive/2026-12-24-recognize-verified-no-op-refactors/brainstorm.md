# Brainstorm

## Outcome and acceptance criteria

Resolve M10 W1 so a verified producer can hand off to its authorized dependent when refactoring leaves the Git commit unchanged. Preserve the full proof, ledger, blocking checks and human gate required by docs/delegated-apply.md and docs/implementation-roadmap.md.

## Current evidence and constraints

The archived authorize-verified-successor-writes verification reproduced W1 on 66fcd759. After Green, the simulated refactor returned an empty patch with a reason. Final verification passed on the same commit. The scheduler selected U2-system, yet Assignment._lineage in src/unity_coder/core/successor_writes.py:126–130 classified the earlier receipt as a concurrent operation. Two sends cost 10 input and 4 output tokens in the double. The dependent file remained unchanged. The existing registered test exercises two nonempty refactors.

## Alternatives and trade-offs

An empty Git commit would invent a revision and invalidate evidence. Ignoring every same-commit record would hide conflicting effects. Instead, distinguish completed historical operations from active peers and retain the validated receipt in the proof.

## Decisions and assumptions

The owner requested a proposal for W1. Assume the existing receipts suffice unless demonstrated otherwise. Live resumption, new grants and changes to frozen tests remain outside this proposal.

## Open questions

None affecting scope.
