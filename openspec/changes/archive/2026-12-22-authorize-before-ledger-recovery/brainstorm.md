# Brainstorm

## Outcome and acceptance criteria

Resolve W2 from openspec/changes/archive/2026-12-22-validate-resume-transitions/verify.md under HANDOFF.md phase 5 and docs/implementation-roadmap.md M03. A refused operational retry must leave durable state unchanged. A valid request can reconcile usage but must still wait on unresolved exposure. Follow docs/engineering-requirements.md F1, F2 and H2, docs/framework-capabilities.md EXE-004 and docs/runtime-resilience.md.

## Current evidence and constraints

Repeated the four archived cases in isolated offline fixtures. Stop preparation, reserve 20 input and 5 output for U1-state without sending, allow observation of ended, then request a single tick. Without a recovery object the reservation stayed active. Changed proof bytes, denied preparation and valid credentials all changed the reservation to unknown. Only ended permission was queried. Both ledger files changed. Exposure remained 20/5 and no service ran.

In src/unity_coder/core/resume.py the worker calls budget.recover before checking the interrupted stage and proof. The shared ledger correctly classifies a missing receipt when recovery is permitted. Checking totals or a waiting response alone misses the premature write.

## Alternatives and trade-offs

Moving the entire proof routine earlier would publish a decision before usage is resolved. Skipping recovery would strand valid receipts. Separate read-only eligibility checks from publication and preserve the existing reconciliation and review gates.

## Decisions and assumptions

The user requested planning in the existing M03 worktree with pending work preserved. Assume the existing host, lease and private state layout. No authority for implementation, live spending, settlement or renewal follows from this proposal.

## Open questions

None for this correction.
