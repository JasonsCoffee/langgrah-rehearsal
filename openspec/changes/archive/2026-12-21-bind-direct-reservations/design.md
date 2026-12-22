# Design

## Context

See proposal.md and the execution-ledger delta. BudgetLedger.reserve accepts an empty default. BudgetLedger.settle requires a nonblank exact match. The enrollment digest identifies a shared scope, so it cannot distinguish operations by itself.

## Goals / Non-Goals

**Goals** include replay-safe admission, read-only host lookup and exact owner settlement across revisions.

**Non-Goals** include backfilling old holds, granting replacements, changing provider receipts, introducing storage versions or changing unshared budgets.

## Decisions

1. In src/unity_coder/core/budget.py, resolve the binding under the current shared and run guards after resolving the attempt and before replay comparison or publication. For a new shared direct call with the empty string, use execution_ledger.digest on a versioned, domain-separated record of run, enrollment, contract digest and contract_version, operation, unit or final scope, role, stage, attempt, authority reference and reserved bounds. Use a direct-request prefix distinct from the model receipt digest. Omit mutable balances and timestamps. Exact retries must yield the original value. Distinct runs and operations must differ.
2. Preserve nonblank explicit strings byte for byte. Reject whitespace-only and non-string values. Requiring callers to supply every binding would invalidate supported direct calls. ModelCalls continues to supply its full backend and payload digest. A local accounting identity cannot establish which prompt was sent.
3. Add BudgetLedger.request_binding(call_id) returning the stored string from validated enrolled state under the existing guards. Scope lookup to the current run and original operation across contract revisions. Raise ValueError on missing, unbound or unsupported records. Keep identifiers out of public reports. Recomputing from the latest cycle could misattribute late usage.
4. Keep authenticated settlement, conflict handling, receipt matching and leased recovery intact. For historical unresolved shared calls with absent or unusable binding, fail closed on replay, dispatch and unauthenticated reconciliation. Surface a missing-evidence diagnostic through lookup. Retain all holds and never synthesize historical proof.
5. Maintainers freeze new offline tests before implementation. Capture balances, send counts, unchanged bytes on reads and restart results. Preserve stack independence, adapter path semantics, per-unit classification, ownership, blocking verification and the existing runtime contract layout.

## Risks / Trade-offs

- [Replay drift] → Compare persisted identity across fresh processes and changed contract versions. Deny changes to the original request.
- [Confusion with authority] → Require independent proof and current owner authorization. Denied settlement keeps the hold.
- [Historical exposure] → Quiesce writers and retain private snapshots for review. Roll back code only after reconciling new activity. Never restore stale balances.
