# Design

## Context

See proposal.md and specs/game-design-model/spec.md. The rebuildable knowledge index consumes scoped material. The production artifact registry publishes verified outputs. Original design evidence must survive index loss and can include unapproved material, so neither store owns this history.

## Goals / Non-Goals

**Goals:** Provide a deterministic, opt-in Python boundary from Harness sources to reviewable scope and a machine-readable change report. Keep synthetic test inputs separate from expected results.

**Non-Goals:** No real project ingestion, model calls, tool discovery, contract creation, live invalidation, dispatch or acceptance. Existing blocking verification, frozen ownership, generated-file handling, per-unit defect classification and contract_version remain unchanged.

## Decisions

1. **Source register (GDM-001).** The Harness supplies its own isolated store and allowed input roots. A typed reader accepts bytes, kind, source ID, revision, locator and expected digest. Resolve file inputs within the allowed root using adapter path rules. Retain content by SHA-256 with immutable revision records mapping logical sources to blobs. Validate all references and expected predecessor before publishing a versioned manifest atomically under a writer guard. Reject rebinding, corrupt state and unsupported formats. A path alone cannot identify historical bytes.
2. **Derived intent (GDM-002).** Parse a structured synthetic document and media references into anchored observations. Keep subject type separate from assertion category, approval state, scope and dependency links. Include source revision, fragment locator and digest. Resolve scoped logical IDs from stable anchors. Hash canonical semantic fields and sorted relationships separately from document location and layout. This avoids both positional identity and blind content matching.
3. **Decision history (GDM-003).** A trusted Harness authorizer checks actor, action, affected scope and exact evidence at resolution. Treat imported text as data. Append the decision with predecessor links, reject stale or unauthorized resolutions and retain both sides. Hold conflicted subjects and their dependent closure until reconciled. Timestamp order alone could restore excluded work. Present the surviving exclusion, unrelated feature and subsequent resolution to the human reviewer.
4. **Synchronization (GDM-004).** Compare complete source revisions by scoped ID. Record removals as history and surface duplicate or missing anchors for review. Do not infer deletion from partial input. Traverse supplied reverse links with a visited set from changed requirements through planning records, units, outputs and checks. Report reasons and prior evidence references. Missing edges widen review to the uncertain scope. Return existing state and an empty incremental report on exact replay, retaining unresolved holds. Avoid blanket invalidation of compatible records.
5. **Selection (GDM-005).** Filter by current approval and satisfied dependencies before ranking by recorded priority and stable ID. Missing or cyclic prerequisites block affected proposals. Render the inventory, source pins, reasons, assets and proposed scope in stable order. Compare proposed spec edits to approved scope and report discrepancies. Automatic synchronization into live plans could bypass human decisions. The compiler must recheck pins before using this view.

## Risks / Trade-offs

- Accidental authority through fixtures → separate synthetic credentials from input documents and freeze negative tests before implementation.
- Incomplete trace information → list unknown effects explicitly. No reuse or execution decision is made here.
- Structured extraction limits coverage → keep format-specific parsing outside the stack-neutral model. Include a real byte-level replay test and an independently authored expected inventory.

## Migration Plan

Initialize only in a new Harness-owned location. Run the frozen register, classification, authority, synchronization and selection tests offline and record GDM-003 human review separately. Existing consumers require no migration. To roll back, disable the reader, retain history and use the previous checkout. Do not downgrade or erase stored records.
