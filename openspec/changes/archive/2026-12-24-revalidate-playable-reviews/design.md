# Design

## Context

See proposal.md and the archived review-playable-candidates/verify-report.md. The host already serializes actions and the decision book guards history. Scope equality cannot establish that all mandatory checks still pass. The study already replays the original pair independently of its local browser.

## Goals / Non-Goals

**Goals**

Make current eligibility authoritative at the decision boundary. Provide explicit historical inspection with the same protections as original media access. Keep offline tests deterministic and verification synchronous.

**Non-Goals**

No change to the approved rubric, acceptance authority, player adapter, runtime contract layout, cycle numbering or delivery workflow. No copying private originals into Git or editing past decisions.

## Decisions

### W1 — Bind eligibility to the guarded decision

In src/unity_coder/playable_review.py obtain scope and eligibility together from one trusted observation. Eligibility includes all mandatory checks and the current independent assessment. Wire every operational decision book, including reopen and completion paths, to this observation. Preserve the existing pure scope fixture contract for offline callers while preventing any operational path from relying on a submitted Boolean.

In src/unity_coder/core/playable_review.py recheck scope, actor and eligibility inside the existing decision guard on entry and immediately before publishing an approval. Serialize eligibility changes with publication using the same host boundary or a conditional write against a monotonic host revision. If consistency cannot be established, refuse the write. A second unsynchronized read alone leaves a race. Keep lock order consistent with the outer action guard and avoid recursive inspection or model calls while locked.

Use the same predicate for completion, UI state, CLI and idempotent replay. Never convert a prior receipt into fresh authorization. Preserve the existing history and scope rules when eligibility returns. Keep authorized rejection and change requests available when approval is blocked. Freeze separate tests for withdrawal during submission and after both votes, including a failed final read.

### W2 — Explicit historical inspection

Extend scripts/verify_playable_review.py with a dedicated archive inspection mode. The operator selects a single archive identifier under the trusted planning root and supplies the independently retained original delta digest. Validate the exact expected change, capability, worktree, profile, host, source, evidence, assessment and historical decisions. Reject foreign paths, links, traversal, substitutions and ambiguous selections. Never discover a replacement by date, use the synced main spec as a substitute or accept a browser path.

Reuse existing replay, scoped media, loopback session and CLI inspection. Bind the mode and archive identity to the session and observation. Revalidate authority, archive and dependency pins before disclosure and on subsequent reads. Expired or invalid observations clear the affected panes. Present historical decisions distinctly from active approval readiness. Allow only inspection, freshness and authorized media reads. Deny every mutation at the host before acquiring effect locks, writing intent or opening a process. Hide launch and decision controls. Separate ephemeral session files from immutable evidence and live sessions.

Keep archive resolution in the study host. The portable core owns eligibility and cannot import Unity or OpenSpec paths. No change to adapter case rules. Existing active sessions continue to require their registered route.

## Risks / Trade-offs

- Concurrent withdrawal → use deterministic interleavings with identical scope and a final publication barrier. Check the durable file after restart.
- Historical authority mistaken for current permission → require a fresh inspection grant, isolate credentials and refuse cross-mode requests.
- Missing private study → retain offline results separately and leave live acceptance open until the original authorized evidence is available.
- Test drift → freeze new synthetic tests and the complete existing suite before implementation. Preserve earlier freeze manifests.

## Migration Plan

Add the restricted inspection entry point alongside active review. Reopen the M09 archive with the original externally pinned inputs and compare CLI and browser before and after restart. Confirm unchanged decision and evidence hashes. To roll back, close archive sessions and disable their entry point. Keep approval writes blocked if current eligibility cannot be checked. No data migration is needed.
