# Design

## Context

See proposal.md and the archived W1 reproduction. A no-change refactor records a reason and completes the TDD unit before the blocking final check. Its integration receipt has no changed paths and identical before and after commits. A commit therefore cannot identify the boundary between operations.

## Goals / Non-Goals

**Goals** Preserve an ordered, reproducible proof across completed no-change refactors and current sibling activity.

**Non-Goals** Leave verification selection, grants, TDD transitions, ledger accounting, live work and runtime contracts unchanged.

## Decisions

1. Classify by operation and evidence in Assignment._lineage. Validate each receipt against the journal, worker output and apply identity before classifying it. Preserve current-operation replay and disjoint sibling checks. For a different, earlier operation at the base, require a completed refactor with a matching operation proof, unit, reason, empty effective diff and unchanged parent and tree. Retain the row in ordered prior history. Dropping it would make missing or altered evidence invisible.
2. Cross-check the producer's Green and accepted snapshots, completed state, sealed final verification for the same unit and revision, selection and frozen inputs. Reuse _evidence and the existing service receipts to establish completion after the refactor. A Green check alone cannot prove final verification. Never treat an unresolved intent, another stage or an unrelated commit as a no-change refactor.
3. Recompute the same history digest under the existing authority guard at admission, spending, publication, integration and recovery. Preserve current permission checks and fail closed on ambiguity. A no-change decision retains any model charge and creates no extra Git commit. Never retry the producer to manufacture a different base.
4. A separate test-author phase owns new synthetic fixtures. Freeze before implementation. Use the real scheduler, isolated Git repositories and offline transports. Compare the registered nonempty handoff with the no-change variant and observe fresh-process recovery. Keep core stack-neutral, adapter path rules, generated-file exemptions, per-unit defects and contract_version intact. OpenSpec records confer no runtime authority.

## Risks / Trade-offs

- Same revision across several operations → Validate ordered evidence for each historical row and preserve group boundaries.
- Incomplete history after interruption → Hold the dependent before spending and retain prior receipts for reconciliation.

## Migration Plan

Use existing records without schema changes or backfill. If evidence cannot establish ordering, hold and return to planning. Rollback restores the earlier conservative refusal. Preserve journal bytes and stop affected runs before rollback.
