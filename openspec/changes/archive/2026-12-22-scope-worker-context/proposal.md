# Proposal

## Why

A local repair currently receives a shared file set and returns complete files. That can expose unrelated work and consume a large fraction of the request allowance to reproduce unchanged text.

## What Changes

- Build a local, rebuildable SQLite index from approved versioned inputs. Keep draft snapshots, lessons, decisions and retention rules scoped to their owners.
- Record authorized exchanges and let replacement sessions reconstruct one assignment without a chat transcript.
- Select mandatory evidence and relevant symbols for each recipient. Require a recorded reason, remaining capacity and current permission for expansion.
- Support compact repairs against pinned bytes. Check every edit and the complete reconstructed result before any write, then use the existing verification ladder.
- Measure the actual serialized input and response on matched offline repairs. Require fewer tokens in both directions, identical expected bytes, zero unrelated transmissions and no contract renewal.

## Capabilities

### New Capabilities

- `worker-context` — Govern the information a worker can recover and receive and the bounded edits it can return for that assignment.

### Modified Capabilities

None. Existing authority, repair evidence, ledger, ownership and verification requirements remain binding.

## Impact

First change of docs/implementation-roadmap.md M04, extending HANDOFF.md phases 2–5. Follow docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md Q5, Q10 and Q11, docs/framework-capabilities.md and docs/requirements-traceability.md. Cover KNW-001/002/005/006, COL-001/002 and RES-003 with docs/engineering-requirements.md D2, D3 and J3.

Affects the framework host, stack adapter, Coder request and response formats, private recovery records and offline tests. Use existing parser packages and standard-library SQLite. Preserve legacy receipts and explicit full-file jobs. No automatic widening, live spending, model-based indexing, new dependency or production deletion. The subsequent `publish-production-artifacts` change owns COL-003/004, including publication, invalidation and escalation of unresolved exchanges.
