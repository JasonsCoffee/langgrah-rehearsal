# Design

## Context

See proposal.md and docs/post-m10-readiness-audit.md F1–F2. M01 source capture creates bundles and stores pending blobs. M11 needs evidence of custody without importing them. The approved audit adds one document to M10. It is the baseline under examination even while M11 tooling changes in a separate worktree.

## Goals / Non-Goals

**Goals**

Produce an externally stored versioned record and independently checkable summary. Separate immutable source identity from dated observations about mutable worktrees and refs. Report which comparison failed.

**Non-Goals**

Do not select a release version, refresh onboarding guides, certify a binary, exercise recovery on a real checkout or promote branches. No runtime graph, adapter, test ownership, cost or authorization rule changes.

## Decisions

### 1. Establish trust outside the record

Use a Python maintainer command under scripts with capture and check modes, using existing Git and standard library facilities. Supply trusted repository identity, required refs, expected commits, evidence pins and custody declarations independently of the manifest. Anchor this handoff to bc44c7a6c065b667cddfe7cf43e6cdd11980acbc. Check its direct parent 334460fee6fc660bfb4dce37f236108f4908d0f5 and the latter's parent a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. Retain d7a76f5 as the separate M01 compatibility reference. Reject unexpected parent sets.

Read origin's symbolic HEAD and exact branch tips for its target, main, codex/rehearse-end-to-end-production and codex/post-m10-readiness. Resolve the DAG and enumerate unique commit and path deltas locally. Record time and rollback commit IDs. Re-observe on each current check. Never promote cached tips to live proof. Missing objects or changed tips require a new reviewed observation. Use local bare repositories offline. Keep remote reads explicit and separate from deterministic tests.

### 2. Keep release inputs distinct from worktree custody

Enumerate the pinned Git tree recursively with exact paths, modes, object IDs and byte digests. Compare complete sets against a fresh enumeration before trusting any exclusion. Bind uv.lock, pnpm-lock.yaml, pyproject.toml, package.json and Python version settings. Record Git, Python, uv, Node, pnpm, OpenSpec, platform, line-ending and filter settings without raw environment dumps. Carry a reviewed inclusion policy and explicit exclusion categories. Reject private receipts, credentials, game data or unsupported object types rather than silently filtering a tracked leak. Include approved synthetic fixtures. Avoid executing candidate files or checkout filters.

Enumerate worktrees using porcelain records and literal paths. Reuse M01 layer semantics without invoking its bundle capture or restore. Record private checkout IDs, branch or detached state, commit, index entries, tracked edits, deletions and non-ignored untracked hashes separately. Record ignored outputs as excluded classes. Require one explicit owner and preservation disposition per checkout, including the active M11 checkout. Keep unknowns blocked. Detect hidden entries, conflicts, unsafe links and unreadable paths. Never copy pending payloads. Compare observations before and after collection with optional Git locks disabled. Use a stable observation window after implementation edits and before updating tasks. Later edits require a fresh current check. A previous observation remains historical.

### 3. Explain historical identity without rewriting evidence

Read the pinned M10 verification report and audit from the approved commits. Verify their identities against trusted inputs, including the original assessment digest and measurement references. Reproduce the ordered M10 input selection in scripts/production_rehearsal.py over the approved committed bytes, verifying the expected 396 entries and their path coverage. Compare the calculation using the documented original parent with the historical 51b19321 digest and the M10 revision with 312379ed using full values from the audit. Check the audit adds only its document. Report the audit identity separately. Never override HEAD in the real assessor. Treat reproduction as a comparison, not a new vote. Reference private evidence by published digest only. State its inspection limits. Never claim to have reopened private records from a digest.

### 4. Verify independently and disclose minimally

Write a new private version-one manifest outside all checkouts, refuse reused or redirected destinations, and publish only complete records atomically. Bind the caller-retained digest over canonical bytes. A separate process must reject duplicate keys, unknown versions, extra or missing fields, tampering and stale sources even if the input is self-consistent. Report verification success only with matching trusted pins and all required checks. Give nonzero status and a safe reason on failure. Keep a stable source digest separate from variable observation timestamps. Publish only allowlisted relative identifiers, counts, approved digests, unresolved reason codes and evidence limits. Suppress raw errors, local paths and remote credentials.

Version one supports read and compare only. No migration, resume or authorization. Keep OpenSpec planning separate from runtime contracts. No stack imports in core, path case folding, changes to generated-file ownership, contract cycles, blocking checks or per-unit defect classification. Independently freeze synthetic fixtures and tests before tooling. Exercise all spec scenarios with disposable Git histories and subprocesses. Record separate real observation evidence during Apply.

## Risks / Trade-offs

- Concurrent updates → compare complete start and end observations, withhold current status on drift and document the absence of a cross-repository transaction.
- Checkout normalization → compare exact tree bytes and disclose working-byte differences. Never normalize historical evidence to force a match.
- Missing custody or unavailable origin → preserve unresolved entries and request only the missing evidence. No automatic repair.
- Self-reference → keep private records external, compare the fixed handoff tree and identify the inspecting tool separately.

## Migration Plan

Introduce opt-in tooling and document the format beside the operator procedure. No existing store is rewritten. On failure stop using the new tool, retain the last complete record and recheck the approved audit commit in isolation. Leave every ref, pending layer, historical report and usage ledger in place. Defer the actual rollback drill to M11.3.
