# Proposal

## Why

M10 cannot safely delegate a dependent unit after its prerequisite advances the integration commit. A valid original write grant names the original base, while the new base is unknown at enrollment and a replacement grant list fails the existing integrity check.

## What Changes

- Add an explicit opt-in for a bounded successor write under the same run, contract, actor, unit, owned path, destination and original limits. Keep existing exact-base grants and historical policies intact.
- Require independent evidence for the exact new Git base, verified dependency outputs, permitted diff and frozen inputs. Preserve denial for branches with unrelated edits even when they descend from the original base.
- Check eligibility before reservation, at send, at write and before integration. Preserve settled charges, unresolved holds and durable idempotency through interruptions and revocation.
- Prove the correction with a two-unit delegated offline run where a verified first commit enables a second writer. Exercise a nonempty refactor and negative controls.

## Capabilities

### New Capabilities

### Modified Capabilities

- `production-authority` — Add a requirement for separately authorized writes on proven successor commits while retaining existing refusal rules.

## Impact

This corrects an M10 admission gap under docs/implementation-roadmap.md, docs/framework-capabilities.md (AUT-002 and PLN-002), docs/engineering-requirements.md (A2, A4, B2–B3, F1–F3, H1–H3 and I1–I3) and docs/production-contracts.md. It affects authority, execution, workspace evidence and offline integration tests. No target code, new dependency, runtime contract format change or expansion of disclosure or release rights.

Acceptance requires an offline positive handoff, denial without new spending on stale inputs, recovery with the same limits and receipts, and unchanged behavior for ordinary grants. Live M10 remains a separate change.
