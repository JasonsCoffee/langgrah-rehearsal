# Framework resilience amendments

## Accepted behavior

- Keep configurable stage budgets, optional model caps and authenticated abandoned
  run recovery, including the earlier frozen tests. Preserve uncertain charges.
- Invalid structured worker/judge output ends operationally, with safe diagnostics
  and no unit-attempt charge, automatic request replay or test unfreeze. Valid
  negative reviews retain the judge's actual actionable explanation.
- Author feedback belongs to its author. Persist it across restart; clear it on
  successful review. Baseline setup findings go only to implicated authors.
  Implementation feedback remains separate. Old checkpoints stay loadable; an
  unscoped old author message is never guessed to belong to another unit.
- A host may declare required per-unit context paths and exact UTF-8 hashes.
  Reject absent/changed requirements before any paid call at all five stages.
  Include a contract-bound hash manifest of actual supplied text in each prompt.
  Required context policy is trusted host composition, not model-selected files.
  Natural-language references are not automatically inferred as a complete list.
- A trusted host may reconcile a pending effect through a validating callback.
  Require exact original effect identity and nonempty existing hashed evidence.
  Preserve the pending-intent digest and resolution evidence in one atomic receipt.
  Completed effects are immutable. Missing/changed/conflicting proof stops without
  altering the pending record. This API never calls models, changes budget or
  bypasses normal patch ownership/freeze checks and independent review.
  The host callback must verify paid usage/reservations, exact delegated outputs
  and candidate/source identity; a file hash by itself proves no semantic verdict.

## Deferred proposals

A safe pause/resume protocol needs call-boundary quiescence and explicit durable
resume semantics. Cross-cycle source-review reuse needs a dependency-complete
fingerprint and invalidation rules; owned bytes alone are insufficient. Neither
is implemented or enabled by these amendments. Direct TLS, response formatting,
model-effort settings and Unity overlays stay in transport/target composition.

## Upgrading a host

Manifest-bearing prompts change paid request identity. Reconcile any pending
operations against their original text and recorded usage before upgrading.
Never regenerate an outstanding prompt under its old call ID. Stage allocations
must fit both the run ledger and the role's optional configured output cap.
Use an explicit uniform allocation for small demonstration budgets.
