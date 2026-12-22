# Design

## Context

See proposal.md and specs/execution-lifecycle/spec.md. In src/unity_coder/core/resume.py, run_worker checks for a Recovery object at an operational stop. On the first tick it invokes BudgetLedger.recover before authorizing the actual retry stage or evaluating _prove. The ledger can finish pending publication and turn an unconfirmed reservation into an unknown hold. The subsequent review gate then returns early. The caller never learns that its proof was invalid.

## Goals / Non-Goals

The worker must establish permission before the first accounting write and retain an independent gate before execution. Keep the existing receipt formats, explicit owner settlement, human review and ordinary nonterminal crash recovery. No changes to resource ceilings, provider routing, adapters, contract_version or the general ledger API.

## Decisions

### 1. Verify the stop without publishing a decision

Keep the W1 checkpoint, lease, cancellation, terminal outcome and tick checks. At an operational stop, identify the last operation and its actual retry stage. Require current stage permission and validate the actor, run, contract version and digest, candidate, operation, result digest, confined evidence paths and hashes. Compare any existing proof with the exact request. Missing, conflicting or denied evidence yields an actionable wait with no writes.

Split the read-only checks in _prove from publishing the reconciliation record. Simply moving _prove earlier would leave a durable grant on a blocked run. Use an immutable snapshot of the validated inputs. Pass private copies to host predicates and recheck the lease, cancellation, stop and evidence after callbacks. Treat permission checks as queries. Preserve the existing owner authorization contract and do not call a one-shot consent callback twice for the same attempt. Recheck current stage authorization independently before entry.

### 2. Preserve accounting semantics

Once eligible, use the existing leased recovery path in src/unity_coder/core/budget.py. Leave ledger lock ordering and receipt matching in src/unity_coder/core/execution_ledger.py intact. No host callbacks while accounting guards are held. A valid recovery may finish an interrupted ledger publication. It must retain unresolved exposure and return an owner wait before publishing any retry decision. Never release an unknown hold based on a missing receipt.

| Initial condition | Accounting result | Execution result |
| --- | --- | --- |
| Missing recovery, changed proof or denied retry | Both ledgers and pending records unchanged | Explain refusal before service entry |
| Authorized, no usable receipt for active 20/5 | Active becomes unknown once, full 20/5 retained | Owner reconciliation required |
| Authorized, matching completion or settled usage | Preserve verified charges once | Continue only after fresh checks |
| Authority or evidence changes after valid accounting | Retain verified accounting | Refuse the successor without publishing a new decision |

### 3. Revalidate the exact continuation

After ledger recovery, reload the stopped operation and compare the full decision inputs to the preflight snapshot. Recheck stage permission, evidence, cancellation and lease before publication. Use the existing guarded executor and linked transition receipt. Preserve legitimate interruption between publication and retirement. A prior settlement grants no execution permission. Leave nonterminal reconnects on their existing path so receipt recovery still works without an operational decision.

### 4. Verify refusal and positive recovery separately

The test author freezes isolated synthetic fixtures before production edits. Assert call order, byte snapshots of both ledgers, checkpoint, result, grants and proof directories, service counts and precise wait reasons. Include two fresh reconnects, interrupted ledger publication and an authorized control with one continuation. Retain earlier W1 tests unchanged. Keep evidence in the OpenSpec change, outside runtime contracts. Core remains stack independent with blocking verification, adapter-owned path rules, generated exemptions and per-unit defect handling unchanged.

## Risks / Trade-offs

- [Proof changes during a callback] → Compare the pinned inputs again at each write boundary and refuse stale authority.
- [A refusal conceals ledger damage] → Preserve the original records and direct the owner to the existing authorized reconciliation workflow.
- [Replay consumes permission twice] → Separate repeatable permission checks from recording the single decision. Retain the existing child-process consent and retirement controls.

## Migration Plan

No record conversion. Roll back only on an isolated snapshot with affected workers paused. Retain subsequent charges, holds, grants and decisions. Keep stopped runs paused if the earlier worker cannot enforce the corrected order.
