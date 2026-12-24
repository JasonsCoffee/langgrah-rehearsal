# Design

## Context

See proposal.md and specs/controlled-delivery/spec.md. The current delegated verifier expects all_done and reads the live planning root. It checks the approved parent and its single completion child, allowing only managed constraint changes. The playable archive is a separate inspection surface. Neither an archive credential nor a task checkbox proves authority to deliver.

## Goals / Non-Goals

**Goals**

Use one attributable chain of evidence across the live planning host, retained archive and local Git destination. Give operators a read-only preview, explicit actions, durable status and safe recovery instructions.

**Non-Goals**

No engine-specific code, new model inference, production publication, broad repository automation or automatic cleanup. The disposable experiment proves the framework path. It cannot grant rights over the earlier playable study.

## Decisions

### Share the evidence checks and keep the Architect in control

Extend the registered planning boundary in src/unity_coder/delegated_apply.py and factor reusable checks from src/unity_coder/openspec_verify.py. Keep existing Verify invocation and fail-closed all_done checks. A separate Architect preflight validates the accepted pass against the pinned invocation before editing. A worker completion hook would bypass the planning authority boundary.

Read schema, root, tracked sources and task identities from pinned CLI output. Reject ambiguous paths, links, incomplete tracking or duplicate mappings. Check the entire task set and source hashes, including already completed work. Bind task references to the applicable contract digests, versions, units, final suite, Judge coverage, accepted parent and exact completion. Verify review scope, behavior and visual decisions where required, current dependencies and deferred limitations using trusted records. Never promote a caller-supplied verdict. Preserve existing supported code-only workflows.

Preview only mapped marker changes. Under exclusive ownership re-read authority and source bytes before each atomic write. Journal per-file before and after digests, preserve formatting and re-read CLI progress. Hold mixed or foreign state without undoing user changes. Run blocking formal Verify again from disk against the reconciled sources. Bind its receipt to the exact evidence inventory. Do not infer success from all_done.

### Preserve a verifiable archive independently of live paths

Have the Architect derive the planned delta set from the active schema's resolved artifacts. Show full before/after differences, the explicit sync or permitted skip choice, archive destination and limitations. Bind independent decisions to their operation inputs. A dated directory alone cannot identify accepted evidence.

Retain the original planning bytes and reconciled mapping, runtime contracts, source identities, checks, approved references, Judge and human decisions, limitations and Verify receipt through the production retention boundary before moving anything. Use portable relative locators and independently trusted digests. Validate required objects transitively and enforce current disclosure grants. Keep private payloads outside versioned planning files. Recheck active inputs and grants at each effect. Validate the authorized sync against the preview and pinned CLI, then archive once without repeating sync. Compare archived contents to the inventory and reopen from a fresh process without live paths. Record the precise transition from planning to archive. No implicit live-to-archive fallback, resumed production or cleanup.

### Publish one local feature ref with attributable proof

Use a host-side local Git adapter with a verified object and a dedicated, unoccupied feature ref in a disposable repository. Require a clean protected state, known repository identity, expected base and fast-forward ancestry. Validate the approved completion tree and parent. Pre-position objects only in authorized disposable setup. Reject checked-out, symbolic, protected or foreign targets. A checkout or cherry-pick risks overwriting edits or changing the accepted identity.

Bind the operation to project, contract, Verify proof, actor, action, repository, ref, base and completion. Use the existing authority, exclusive lease and durable effect patterns. Persist intent first. Within the granted local operation scope atomically compare and update the feature ref with an operation-specific private Git witness in the same ref transaction. Include this witness in the destination preview and grant. It is local recovery evidence. Keep a single authoritative delivery receipt keyed by the stable operation identity. A matching tip alone cannot prove who transferred it.

On restart check trusted records, live leases, authority and observed refs before any mutation. Reconcile a matching witness and tip to the same receipt without reapplying. A pristine base and absent witness permit a fresh authorized retry. Hold every contradictory state, including a matching tip without a witness. Separate read-only historical reporting from permission for new effects. Never invoke ungranted merge, push or release handlers.

### Keep tests and runtime ownership separate

The test author freezes offline fixtures and failure controls before production edits. Keep policy stack-neutral, host integrations outside core and path comparisons governed by adapter rules. Retain generated-file exemptions, per-unit defects, blocking verification and contract_version as the sole cycle. Runtime specs and contracts stay under specs/<NNN-feature>/ independently of OpenSpec. Exercise both supported schemas, fresh-process recovery and real local Git effects. Record DEL-003 human review separately from automated proof.

## Risks / Trade-offs

- Time between preview and publication → compare pinned inputs again under the operation lease, use conditional ref updates and hold mismatches.
- Multiple filesystem and Git effects → journal stages independently and recover only proven transitions. Never assume one transaction spans all stores.
- Historical access changes → show only authorized, verified material and report missing dependencies. Preserve originals and usage.
- Different evidence sources → label synthetic execution separately from retained DEV-004, DEV-005 and E5 evidence. A synthetic decision cannot fill a real review gap.

## Migration Plan

Add versioned private records and document compatibility in docs/storage-compatibility.md. Keep earlier supported evidence readable under existing rules. No in-place conversion or retroactive delivery grant. Test current, legacy, unknown and truncated data. If conversion is necessary, use an isolated reversible copy and prove repeatability. Roll back by disabling the new operations, retaining the pre-effect refs, journals, evidence and holds. Any compensating write requires separate authority and a fresh comparison.
