# Proposal

## Why

M03 has durable accounting, but a trusted host still needs a consistent way to decide what can proceed after interruption. An incorrect restart can repeat a paid request, erase user changes or promote incomplete verification.

## What Changes

- Resume eligible work from a validated checkpoint under one live lease, independent of chat. Keep status read-only and explain waits.
- Reconcile paid requests, Git effects, verifier sessions, repairs and review decisions before re-entry. Preserve cancellation and human authority.
- Restore only proven owned state to short isolated paths. Queue heavy work under pressure and preserve dirty checkouts.
- Route repairs by responsibility and bounded evidence. Prefer deterministic tools, then eligible subscription workers. Deny hidden escalation, overages and unapproved alternatives.
- Demonstrate equivalent outcomes after two fresh reconnects with one effect per identity and attributable costs.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `execution-lifecycle` — Extend durable recovery with trusted worker continuation, resource recovery, bounded repair and provider selection. Reuse execution-ledger, production-authority, repair-evidence and parallel-tdd without relaxing their rules.

## Impact

HANDOFF.md phase 5 and docs/implementation-roadmap.md M03 govern this change with docs/framework-capabilities.md, docs/requirements-traceability.md, docs/engineering-requirements.md, docs/runtime-resilience.md and docs/decisions.md. Lead EXE-002 through EXE-005 and RES-002. Recheck RES-001, RES-004 and RES-006 accounting against F1–F6, H2 and J2. Carry forward both archived M03 changes including W1.

Affects the trusted host, executor, progress, workspaces, effects and repair routing. Use offline synthetic clients and private Git repositories. No new dependencies, live calls, automatic delivery, production renewal or standing replacement permission. Later matched resource savings require separate evidence.
