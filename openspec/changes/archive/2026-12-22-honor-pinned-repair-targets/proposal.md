# Proposal

## Why

A trusted whole-file requirement on a repair target currently blocks a valid method repair even when disclosure is approved and capacity is available. The archived M04 verification warning exposed a conflict between mandatory context and progressive expansion.

## What Changes

- Supply the exact pinned target as required context when the host authorizes its disclosure. Keep ordinary repairs excerpt-only.
- Retain the assigned method as the editable interval. Reject an edit elsewhere even if the worker can read that text.
- Check the complete serialized cost, disclosure, pins and source bytes before dispatch. Preserve fail-closed behavior and existing recovery identities.
- Verify exact replay after integration without a second call or charge. Reject unrelated drift.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `worker-context` — Clarify “Bound retrieval by assignment” for mandatory target reads, bounded writes and restart.

## Impact

M04 corrective change under HANDOFF.md phases 2–5, docs/implementation-roadmap.md, docs/runtime-resilience.md and docs/engineering-requirements.md D2, D3 and J3. Affects scoped selection, worker preparation, executor revalidation, offline regression tests and docs/worker-context.md. Preserve existing provider formats, ownership, authority and ledger rules. No new dependency, runtime contract migration, live request or publication work.
