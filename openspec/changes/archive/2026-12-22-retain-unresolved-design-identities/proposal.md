# Proposal

## Why

M05 verification found that an uncertain import can hide a subsequent removal. The Architect may then miss a stale task or check when planning the next contract.

## What Changes

- Retain the last reliable observation of each affected identity across partial omissions and ambiguous matches.
- Report confirmed removal and downstream impact on the first conclusive comparison, including after reopening the register.
- Preserve unrelated changes, avoid false additions on return and suppress repeated effects. Keep existing authority and approval checks intact.

## Capabilities

### New Capabilities

### Modified Capabilities

- `game-design-model` — clarify Report incremental effects across successive revisions, retaining both current scenarios.

## Impact

This is the GDM-004 correction before compile-production-contracts in docs/implementation-roadmap.md. It follows docs/framework-capabilities.md and Q3 of the approved next-generation design. Limit implementation to the reusable comparison logic, focused synthetic tests and docs/game-design-model.md. Use the existing history and reverse links. No storage migration, dependencies, target changes, contract generation or new authority.

Acceptance requires both archived failure sequences to report bonus and its linked task once, safe handling of returns and repeated uncertainty, and the existing one-of-ten and authorization controls to stay green.
