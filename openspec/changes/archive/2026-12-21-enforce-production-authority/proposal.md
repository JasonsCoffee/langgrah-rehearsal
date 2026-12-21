# Proposal

## Why

Existing ownership, spending and review checks answer different questions. M02 needs one consistent way to establish who can authorize each effect, which material may leave the workspace and when a prior decision stops applying.

## What Changes

- Route private, domain, interface and product decisions to the proper authority. Block missing or refused authority without stopping unrelated work.
- Enforce scoped standing grants, revocation and human steering before dispatch, new spending and side effects, including after restart.
- Check the recipient, data categories and usage rights of each external request. Provide a redacted denial record.
- Separate behavior and visual decisions by exact candidate and evidence. Keep transfer, publication and release independently authorized.
- Require read-only independent review before disclosing evidence. Retain mandatory separate models, original criteria, no author cues and human acceptance.

## Capabilities

### New Capabilities

- `production-authority` — Bounded delegation, disclosure, intervention and review permissions for production actions.

### Modified Capabilities

None. The new checks supplement architect-execution, execution-lifecycle, parallel-tdd and presentation-baseline. Existing approval, model separation, cancellation and freeze rules stay binding.

## Impact

This first M02 change covers AUT-001 through AUT-005 and JDG-002 under docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/engineering-requirements.md and docs/requirements-traceability.md. Require offline failure injection, an AUT-004 human review and a reviewer-access audit. Supply C2 and C4 controls to preserve-repair-evidence, which owns the remaining C-series, JDG-001, JDG-003 and JDG-004 work.

Affected surfaces include trusted host configuration, delegated dispatch, execution and provider boundaries, human review, private state and offline fixtures. Hosts lacking evidence for a protected effect must supply it before proceeding. Preserve historical inspection. No new dependency, new paid recovery policy, live provider exercise, production migration or release mechanism is proposed.
