# Design

## Context

See proposal.md and the archived GDM-004 warning. The register preserves ordered evidence. The visible item map deliberately drops ambiguous matches. Treating this projection as the entire comparison baseline loses earlier presence. A single global fallback to an older snapshot would repeat unrelated changes already reported.

## Goals / Non-Goals

**Goals:** Correct adjacent comparisons for the same design document and scope. Survive restart using the existing register. Keep deterministic results, existing impact fields and ordinary comparisons.

**Non-Goals:** No additional persisted state, migration, external parser, compiler integration, approval recovery, automatic specification edits or dispatch. Leave authoritative evidence, the archived change and frozen tests intact.

## Decisions

1. **Reconstruct only comparison evidence.** In src/unity_coder/core/design_sync.py derive prior observations from the trusted old model history using existing extraction and identity semantics. Restrict lookups to the same scope and document. Respect image and decision pins at the observation being compared. Process relevant revisions in order, sharing work across unresolved anchors. Avoid recursively comparing every pair. An old version of an item must never enter the new eligible inventory.
2. **Distinguish absence from missing information.** A unique observed anchor records presence. A duplicate for that anchor, an omission from partial input or an unidentifiable row that could cover the omission cannot establish absence. Keep the previous reliable state in those cases. A complete revision that demonstrably omits the anchor establishes absence and ends the search for earlier presence. Other known duplicate IDs must not mask this removal. Never infer a prior item from an ambiguous-only observation.
3. **Compare and propagate per identity.** Apply the existing classification to conclusive evidence. Preserve uncertainty and wider review while unresolved. For a returning anchor compare semantic content and decision state separately from temporary invisibility. Preserve loss of approval even on an unchanged return. If absence was already confirmed, a later return is a genuine addition. Walk supplied reverse links with the existing cycle protection and missing-link fallback. Compare the settled revision to itself to prove replay produces no new effects. A repeated query on the same old/new pair remains deterministic.
4. **Keep runtime boundaries.** No adapter changes, path comparisons, stack-specific behavior, changes to ownership, generated files, defect classification, contract_version or blocking verification. Maintain the public comparison signature and read-only inputs. Freeze a separate regression file before any production edit. The existing test_game_design.py remains an independent control.

## Risks / Trade-offs

- History traversal costs more than a visible key comparison → reuse existing projections where possible and avoid reading later evidence into an earlier record.
- An incomplete baseline could look definitive → use trusted register history, widen review when identity cannot be established and document that a filtered history is insufficient.
- Duplicate reports after unrelated edits → test independently settled removals alongside a prolonged gap and replay.

## Migration Plan

Run offline against disposable Harness registers. Reopen the same stored records without rewriting them. To roll back use the previous reader with the last reliable baseline and retain unresolved holds for manual reconciliation.
