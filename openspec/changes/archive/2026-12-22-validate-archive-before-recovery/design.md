# Design

## Context

See proposal.md and specs/execution-lifecycle/spec.md. In src/unity_coder/core, transitions.validate_transitions checks retired steps. Its early continue for a current ended step leaves the archive at that index unchecked. executor._validate_terminal validates the active result. Neither the active receipt nor valid host proof resolves a disagreement with an existing archive.

## Goals / Non-Goals

Establish consistency while the checkpoint is still stopped and keep it through publication. Preserve the existing lease protocol, explicit permissions, review routing and crash boundaries. Exclude changes to accounting policy, result formats, runtime contracts and adapter APIs.

## Decisions

### 1. Check the archive for the current stop in shared validation

Use the existing confined archive_name path under the run folder, with contract_version and the one-based step index. The original cycle retains its existing layout. Reuse the complete recorded JSON result comparison across the current and retired paths. Compare all fields and types independent of formatting. Fail closed on unreadable, malformed or conflicting content. Identify archive reconciliation in worker and inspection messages without exposing private evidence.

A missing file is normal before first retirement. Preserve the existing rules requiring evidence during retirement and an archive after retirement. Keep active receipt checks intact. A matching archive cannot replace the active result at an ordinary stop or confer permission. Checking only in the worker leaves direct executor and authenticated review paths exposed.

### 2. Revalidate across callbacks and writes

Use the shared check on inspection and executor reads. Verify the same stop after host permission and reconciliation callbacks, before leased accounting and before proof publication. Preserve the single owner query per attempt. Under the executor guard, validate the original checkpoint and archive after direct reconciliation or review scope checks and before issuing the transition. Reuse the existing guarded retirement checks. A check solely inside transition issuance would occur after the bounded worker could already publish proof.

Keep host callbacks outside ledger guards and preserve lock order. On initial conflict, do not finish pending ledger writes or consume consent. On later drift retain completed accounting, preserve external evidence and refuse the next transition write. Keep prior authenticated decisions intact. Never infer settlement or issue a replacement.

### 3. Establish independent evidence

The test author freezes new offline fixtures before production edits. Compare file bytes, consent counts, service effects and balances, since a wait alone misses W3. Use existing W1 and W2 controls unchanged and compare two fresh reconnects with a control. Place the evidence in this planning change. Keep core stack independent, verification blocking, adapter path rules, generated exemptions and per-unit defect handling unchanged.

## Risks / Trade-offs

- [Additional reads] → Check the expected step path only. Avoid scanning unrelated archives.
- [External changes between checks] → Keep the trusted lease and guarded publication model. Stop on detected drift. No guarantee against arbitrary concurrent writers outside that protocol.
- [Old inconsistent histories] → Keep records available for inspection and require host reconciliation. Never rewrite or remove conflicting evidence automatically.

## Migration Plan

No conversion. Run the frozen matrix on isolated state before adoption. For rollback pause affected workers, retain all later receipts, charges, approvals and holds, and inspect a copy of the pre-change composite. Keep conflicting runs paused.
