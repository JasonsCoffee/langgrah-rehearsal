# Design

## Context

See proposal.md and the M10 task 4.5 preflight. The compiler projects all historical implementation units. A context or check digest spans the plan, while the execution coordinator tracks individual tests. An interface can make a consumer schedulable before its provider finishes. Filtering one scheduler queue alone leaves the final outstanding-work check unsatisfied.

## Goals / Non-Goals

**Goals**

Prove that one read-only upstream implementation remains valid in a successor, preserve its provenance across interruption and verify the integrated candidate through registered Apply.

**Non-Goals**

No general pass-based optimization, contract deletion, new worker privilege, provider change, target-specific logic, billing change or approval transfer. No release, live dispatch or modification to the pending predecessor. Keep runtime specs under specs/ and development deltas under openspec/.

## Decisions

### 1. Make eligibility an explicit, scoped planning result

Extend production_successors compatibility with an optional trusted resolution of the admitted predecessor and successor bundles, exact reviewed parent, verified predecessor test evidence, current seed tree and owner revision. Validate consecutive contract_version and lineage. Resolve original bytes independently from the repositories and trusted host records. Compare all owned outputs using adapter path rules, including absence, extra paths and identity changes. Keep generated-file policy intact.

Compare normalized assignments, interfaces, upstream closure, test links and bytes, coverage obligations, source meaning, policies, tools, environment and references. Enumerate every context and check difference. Allow only verified consumer-specific task, design and check changes plus their derived digests. Bind changed check identities and before/after content to an independently reviewed assignment of impact. A shared feature identifier alone cannot attribute a change. Reject unclassified differences, shared changed obligations, shared test dependencies or unavailable proofs. Keep the original conservative report without the optional binding.

The planner emits eligibility and reasons. The registered host independently resolves the binding at admission and execution. Treat the dependency as protected before any worker request. Keep the existing graph and grants. A caller-supplied skip flag or missing write grant provides no evidence.

### 2. Record the exception at the freeze barrier

Run normal pinned test review with the current checks and changed obligations visible. Require an explicit independent coverage finding supporting unchanged dependency behavior. Execute the current baseline through the blocking adapter. Validate exact selection, discovery, execution, outcome and frozen hashes. A separate consumer assertion failure may supply Red. Passing old tests alone cannot discharge a changed live obligation.

After freeze, let the coordinator record verified reuse as a distinct reason for satisfying the dependency. Persist run, version, contract, unit, parent, seed, comparison, authorization, coverage and baseline evidence identities. Expose the result consistently to readiness, work accounting, integration, refactoring and outstanding-work checks. Keep consumer work blocked until required reuse is proven, even with a frozen interface. No synthetic Green patch, worker receipt, refactor or write grant. Fail closed on a scoped mismatch before starting dependent work.

### 3. Reconcile and verify the actual candidate

Use the existing run lease, operation journal and checkpoint transaction. Bind the decision to a stable operation and reconcile after interruption by re-reading trusted inputs. Revalidate before dispatch, after integration or rollback, on resume and before review or completion. Permit only proven authorized descendant changes outside the protected dependency closure. Invalidate dependent results on drift and retain prior history. Route through existing planning or operational stops. A finding against protected code requires renewed scope.

Run the actual full suite on the integrated head, including reused tests. Keep final Judge input, live obligations, separate human decisions and delivery checks intact. Show the reuse reason in status and verification evidence. Preserve all historical receipts, unknown holds and final review capacity.

## Risks / Trade-offs

- Overbroad attribution → test same-feature units with separate mappings, then introduce a genuinely shared change and require refusal.
- Passing tests conceal a new obligation → exercise two passing units and assert exactly one writable consumer through registered Apply.
- Stale checkpoints → inject interruption on both sides of persistence and mutate protected evidence in a fresh process.
- Extra verification time → reuse only implementation effort. Retain blocking verification and all required reviews.

## Migration Plan

Keep the binding optional for existing callers. Old checkpoints without a binding follow existing behavior. A run that recorded reuse must stop if its binding or compatible reader disappears. Roll back by disabling new admissions and preserving recorded runs for reconciliation. Use synthetic, offline, independently frozen tests. No new dependencies or changes to settled decisions.
