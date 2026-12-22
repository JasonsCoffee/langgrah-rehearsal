# Design

## Context

See proposal.md and specs/worker-context/spec.md. In src/unity_coder/core, worker_context.select already builds a whole-text manifest and a separate editable excerpt. Its target collision check blocks a required read. The executor stores both text context and byte snapshots. Text reads can normalize line endings, so the two representations are not interchangeable.

## Goals / Non-Goals

**Goals** — Support a mandatory whole target on the first authorized method repair, preserve least disclosure for other inputs and recover a completed operation exactly once.

**Non-Goals** — No general expansion of component access, new provider schema, contract version, permission, dependency or change to test authorship, Judge review or publication. OpenSpec stays separate from runtime contracts and graph state.

## Decisions

### Keep the mandatory read independent of the edit interval

Allow the exact canonical target in the trusted required mapping after context_manifest verifies the supplied UTF-8 text. Use adapter path rules to reject conflicting spellings, including dependency aliases. A hint, diagnostic or optional dependency cannot grant this exception. Keep signature selection read-only and preserve progressive expansion checks. Jumping directly to component would incorrectly make the whole file editable.

Retain the complete text in the required files mapping and keep the method excerpt with its byte offsets and digest. Verify the original raw source separately against the snapshot, including BOM and CRLF. A normalized or partial substitute cannot satisfy a different hash. Keep symbol resolution behind StackAdapter. Preserve the existing compact-v1 reconstruction limits and reject every batch with an out-of-range edit before any write.

### Account for what is sent

ModelCodingWorkers.prepare must bind the exact required material, source, assignment, interval and destination to the request. Account for the whole serialized prompt, including repeated excerpt bytes and provider framing. Recheck the current policy, frozen inputs and reservations before dispatch. Refuse stale or missing pins, revocation and overflow without dropping context, broad fallback or a new cycle. Keep existing unpinned request identities stable.

### Distinguish replay from fresh dispatch

In LocalExecutionServices._code, validate the pinned original against the saved plan and byte snapshot. Require unchanged live inputs on fresh work. On replay, compare all other mandatory inputs normally. Only the original target may differ, and only if the exact worker identity, saved result, matching apply record and current integrated bytes agree under existing effect recovery checks. Do not skip the target check globally or repin the result. Preserve interruption reconciliation, current disclosure checks, per-unit defect classification, generated exemptions, contract_version and blocking verification.

## Risks / Trade-offs

- Higher input cost → measure the complete request and exercise exact-fit and one-unit-short limits.
- Accidental write expansion → freeze mixed valid and invalid edits against the same readable file and assert unchanged bytes.
- Replay hides a human edit → require independent agreement of both records and bytes, with negative tests for missing proof, revoked access and sibling drift.

## Migration Plan

Freeze new offline regression tests independently before production edits. Compare the same fixture across both routes, check actual transport and replay receipts, and rerun the existing controls. No stored record migration. To roll back, pause affected operations and return to the prior scoped implementation in isolation while preserving pending work, evidence and charges. Never replay a compact operation as a full-file request.
