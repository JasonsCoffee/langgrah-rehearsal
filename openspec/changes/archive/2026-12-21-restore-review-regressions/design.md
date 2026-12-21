# Design

## Context

See proposal.md and specs/repair-evidence/spec.md. In src/unity_coder/core/local_executor.py, _failed handles restoration through DurableEffects.apply. The final and human review paths use RetryPolicy.evaluate but only branch on classification. A later _code call replaces the latest per-unit snapshot, including during refactor. A policy-only assertion cannot detect wrong bytes.

## Goals / Non-Goals

**Goals** include one consistent application of each ordered restore, reproducible across process restarts and observable before any subsequent action. Keep mechanical Green recovery intact.

**Non-Goals** include adjusting trend calculation, changing human attribution, adding attempts, changing grants or budgets, redesigning recovery for M03 or modifying runtime Architect contracts. OpenSpec holds planning and redacted evidence only.

## Decisions

### 1. Preserve the correct baseline

At entry to a review-directed repair, pin a private reference per affected implementation unit to the exact state from which that repair will start. On a restore followed by retry this is the verified restored state. Keep provenance per review source across intervening stages, including a Judge repair during a human repair. Retain the matching baseline until that source evaluates the revised candidate. Update only for a subsequent repair. Never use the current post-refactor snapshot as a fallback.

Bind the reference to run, contract digest, source, originating operation, integration revision, unit, exact owned paths and contents including absence. Reuse immutable revision data and guarded checkpoints. Validate ownership and identity against the current contract and adapter rules. The existing mechanical snapshot has a shorter lifetime. Replacing it would break refactor rollback.

### 2. Execute the action before changing stage

In local_executor.py collect one policy result per affected unit after validating the independent receipt or current authenticated decision. Keep existing classification, stall and exhaustion rules. Prepare a deterministic ordered plan for restore_retry and restore_escalate, including mixed cases. Preserve results and finding references for the reviewed candidate. Validate all inputs before writes. Reuse the mechanical path's integration authority and durable apply logic, preserving existing mechanical effect identities. Direct file writes would bypass the journal.

For each unit require current restore authority at the effect boundary. Use operation and unit identity, the stored base for replay and the preceding verified result for the next new effect. Verify exact contents and absences and preservation of peers and frozen tests. Only then invalidate affected and dependent/shared evidence, retain immutable history, and choose the existing retry or contract path. Escalation wins over retry. Keep blocking verification and fresh candidate-specific acceptance. Preserve contract_version as the cycle and defect_class per unit.

### 3. Reconcile interrupted operations

Use existing transaction checkpoints, verification and review receipts and effects.py before/expected/after trees. Pin decisions and plan identity before mutation. A restart after a partial restore must reconcile the reviewed revision through the proven effect chain. Reuse the recorded verdict against its original inputs. Never reconstruct a paid review using partially restored files. Reuse completed operations and grants exactly once. Stop on conflicting trees, drift, ambiguous receipts or missing permission. Preserve partial receipts without claiming atomic rollback across units. Resetting Git would lose unrelated changes and bypass authority.

### 4. Measure behavior at the executor boundary

Maintainer-owned offline cases in tests/test_review_rollback.py use disposable Git worktrees, fake reviewers, authenticated decisions and real durable effects. Freeze before implementation. Compare before, regressed and restored bytes at retry and dossier boundaries, plus attempts, grants and usage after reconstruction. Include a no-change refactor and a changed refactor. Existing test_repair_convergence and test_loop_control cover policy decisions separately.

## Risks / Trade-offs

- [Snapshot drift] → Reject mismatched paths, hashes and revision chains. Keep private contents outside public evidence.
- [Duplicate effects] → Interrupt before apply, between units and after the commit but before the receipt. Require one effective restoration per changed unit.
- [Stale approval] → Retain source decisions as history and require fresh verification and acceptance for changed candidates.

## Migration Plan

Read historical checkpoints without rewriting them. Continue unaffected paths. Where a required baseline cannot be proven, stop for reconciliation. No inferred grants or new funding. For rollback, quiesce execution and reconcile effects before restoring the recorded pre-change implementation in a disposable copy. Preserve all pending M02 files, decisions and accounting.
