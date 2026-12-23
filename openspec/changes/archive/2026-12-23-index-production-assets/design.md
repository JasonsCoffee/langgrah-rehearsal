# Design

## Context

See proposal.md and specs/production-assets/spec.md. M04 knowledge_index.Index projects authorized Source records into SQLite and removes links outside that projection. A missing link there cannot establish that an asset has no dependencies. M06 provides resource admission and protected tool sessions. Asset queries must preserve those boundaries.

## Goals / Non-Goals

**Goals**

Give the Architect a callable, revision-bound inventory, impact, selection and inspection workflow. Make repeated searches cheap and prove eligibility at use. Keep derived state private and rebuildable.

**Non-Goals**

No visual workspace, live scanning, source mutation, approval promotion, generator or provider integration. This slice consumes existing approvals and trusted observations. It changes no runtime contract, grant, graph, storage migration or public command.

## Decisions

### 1. Anchor identity in trusted records

The host supplies pinned source manifests, including the project namespace, stable IDs and native mappings. A move updates a locator. Distinct IDs can share content. Reject conflicting mappings, unverifiable metadata or stale observations before promoting a snapshot. A path or byte hash alone loses identity or rights.

Keep opaque native keys and typed records in core/asset_index.py. Let adapters validate native identity, path case, subassets and import evidence. For Unity reuse adapters/unity/presentation.py and its observed serialized mapping rule. A generated sidecar exemption cannot bypass frozen identity. Use confined relative paths and reject escapes.

### 2. Derive scoped search and impact

Use a private versioned SQLite projection per project, worktree and access scope beside the existing knowledge index. Reuse its fingerprints and asset Source lookup without altering its schema or replacing other knowledge. Bind projections to the same manifest generation and reject mismatches. Preserve required-edge completeness in the trusted projection before filtering. Share only authorized reasons.

Update changed records and edges transactionally, including withdrawals. Store source, export and consumer links with exact revisions and certainty. Walk reverse edges across old and new snapshots with a visited set. Record affected chains, changed pins and unresolved dynamic uses separately. Missing mandatory evidence or an unresolved required edge blocks the affected choice. Preserve unrelated pins. A full rebuild must reproduce incremental queries. Never promote worktree observations into accepted history.

### 3. Select under current authority

Expose a typed host entry in unity_coder/production_assets.py. Pass the authorized snapshot, intended use, compatibility constraints, recipient and destination. Validate applicability, rights, approval and dependency closure before ranking. Prefer exact compatible reuse, then permitted adaptation with explicit gaps. Return a reason for ties requiring a decision or no match. Similarity cannot override a pin. For published inputs retain production_artifacts.Registry hold and use checks. A result is a selection, never a new grant.

### 4. Separate rendering from disclosure

Use core/asset_previews.py for progressive requests. Render only on explicit demand through injected, resource-admitted adapter operations. Use deterministic offline doubles. A sheet combines labeled thumbnails. Detail and native inspection require an explicit selection. Bind cache entries to namespace, stable ID, content and import hashes, effective dependency revisions, view type, camera, lighting, dimensions, renderer and environment. Include ordered member keys, labels and layout for sheets. A whole-library generation key would invalidate unrelated hits.

Verify input pins and permissions before work and again before returning results. Publish verified bytes and digests atomically to private storage. Reject damaged or incomplete entries. Require current disclosure authority for the exact material, purpose, actual recipient and destination, including every sheet member. Build review packets from the approved selection only. A cache hit grants no access. Report actual render, hit, denial and transport counts without private payloads or assumed token savings.

## Risks / Trade-offs

- Hidden references → expose uncertainty and withhold affected reuse without revealing restricted identities.
- Concurrent changes → require matching generations and recheck selected revisions at consumption. Fail closed on stale or incompatible state.
- Misleading offline evidence → the test owner freezes manifests, spies and assertions before implementation. Count actual callbacks and compare hashes. Defer real rendering, style review and generation claims.
- Accidental coupling → keep native parsing behind adapters. Preserve blocking verification, per-unit defect classification, ownership and contract_version. OpenSpec stores planning only.

## Migration Plan

Opt in through the new callable host boundary on a disposable library. Compare incremental and rebuilt views before enabling consumers. To roll back, disable the new boundary and return to the M06 handoff 3c270db in a separate checkout. Bypass derived state and preserve authoritative sources, approved references, ledgers, verification evidence and pending edits. Never infer approval from cached data.
