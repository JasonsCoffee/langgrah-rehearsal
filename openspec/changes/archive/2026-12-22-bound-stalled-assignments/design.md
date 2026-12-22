# Design

## Context

The host supplies ordered history per assignment. The compiler checks it during planning and again before worker dispatch. The approved bundle excludes mutable history from its policy digest, so a test that checks only initial planning cannot prove the dispatch guard.

## Goals / Non-Goals

**Goals**

Enforce D4 at both boundaries with one rule. Keep the independent truncation stop and exact cumulative usage.

**Non-Goals**

No new attempt counter, automatic retry, reassignment, ledger change, or alteration to runtime contracts. OpenSpec files remain planning records.

## Decisions

1. In assignment_sizing.assess retain the configured trailing window. When full, block all-truncated windows unconditionally. Otherwise block when every outcome is stalled, failed or truncated and the recorded candidate is constant. Keep diagnostics for evidence only. A changed message cannot prove progress.
2. Retain the existing no-progress reason, split proposal and blocking dispatch. Evaluate other limits independently against complete usage. A changed candidate can end a stall sequence but cannot restore budget or authorize changed ownership. A different approach must pass existing planning and approval gates.
3. Freeze new synthetic tests separately before production edits. Compare equal and varying labels in direct assessment and introduce history after approval in a fresh offline compiler fixture. Count actual worker invocations as well as observed results. Keep provider and adapter interfaces unchanged.

## Risks / Trade-offs

A distinct failure can be informative even when the candidate is unchanged. At the bound, escalation lets the planner use that evidence without spending another identical call. Controls for shorter histories, changed candidates, three-attempt windows and all-truncated histories guard against excessive blocking. This change stays in stack-neutral core and preserves synchronous verification, contract_version, per-unit defect classification and ownership rules.
