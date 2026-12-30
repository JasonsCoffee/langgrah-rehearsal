# Brainstorm

## Outcome and acceptance criteria

Resolve W1 before M10 rehearsal task 4.6 relies on a fourth contract. Enforce D-33 in docs/decisions.md, docs/loop-control.md and docs/boundary-contract.md. Require current authority for formal Verify, including after restart. Preserve inspection of historical decisions, the three-cycle default and all charges.

## Current evidence and constraints

The archived support-post-review-revisions verification record reports W1. Reproduced with tests/test_post_review_apply.py in a disposable directory. After test_registered_fourth_cycle completed, changing only the synthetic grant callback to deny made RevisionGrant.check reject the bundle. Running target_verify again with the same checked tasks still returned parent 205c2d6b. Checking the grant directly avoids confusing checkbox reconciliation with revocation.

openspec_verify.accepted_pass checks matching records without consulting the grant. delivery_planning.Session.evidence uses its numeric ceiling when revision_source is absent. The existing positive registered test calls Verify without a resolver. Its setup needs an explicit planning decision before refreeze.

## Alternatives and trade-offs

A saved approval cannot detect revocation. Recompiling against edited task files can reject legitimate reconciliation. Use one trusted, current authorization check over the original pinned inputs alongside the existing completion checks. Keep inspection separate.

## Decisions and assumptions

The owner requested a proposal only. Assume the installed host can reopen an authenticated, immutable planning snapshot. Missing proof must block current Verify. No new authority for spending, delivery or test edits is inferred.

## Open questions

No design blocker. Before Apply changes the frozen positive fixture, obtain owner approval for the resolver wiring described in tasks.md.
