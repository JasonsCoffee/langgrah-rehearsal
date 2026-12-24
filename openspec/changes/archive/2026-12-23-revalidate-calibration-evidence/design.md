# Design

## Context

See proposal.md and the character-preview delta. The replacement manifest pins the conversion report relative to the private study root. The report in turn pins measurements and renders relative to the calibration stage. A valid outer digest alone cannot establish that the files still exist.

## Goals / Non-Goals

**Goals** — Give planning, integration, live exercise and replay a consistent, blocking check for the same retained evidence. Keep failures diagnosable without writing to the evidence directory.

**Non-Goals** — No general manifest graph, new runtime contract, capture regeneration, model changes, migration or new authorization policy. The original camera, visual thresholds and player identity rules remain in effect.

## Decisions

### Verify the existing chain at the host boundary

Keep orchestration in scripts/verify_character_preview.py. Share the conversion checks already used in motion and plan with the later consumers. During initial preparation validate the report against the approved review. Once replacement is pinned, authenticate the replacement bytes against the host digest and require the exact stage-relative conversion.json entry before interpreting the report. Check the digest of the same bytes parsed, review identity, passing conversion and nonempty, well-formed path and SHA-256 pairs. A missing entry must fail even if another report exists nearby.

Resolve each recorded file beneath that stage using existing confined paths and portable manifest checks. Preserve adapter path semantics. Refuse escapes and malformed paths before reading their targets. Report a safe relative identifier for drift or the report name for unsafe input. Never enumerate current files to reconstruct expected hashes. Flattening these pins would invalidate the original approvals.

### Recheck where effects begin

Use the same validation from candidate, which already protects exercise and audit. Recheck under the existing scene claim before staging and on final verification. Check before each launch, including between player build and player start, and before issuing a successful audit or writing a fresh handoff. Keep earlier successful effects and interruption claims intact. A single early check cannot detect a file disappearing during a build.

A failure leaves existing receipts and decisions readable as history. Replay cannot produce new receipts, migrate records or authorize work. Keep full build checks and the existing externally pinned historical replay path. No fallback to metadata-only success.

### Independent evidence

Test ownership covers synthetic temporary packages and fake launch, build and receipt boundaries in tests/test_calibration_evidence.py. Capture behavioral failures and freeze the full test set before implementation. Exercise intact, damaged and restored inputs across candidate, exercise and audit. Preserve the existing test suite. Reopen the accepted handoff read-only as separate evidence. Core stays engine-independent. No changes to graph execution, contract_version, ownership exemptions or per-unit verdicts.

## Risks / Trade-offs

- Repeated hashing adds local reads. Restrict reads to the pinned set and avoid cached verdicts across effects.
- Concurrent mutation can occur between checks. Validate at each boundary under existing ownership rules. No claim of atomic filesystem snapshots.
- Private evidence may be unavailable on another workstation. Record that limit separately and retain the offline suite.

## Migration Plan

No records change. Deploy the runner with the existing package layout. If validation fails, withhold dependent work and retain the original package for diagnosis. Roll back the runner independently while keeping affected replay on hold.
