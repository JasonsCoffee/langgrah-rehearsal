# Design

## Context

See proposal.md. The shared execution ledger stores immutable enrollment terms, per-run mirrors and a pending publication for one run. The ordinary feature amendment assumes a fixed parent ceiling. Final protection is computed from each run independently. An unused review envelope is distinct from a reserved provider request.

## Goals / Non-Goals

**Goals:** Make exclusive replacement one authenticated, replayable accounting operation. Enforce role limits before dispatch and preserve historical reads.

**Non-Goals:** No automatic renewal, generic ceiling override, cross-feature transfer, live state edits, provider fallback or changes to contract, review or acceptance semantics.

## Decisions

### Bind one explicit replacement

Add a read-only preview and a separate BudgetLedger operation. Use the trusted host to validate exclusive succession, authenticated owner, scope, expiry, policy and quiescence. Bind the operation ID to the complete proposal including source and target run IDs, contract versions and digests, path, ledger heads, role usage, prior and proposed bounds, unused review envelopes and one target envelope. Require a pristine enrolled target on the same path with validated consecutive lineage. Preserve contract_version as the cycle number. No paid work before reconciliation. A label or a prior approval for a different transition is insufficient.

Recheck under exclusive leases acquired in stable order and the shared ledger guard. Refuse unresolved calls, ambiguous roles, incomplete predecessor sets, conflicting obligations, invalid evidence, competing work or insufficient capacity. Verify every affected ancestor independently. Deny increases that would expose new rights to siblings. Keep ordinary extension and transfer checks unchanged.

### Keep enrollment history immutable

Use a versioned, append-only handoff record in the shared ledger. Derive effective authorized call bounds and retired runs from that record. Keep original enrollment bindings, historical protected amounts and usage records. Use one shared publication as the commit point, with the target final policy published through the existing pending mirror protocol. Avoid sequential releases and changes to multiple predecessor mirrors. Validate replay against recorded inputs before stale-state checks and require current read authority. Never reapply an old grant after later transitions.

Retire only unused protection. Exclude superseded envelopes from current balances and count the successor once. Require sufficient input, output and calls at every level. Preserve the 2,400,000 input and 600,000 output totals in the fixture, the 50,000 coder output ceiling and all narrower limits. The successor has three remaining Judge calls including final review. Its local policy must agree with the cumulative guard.

### Enforce at the spending boundary

Route both direct and model reservations through the same effective limits. Check authenticated role against request identity and count actual, active and unknown calls by role, excluding proven non-dispatch. Reserve the final slot within the Judge cap. Recheck supersession at dispatch, recovery and resume including cached processes. Serialize dispatch intent with handoff so an in-flight send blocks replacement. Require existing independent model, provider policy, quota and execution gates. Reconciliation alone cannot issue a request.

Report original and effective bounds, per-role remaining and spendable amounts, protected tokens, successors and operation provenance in ledger_report. Keep provider quota separate. Test owners freeze synthetic fixtures before implementation. Exercise the real ledger and model gateway with offline transports. Preserve blocking verification, adapter path rules, ownership and per-unit defect handling. Keep runtime contracts outside OpenSpec.

## Risks / Trade-offs

- Older readers could ignore retirement → use a format discriminator rejected by existing writers and prove refusal with a compatibility test.
- A crash separates shared publication from the target mirror → finish the exact pending publication under authorized recovery before spending. Refuse contradictory bytes.
- A retired run restarts with stale local state → require shared evidence on each spending path and fail closed if missing.

## Migration Plan

Unchanged ledgers remain readable without mutation. Upgrade only on an explicitly approved transition with supported inputs. Before publication abort without changing balances. After publication recover forward, retain all receipts and block unsupported clients. Never restore an older spending snapshot. Document separate host adoption and provider binding checks for task 4.5.
