# Design

## Context

See the archived W1 reproduction and brainstorm.md. The original grant covers the reviewed third-cycle parent. The accepted fourth-cycle candidate and its completion commit are separate identities. A successful receipt for one does not establish the others.

## Goals / Non-Goals

- Enforce D-33 through the existing blocking verification path and maintain the distinction between past evidence and current permission.
- Leave compiler policy, authority issuance, graph scheduling, budgets, accepted records and runtime formats unchanged. No private host edits, model requests or game work.

## Decisions

### Resolve current authority once per verification boundary

Share one guard between openspec_verify.accepted_pass (including pending reconciliation) and delivery_planning.Session.evidence. Thread the trusted revision_source through verify and both delivery assertions. Keep the default of three. Reject malformed versions, missing sources on four and versions above four even with a raised numeric ceiling. Preserve stricter host limits. A grant cannot come from the request, a worker, task files or a saved success.

Resolve the original compiler and published bundle from the trusted host. Require the host to authenticate the owner, project, predecessor hash and candidate, revision, evidence, run, expiry and exact inputs against its enrolled records. Compare the grant run to the requested run, the admitted contract digest and version to the verified records, and runtime bytes and lineage to the delivery chain where available. Reuse RevisionGrant.check and compiler admission against the original pinned source snapshot. Reject substitution, missing dependencies and resolver errors. Retain all independent review, current task, candidate and human checks. A direct grant check alone cannot prove publication.

### Separate original inputs from current task checks

The compiler reads the original planning files. After reconciliation the same task path may contain checked boxes. Resolve immutable originals under the host, and validate the current planning tree independently using existing checkbox rules. Never edit the current tasks to make a digest pass. If the generic delegated_apply verify CLI lacks a trusted source, refuse cycle four with actionable host guidance. Keep the host-backed API available. Do not dispatch Apply to obtain authority.

### Keep inspection independent

Retain delivery_archive.history integrity and inspect permission checks. Active verification against archived inputs must follow the same fresh authorization policy. Recheck before publishing current proof or relying on it for new effects, including reconciliation, archive continuation and controlled_delivery transfer. A stored receipt can describe a past action without permitting another one. Preserve existing idempotency, destination mandates and recovery. Denial cannot erase a prior charge, decision or successful transfer.

## Risks / Trade-offs

- Revalidating mutable planning files can cause false rejection. Test positive reopen after checkbox reconciliation as well as unrelated drift.
- A cached permission can outlive a grant. Revoke after a successful Verify and repeat in the same session and after restart. Check state and call counts across refusal.
- Test setup currently assumes a resolver-free pass. Seek approval for the minimal host wiring before changing the frozen fixture. Keep all existing assertions. Freeze independent negative cases before implementation.
- Keep paths adapter-defined, contract_version as the only cycle counter, and the checks stack-neutral. Use disposable local state. Keep all planning here separate from runtime proof.

## Migration Plan

Hosts using fourth-cycle Verify supply the trusted resolver and original inputs. A host that cannot do this retains historical inspection and stops current fourth-cycle certification. Rollback disables that path and preserves all evidence.
