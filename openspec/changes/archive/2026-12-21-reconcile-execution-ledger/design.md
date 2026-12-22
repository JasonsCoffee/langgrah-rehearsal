# Design

## Context

See proposal.md and specs/execution-ledger/spec.md. Paths below start at src/unity_coder/core unless otherwise stated. BudgetLedger._totals uses actual usage when present and the reservation otherwise. ModelCalls.generate guards a separate receipt. The gap between reservation and durable dispatch evidence matters when a host dies. recovery.py archives original bytes and publishes the amended budget last. Preserve that ordering and the M02 final review guard.

## Goals / Non-Goals

**Goals** include a single authoritative decision across applicable limits, a durable link from every debit to its evidence and a reproducible operator view. Keep reporting deterministic and offline.

**Non-Goals** include changing contract layout, worker scheduling, provider choice, retry limits, subscription policy, standing replacement policy, approval gates or release authority. No new external service. Keep project data and credentials outside the framework.

## Decisions

### 1. Serialize admission across runs

Introduce execution_ledger.py behind budget.py. A trusted host binds a shared private accounting root and an immutable allocation path to each run. Include every applicable provider, project, milestone, feature, contract, unit and request constraint. Runs sharing any parent must use the same authority for that parent. Reject incomplete or conflicting bindings. Preserve single-run behavior for existing unshared budgets.

Use a guarded, atomically replaced versioned record for related allocations, reservations, settlements and grant identities. A run projection can be reconstructed from the authoritative entries. Independent per-run checks could both spend a shared parent. Under the shared guard validate the full path, record the complete decision once and make incomplete publication block further dispatch until reconciled. Never debit both a projection and its source. Keep separate redacted before/after evidence for each transition.

Acquire an existing lease and operation guard before the shared guard and then any run budget guard. Factor locked primitives to avoid recursive acquisition. Authority checks finish outside ledger locks. Recheck the actual grant, route and payload at dispatch. Never hold the shared guard over provider I/O. Preserve a pending reservation if permission or outcome is ambiguous.

For each independent resource subtract confirmed usage and active and unresolved holds once. Protect the remaining mandatory review envelope, including framing, calls and output. Convert that protection once for the authorized final operation. A transfer can use only free compatible capacity and must validate source, destination and all ancestors in one admission. Transfers conserve totals. A forecast never issues a grant.

### 2. Bind receipts to immutable operations

Use run, contract digest and contract_version, unit or contract-wide scope, role, stage, attempt and operation ID. Bind backend identity, request digest, authority reference and reserved bounds. Keep external usage evidence behind the existing model boundary. Record digest references instead of prompts. A new storage schema version is independent of the cycle.

In model_calls.py preserve the sequence of reservation, dispatch intent, provider outcome and settlement. Treat an abandoned in-flight claim conservatively until trusted evidence proves non-dispatch or actual usage. An active worker and an unknown result cannot both count for one operation. Never infer non-dispatch from a missing file. Charge failures and overruns even after exhaustion. An identical late receipt replaces its original hold once. A conflict preserves the prior settlement, records a blocked state and stops affected admissions. Accounting settlement alone cannot unlock an unknown paid result or authorize a replacement.

Coordinate journal.py and effects.py receipts with governor.py, cycles.py and recovery.py. A recovery reader compares the recorded before state, intended after state and current durable identity. Complete a proven partial publication idempotently. Reject drift or a competing lease. Keep unknown usage reserved and require current owner reconciliation. The next change consumes these results to resume eligible work.

### 3. Keep grants and renewals distinct

Bind extension identity to authenticated actor, run, contract, predecessor, authorized scope, old and new bounds and evidence. Retain the original coder_extension.py single-grant history. Chain authorized amendments without replacing the previous proof. Replay a prior grant against its own identity without rewinding later grants. Reject forks and unauthorized ceiling changes. Preserve cycle-only and explicit token-bound recovery under D-29 and D-30.

A genuine successor must satisfy the Architect transition protocol, continuity of lineage, frozen scope and parent affordability. Keep the renewal transition isolated in an offline fixture until a reviewed superseding decision permits production use. The fixture opens one new current allowance, drops unused carryover and keeps lifetime charges and outstanding exposure. A late receipt settles in its original window and affects remaining parent capacity once. Preserve the 50,000-token per-call Coder output ceiling. Reject exhaustion-only revisions. No worker-supplied flag can activate D-33.

### 4. Derive reports from one consistent snapshot

Add ledger_report.py for read-only projections. Show ceilings, current allowance, actual, active, unknown, remaining, protected and spendable amounts per resource and level. Show deficits explicitly, with unavailable percentages for zero or unknown denominators. Display subscription quota and reset time only from attributable provider telemetry. For pinned work estimates show expected, conservative and maximum demand, assumptions and shortfalls against spendable capacity. An unknown maximum stays unavailable. Preserve D-32 refusal when hard limits are unavailable without explicit authorization.

Report calls, input, output, cache, reasoning, repeated context, media, compute, charges, elapsed time, review share, interventions, first-pass outcomes, revisions, escaped defects and accepted features separately. Keep source dimensions and units. Include failed consumption in cost per accepted feature. Missing data and zero-success ratios are unavailable. Preserve matched workload identities for later J1, J3 and J4 comparisons without claiming savings.

### 5. Establish evidence before changing storage

Maintainers freeze synthetic tests, evidence and crash points first. Compare uninterrupted runs to two fresh reader processes at each interrupted boundary. Race distinct runs under one parent and competing workers under one lease. Use exact sums, provider send counts, grant counts and independently calculated balances as oracles. Preserve original and recovered snapshots separately. Keep blocking verification, per-unit classification, frozen ownership and adapter-defined path semantics.

## Risks / Trade-offs

- [Shared writer contention] → Keep admission short and deterministic. Measure collisions with independent processes.
- [Divergent projections] → Require exact evidence before replay. Refuse dispatch during ambiguous publication.
- [Accidental authority expansion] → Keep live renewal and automatic replacement disabled. Test defaults and explicit refusals.
- [Historical evidence gaps] → Preserve original records and report missing attribution. Never invent provider telemetry.

## Migration Plan

Extend docs/storage-compatibility.md with version and read/resume rules. Rehearse on hashed copies of the M02 ledger, grants and receipts. Import only when provenance, pending operations, ceilings and cumulative totals reconcile. Damaged or future records remain untouched. On rollback quiesce workers, preserve new debits, grants, holds and revocations, and compare private snapshots. Use 127afdf for isolated inspection only. Never resume an older writer against unsupported history.
