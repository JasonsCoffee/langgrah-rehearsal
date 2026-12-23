# Design

## Context

See proposal.md and specs/creative-tools/spec.md. An indexed source, a scheduler reservation and a prepared presentation baseline answer different questions. None on its own establishes creative approval or a trustworthy render. The host must connect those records at the point of effect.

## Goals / Non-Goals

Keep decisions reproducible from small revision records and route actual effects through trusted adapters. Preserve offline operation without any editor, credentials or network. Exclude media authoring beyond the representative fixture, general visual scoring, local AI, replacement of frozen game assets and automatic delivery.

## Decisions

### Resolve approvals against immutable references

In src/unity_coder/core/creative_baselines.py resolve the intersection of applicable game, module, feature and shared-family constraints, including variation and affected asset revision. A last-writer policy could silently override a parent. Return inherited approval, bounded exploration or a reason to hold. Bind exploration to permitted alternatives, cost, time and outputs. A human may explicitly resolve conflicts within their authority. Recompute before final production.

Use core/authority.py decisions and separate versioned source, direction and render records. Link an approval to the reviewer, purpose, scope, parent revisions, exact candidate and representative preview digest. Keep the original comparison pair retrievable by revision. For promotion, derive affected checks from core/asset_index.py and artifact consumers, widening on unknown edges. Show that impact to the human. Publish a new reference and affected holds together against the reviewed predecessor and impact digest. Reject stale or worker decisions. Recover only a complete transition on restart, retaining rejected attempts and prior evidence. A mutable golden file would erase failed comparisons.

### Admit the operation through the existing host

In src/unity_coder/core/creative_tools.py define typed, stack-neutral requests and receipts. Pin operation, mode, requested outputs, input and candidate digests, baseline, provider, destination, limits, project, session and environment. Record actual versions, output hashes, diagnostics, evidence handles, usage and outcome. Offline inspection identifies the inspected snapshot without fabricating an editor session.

In src/unity_coder/creative_tools.py coordinate production_assets.Library, tool_sessions, scheduling reservations, authority, execution ledger and artifact holds. Validate on admission, immediately before effects, after callbacks and before disclosure or publication. Bind the trusted authorization domain and monotonic revision across the request so revocation followed by restoration still stops it. Reconcile uncertain charges before replay. Reuse the current ledger to avoid double reservation. Reject changed evidence even on cache hits. Share minimal authorized summaries and fetch larger evidence on demand.

### Separate adapters from the policy

- Sourcing uses Library ranking and preview caching before adaptation or generation. Record exclusions, rights, lineage and why adaptation cannot satisfy the variant. Use two explicitly selected providers behind the same adapter contract. Inspect actual decoded pixels, alpha, dimensions, format, slice boundaries, provenance and target import metadata independently of provider assertions. Stage untrusted results privately. Refuse automatic provider fallback.
- Resolve supported operations first. For uncovered script work, use a host-enforced isolated environment with read-only declared inputs, private bounded scratch, restricted child processes, denied unauthorized networking, resource caps and whole-job timeout. Verify effective controls before execution. Export only declared validated outputs after termination. A worktree, static scan or subprocess timeout alone cannot enforce these boundaries. Disable scripts when controls are missing.
- Extend adapters/unity through a companion to cli.py. Match CLI capabilities first, then explicitly managed extensions for gaps. Interactive control needs explicit scope. Correlate project, build or editor identity, session, operation and captured bytes independently of caller labels. Test an inspected snapshot, batch result, live scene edit and running player separately. Never commandeer or close an unrelated session.

### Keep acceptance independent

Independent test authors own synthetic cases, controls and live expectations before implementation. Host and adapter units cannot modify their checks. Offline fakes exercise policy only. The opt-in live harness records containment observations, actual engine outputs and provider receipts. A human inspects the representative preview and promotion impact separately. No simulation can close a live or review gate.

Keep StackAdapter path semantics, generated-file exemptions and reference checks. Preserve per-unit defect classification, blocking verification and contract_version as the only cycle number. OpenSpec planning never replaces specs/<NNN-feature>/contract.v<N>.json or runtime graph inputs.

## Risks / Trade-offs

- Incomplete host capabilities → Record the exact blocker per operation while independent work proceeds.
- Stale session or partial publication → Reject mismatches, retain diagnostics and hold consumers until the exact current revision is verified.
- Evidence exposure or cost → Use original synthetic fixtures, authorized destinations and small receipts. Keep raw files outside framework source. Flag new dependencies before introduction.

## Migration Plan

Start from the preserved pending M07 tree. Add opt-in operations without changing legacy callers or interpreting old presentation files as creative decisions. Validate restart, incompatible records and isolated rollback before enabling live cases. On failure stop affected work, reconcile effects, disable the new route and restore only authorized isolated copies. Retain usage, decisions, historical references and pending user work. Recheck compatibility before resuming.
