# Framework resilience amendments

## Accepted behavior

- Keep configurable stage budgets, optional model caps and authenticated abandoned
  run recovery, including the earlier frozen tests. Preserve uncertain charges.
- Invalid structured worker/judge output ends operationally, with safe diagnostics
  and no unit-attempt charge, automatic request replay or test unfreeze. Valid
  negative reviews retain the judge's actual actionable explanation.
- Author feedback belongs to its author. Persist it across restart; clear it on
  successful review. Baseline setup findings go only to implicated authors.
  Implementation feedback remains separate. Old checkpoints stay loadable; an
  unscoped old author message is never guessed to belong to another unit.
- A host may declare required per-unit context paths and exact UTF-8 hashes.
  Reject absent/changed requirements before any paid call at all five stages.
  Include a contract-bound hash manifest of actual supplied text in each prompt.
  Required context policy is trusted host composition, not model-selected files.
  Natural-language references are not automatically inferred as a complete list.
- A trusted host may reconcile a pending effect through a validating callback.
  Require exact original effect identity and nonempty existing hashed evidence.
  Preserve the pending-intent digest and resolution evidence in one atomic receipt.
  Completed effects are immutable. Missing/changed/conflicting proof stops without
  altering the pending record. This API never calls models, changes budget or
  bypasses normal patch ownership/freeze checks and independent review.
  The host callback must verify paid usage/reservations, exact delegated outputs
  and candidate/source identity; a file hash by itself proves no semantic verdict.

## Deferred proposals

A safe pause/resume protocol needs call-boundary quiescence and explicit durable
resume semantics. Cross-cycle source-review reuse needs a dependency-complete
fingerprint and invalidation rules; owned bytes alone are insufficient. Neither
is implemented or enabled by these amendments. Direct TLS, response formatting,
model-effort settings and Unity overlays stay in transport/target composition.

## Upgrading a host

Manifest-bearing prompts change paid request identity. Reconcile any pending
operations against their original text and recorded usage before upgrading.
Never regenerate an outstanding prompt under its old call ID. Stage allocations
must fit both the run ledger and the role's optional configured output cap.
Use an explicit uniform allocation for small demonstration budgets.

## Planning a frozen run

For a host with frozen tests, use `StageTokenBudgets.for_frozen_run` before
creating the workers. Supply positive `implementers` and `test_units` counts,
`coder_output` and `judge_output` per-call allocations and the operator's
remaining `input`, `output`, `coder` and `judge` limits as a dictionary in
`remaining`. Pass configured per-role ceilings as `coder_cap` and `judge_cap`
when available. Give the returned object to ModelCodingWorkers as
`token_budgets`. This opt-in preflight checks output capacity for one Green
and one Refactor call per implementer, one review per test author and one
independent final review. It also checks role call counts. Reserve extra
capacity separately for repairs, defect routing and changed prompts.
Actual dispatch always uses the durable run ledger and backend policy.

## Inspecting a settled allocation stop

Stop all drivers and reconcile worker claims with the original provider
receipts first. Preserve the private state, original binding, baseline,
candidate, test freeze, source inputs and worktrees. Keep the approved call
ceilings from the original operator policy. From the trusted framework
checkout, a read-only inspection for a two-coder run could be

```powershell
uv run --frozen python -m unity_coder.recovery_plan --state-root <private-state> --run-id <stopped-run> --coder-limit 6 --judge-limit 5 --parallel-coders 2
```

Replace placeholders and example counts with the original values. The CLI
supports a closed first-cycle operational stop in Green or Refactor with
one observed group of implementation units, settled ModelCalls receipts
and a measured output overrun. The count must include every implementer.
Multi-cycle runs, partial ledgers, unknown usage, missing or inconsistent
receipts, unrelated failures and insufficient capacity block advice (exit 2).
Resolve these with the trusted operator. Do not create a new run to evade
a reservation, stop, cancellation or budget limit.

The report binds the original contract and stopped candidate to a digest
of the inspected evidence. It subtracts actual token totals once, including
overruns, and counts each recorded call against its role. Thinking and
cached tokens are already included. The proposed coder output is twice
the highest failed output rounded up to a multiple of 4,096. This heuristic
allows variation when emitting whole files. It retains the largest observed
Judge allocation and estimates input capacity from observed role peaks.
Input sizes can grow. Confirm the latest backend quotas, caps, outstanding
claims and remaining permissions independently. The calculation assumes
the supplied original limits are correct and cannot see charges outside
this run. Never combine multiple proposals to increase the allowance.

Exit 0 produces advisory JSON only. It grants no execution, recovery,
acceptance or budget amendment. Recheck the evidence digest under exclusive
operator control before using any estimate. Prefer same-run recovery when
an exact pending effect can be reconciled. Where the provider rejected an
overrun and retained no usable response, preserve that rejection. A separately
authorized replacement needs a fresh identity, unchanged approved inputs,
the reduced limits across attempts and a new review. Do not replay the old
operation or mark the pending effect successful. For an abandoned budget,
follow the authenticated recovery protocol instead.

Native Codex receipts now use the SHA-256 of the policy digest, a colon and
the operation ID as the filename stem. Claim identities and existing
receipts remain unchanged. Historical receipts were keyed by operation alone.
Check the embedded policy and prompt digests when auditing them. A previous
collision cannot be reconstructed from the last native receipt alone.

## Explicit coder-call amendment

An exhausted Antigravity call count requires separate operator approval.
The ordinary Apply path never raises limits. A trusted host can use
`core.coder_extension.extend_coder` under the existing run lease for a
first-cycle code or refactor stop where every worker in the stopped group
was rejected before dispatch. Require settled model receipts, all original
claims and usage reports, an unchanged candidate and frozen inputs, and a
completed effect transaction. The helper rejects mixed or uncertain stops.

1. Reopen the original host and check its binding, contract, candidate,
   frozen inputs, planning context and remaining ledger. Inspect the
   stopped operation and confirm it has no other outstanding effects.
2. In the executor's explicit operational reconciliation callback, pass
   the original client, durable result, new total and authorization
   reference to `extend_coder`. Authenticate the grant against a trusted
   decision covering the run, candidate, contract, operation, original
   policy and both totals. Reject any mismatch. Never take approval from a
   target artifact or worker.
3. Install the returned client on the existing coder ModelCalls before
   returning success. Keep the Judge and token ledger unchanged. The new
   policy counts all prior claims in the same directory. The private
   `antigravity/limit-extension.json` records one amendment. It conveys
   no authority on its own.
4. On reconnect use `reconnect_coder` with the original client and fresh
   authentication of that grant. Resume through the delegated entry point.
   Explicit resume retires the matching operational result on the next
   advance. A later failure requires its own reconciliation. Never rerun
   completed refactor peers or discard charges for unusable replies.

An increase does not change the human acceptance gate or authorize delivery.
