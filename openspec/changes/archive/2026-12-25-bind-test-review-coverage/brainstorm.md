# Brainstorm

## Outcome and acceptance criteria

Unblock planning for M10 task 4.3. An independent test Judge should see what the tests must prove and which scenarios still require live observation. Rejected immutable inputs must reach the Architect without an authoring request. Keep every mandatory gate, human decision and budget constraint. Follow HANDOFF.md, docs/decisions.md, docs/boundary-contract.md and docs/production-contracts.md.

## Current evidence and constraints

Registered Apply reproduced a negative test verdict after independent plan approval. The test Judge correctly identified missing assertions about panel fit, persistence and an interaction during preview. The admitted plan assigns these to structure, integration and live review. The text excerpt in the test prompt contains a digest but no check definitions. A digest establishes identity without explaining the intended division of verification.

ModelCodingWorkers.review_tests sends the spec, links, manifest and files. LocalExecutionServices records a preparation failure, then selects test_authoring on the next prepare step. At that point the runtime TDD freeze has not happened, although the compiler already pinned the author's test bytes. The write policy denied work. See the parent change's verification.md, task 4.3. No evidence suggests an authority failure or proves a different Judge outcome with more context.

## Alternatives and trade-offs

- Duplicating live scenarios in unit tests cannot prove rendering or a real restart.
- Sending the whole plan increases disclosure and cost. Granting authoring access would violate the test freeze.
- Select applicable frozen checks by the author's actual mappings and require trusted input provenance. This adds a host binding but keeps one test review and preserves the independent verdict.

## Decisions and assumptions

The owner requested a corrective proposal covering both omissions. The proposed design preserves bounded preparation for mutable tests. It assumes the existing compiler companion is the authoritative source of check assignments. No owner approval of implementation, additional calls or recovery is implied.

## Open questions

No planning decision remains open. Reopening a live run requires a separate operational decision after offline validation.
