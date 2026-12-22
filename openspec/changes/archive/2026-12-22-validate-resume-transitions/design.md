# Design

## Context

See proposal.md and specs/execution-lifecycle/spec.md. In src/unity_coder/core, executor.py writes a successor and retire_result together. On advance it archives the old result, removes the active file, clears the marker, then records the pending operation. resume.py currently infers permission from adjacent stage names. W1 demonstrates why the transition itself needs evidence.

## Goals / Non-Goals

**Goals** include one read-only decision about whether a stopped run can continue, shared by host, worker and executor. Preserve legitimate interruptions, prior operational recovery and human review.

**Non-Goals** include a second scheduler, rewriting historical decisions, a new contract cycle, new authority, paid replacement, changes to game adapters or automatic acceptance.

## Decisions

### 1. Bind the decision to the stopped step

Keep structural history checks, then validate the transition against private run records. Record the outcome of the existing trusted reconciliation or authenticated review at the point the executor authorizes the transition. Use an additive versioned receipt scoped by contract and original step, linked from the successor checkpoint. Bind run, contract_version and digest, operation, terminal result digest, candidate, successor and decision evidence. Reuse existing verified records where sufficient. A stage name, copied marker or unrelated archived result cannot establish authority.

For bounded operational recovery retain the original hashed reconciliation proof and its actor. Preserve the direct executor's explicit host reconciliation contract, recording successful reconciliation at issuance. Never synthesize a missing worker proof from a generic stage grant. Bind review to the authenticated reviewer, evidence, scope and exact decision. Map implementation to repair, contract to rework and accept to finalize. Preserve the decision snapshot before a later review can replace it. Historical validation uses the evidence from that step. Recheck current grants for new effects. Reject reuse across operations or cycles.

### 2. Reconcile retirement as a sequence of durable writes

Validate the terminal step and decision first. In this table active and archived refer to the **previous** result for the exact stopped operation. All present copies must agree with that result.

| Checkpoint | Expected evidence | Safe action |
| --- | --- | --- |
| Ended | Original active result | Stay stopped until the normal decision path succeeds. A receipt alone cannot advance the checkpoint. |
| Successor with retirement marker | Exact marker and active result, archive absent or identical | Publish only missing archive data. Never overwrite a conflicting archive. |
| Marker retained after active removal | Exact marker and matching archive | Finish marker clearance without repeating the decision. |
| Marker cleared | Matching archive and no stale active copy | Continue the authorized successor or reconcile its exact pending operation. |
| Successor already recorded | Matching historical transition evidence | Validate the chain without replaying prior work or demanding the latest review for an older candidate. |

A newly published result for a pending successor must be distinguished by its own operation evidence. Preserve existing terminal recovery. Reject impossible ordering, corrupt or ambiguous evidence and unsupported terminal exits. Requiring a marker forever would break recovery after clearance. Accepting the archive alone would lose the decision check.

### 3. Enforce before effects

Keep checkpoint inspection free of writes. Use a shared validator wherever a saved transition can drive execution, including cli.py, delegated_apply.py, core/resume.py and core/executor.py under src/unity_coder. Check before consuming authority, ledger recovery, publication, service step or reconciliation. Under the existing exclusive lease and executor guard, re-read and validate immediately before retirement or dispatch. Preserve lock order and avoid invoking external callbacks under new locks. Reject invalid state with an actionable wait at the worker boundary and a refusal at direct executor entry. Never repair state during observation.

Keep runtime evidence private and independent of OpenSpec artifacts. Retain contract_version as the sole cycle number, sequential blocking verification, per-unit defect classification, generated-file exemptions and StackAdapter path semantics. Core remains stack independent.

### 4. Prove denial and recovery independently

The test author freezes negative fixtures and positive controls before production edits. Compare service entry counts as well as final outcomes because W1 can return waiting after unauthorized entry. Compare immutable snapshots before and after refusal. At each valid cut use two fresh processes, independent effect counts and an uninterrupted reference. Normalize only documented volatile values. Preserve exact result, candidate, grant and accounting identities.

## Risks / Trade-offs

- [Overly strict recovery] → Exercise both sides of every retirement write and pending successor publication, including terminal receipt recovery.
- [Stale decisions or racing edits] → Check exact evidence under the lease, reject conflicting records and verify no duplicate effect.
- [Historical ambiguity] → Preserve readable records and request reconciliation where proof is insufficient.

## Migration Plan

Document the receipt format and compatibility in docs/storage-compatibility.md. Preserve existing verifiable history. Never backfill authority by inference. Test isolated copies of incomplete and older records. For rollback quiesce owned workers, retain new decisions, charges and holds, and inspect the pinned pre-change composite separately. Keep affected runs paused until a safe validator is available.
