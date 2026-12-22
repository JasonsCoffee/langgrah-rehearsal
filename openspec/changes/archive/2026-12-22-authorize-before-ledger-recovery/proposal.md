# Proposal

## Why

After an operational stop, supplying invalid evidence can change a shared reservation before the worker checks permission to retry. The worker preserves the token hold, but the change from active to unknown can block other work and obscure the actual reason for refusal.

## What Changes

- Check the requested retry and its evidence before initiating any ledger recovery for a stopped run.
- Preserve both ledger files and decision records on refusal. Report which proof or authorization is missing.
- Let authorized reconciliation handle pending receipts and keep unresolved usage fully reserved. Require current authority before entering the successor.
- Freeze W2's four cases and compare durable state, callback order, permissions and service counts across reconnects.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `execution-lifecycle` — Clarify when a worker leaving an operational stop may initiate accounting recovery and when it must wait.

## Impact

HANDOFF.md phase 5, docs/implementation-roadmap.md M03, docs/engineering-requirements.md F1, F2 and H2, docs/framework-capabilities.md EXE-004 and docs/runtime-resilience.md govern this change. The affected boundary is src/unity_coder/core/resume.py. Preserve the existing execution-ledger and production-authority contracts, the W1 transition checks, human review and ordinary in-flight recovery.

Acceptance requires byte-identical durable records on denied recovery, full exposure preserved during authorized uncertainty and exactly one eligible continuation after reconciliation. No new dependencies, storage migration, payment policy, automatic settlement of unknown usage or live dispatch.
