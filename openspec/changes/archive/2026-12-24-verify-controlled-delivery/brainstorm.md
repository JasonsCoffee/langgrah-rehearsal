# Brainstorm

## Outcome and acceptance criteria

Finish the delivery portion of M09 in docs/implementation-roadmap.md. Demonstrate DEL-002 through DEL-004 from docs/framework-capabilities.md with one trace from accepted work through formal Verify, authorized archive and restart after local feature transfer. Recover the historical evidence and exactly one matching delivery receipt. Refuse incomplete reviews, unauthorized actions and conflicting edits.

## Current evidence and constraints

The archived playable review supplies DEV-004, DEV-005 and E5 evidence for the reviewed pair. Its inspection grants cannot change tasks or deliver anything. src/unity_coder/delegated_apply.py expects all tasks reconciled at Verify. src/unity_coder/openspec_verify.py already checks planning bytes, the approved parent, completion commit, full suite and Judge coverage. tests/test_production_review_delivery.py demonstrates recovery of a constraint publication inside integration. That leaves the separate destination effect unproven.

## Alternatives and trade-offs

Manual checkbox edits and a Git copy are simple but leave no durable correspondence after a crash. A second workflow engine would duplicate authority and receipt rules. Extend the existing host with explicit operations and test them through the same public entry point in disposable planning and target repositories.

## Decisions and assumptions

The user requested planning and preservation of all pending work. Assume a synthetic accepted run with independently pinned inputs for destructive failure injection. Carry forward actual review evidence separately under existing rights. No new grant, model call, production transfer or publication is implied.

## Open questions

No blocking design questions. During Apply present the precise disposable sync plan, archive choice and feature destination for their respective decisions. A missing decision holds that operation.
