# Design

## Context

M10 exposed a gap between scheduling and the file tool. In src/unity_coder/core/local_executor.py the coordinator captures HEAD per coding group, obtains worker output, then hands it to ExecutionHost. In execution_host.py the write destination is that group's exact workspace base. In authority.py a request must equal the enrolled scope. The persisted policy covers the full list of grants. Changing the list on restart is correctly rejected.

The M10 two-revision probe demonstrated the mismatch with a real Git workspace and simulated dependency success. It does not prove that actual production verification and retention work across the transition. The positive test must exercise those paths.

## Goals / Non-Goals

**Goals:** Keep exact destination enforcement, permit a verified handoff before it costs a call, and preserve every prior decision, debit and stop across restart.

**Non-Goals:** No mutable grant list, wildcard revision, general branch permission, budget renewal, direct coding fallback, target scripts or automatic live replay. Contract revisions and restoration of rejected work continue through the existing protocols.

## Decisions

### 1. Authorize a bounded relationship and prove each use

Keep the normal exact match. At enrollment the trusted owner may authorize a separate, immutable successor policy alongside the original grant. Bind policy identity to trusted enrollment without changing old policy hashes. Identify issuer, actor, original grant ID and digest, repository and branch, initial revision, run, contract hash and contract_version, unit, exact path, stages, permitted producer edges and limits. Require current independent owner authentication. No inference from an allowed send, task assignment, clock, commit ancestry or prior success.

The trusted coordinator derives a concrete proof for an operation from this policy. It cannot add scope. Bind the exact new base, worktree, operation, dependency and evidence digests. If current permission is incomplete, report the missing actor or evidence and stop. Check both scopes at each effect. Account writes against the original grant, including any stricter successor bound. Do not replace a consumed entry or reset a counter. Keep exact-base and successor replay identities distinct.

### 2. Reconstruct from durable producer evidence

Join schedule eligibility, contract ownership and dependency edges with coordinator integration records, repository identity, actual commit parents and trees, and the blocking verification result for that candidate. Require successful checks covering each relied-on producer, the matching test selection and environment, and an authorized, unchanged frozen set. For a refactor, require that unit's verified Green result. Reject unrecorded commits including an unrelated change that was later reverted. Reject stale results, missing links, dirty workspaces, substituted objects or caller-supplied success flags. The graph's frozen interface hash and scheduler readiness alone do not establish a verified output.

Use existing adapter path rules and generated-file exemptions. Check reference integrity and prohibit aliases and out-of-scope edits. Use existing workspace and coordinator locks. A sibling may advance integration while a worker is active. Keep the original group snapshot fixed, revalidate intervening coordinator receipts and disjoint ownership, and require integrated verification. Never authorize writing to the sibling's new HEAD by implication.

### 3. Protect each effect and recovery boundary

Validate expected owned paths and persist the operation binding before a new model reservation. Recheck through the actual send boundary under the existing authority and ledger protocol. Keep replacement approval and compact-edit guards independent. Before each file or batch write, check live status and exact bytes against the operation. Recheck at coordinator integration. Serialize proof validation and consumption against conflicting updates and revocation without holding locks over model requests. Preserve per-unit defect handling. A missing permission is a hold, never a coder retry or a repair instruction.

Persist proof and operation identities under the existing private run root. On restart authenticate and re-resolve evidence before new effects. A recorded operation with identical bytes may be reconciled without a second admission. Fail closed on a conflicting operation, truncated history or ambiguous side effect. Preserve the earlier reservation or settled receipt. Never replay an unknown send.

### 4. Test ownership and evidence

An independent test-author phase owns synthetic repositories, frozen tests, denied variants, interrupted writes and provider doubles. Demonstrate the legacy refusal and a genuine failure before implementation. Capture real delegated scheduling, durable verification, write and recovery receipts. Prove denial before dispatch with counters and byte snapshots. Reopen from a fresh process. Keep core stack-neutral, use the existing adapter, retain blocking verification and keep runtime contracts at specs/<NNN-feature>/contract.v<N>.json. Development artifacts grant no runtime authority.

## Risks / Trade-offs

- Reconstructing lineage costs local I/O. Bound traversal at the enrolled revision and use sealed records only after checking current identity.
- A late policy change can strand charged output. Preserve it as evidence and withhold effects pending reconciliation.
- Extra durable state complicates recovery. Exercise lost, torn and conflicting records and mixed legacy sessions before adoption.

## Migration Plan

Opt in only for newly authorized runs. No in-place migration or editing of enrolled policy. Publish I1–I3 compatibility and rollback behavior. Preserve old exact-only sessions. When disabling the new path, hold dependent operations and keep audit records readable without granting rights. Verify the offline correction before reconsidering M10 admission.
