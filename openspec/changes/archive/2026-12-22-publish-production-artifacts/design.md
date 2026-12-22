# Design

## Context

See proposal.md. Existing workspaces check code ownership. Handoff preserves pinned questions. Neither is an artifact catalog. Use the same private atomic storage, guards, deterministic fingerprints and host policy callbacks. Keep OpenSpec records separate from runtime state.

## Goals / Non-Goals

**Goals** — Supply isolated integration with exact bytes, preserve old evidence without stale reuse and stop discussion loops deterministically.

**Non-Goals** — No provider dispatch implementation, asset creation, public distribution, new schema for existing contracts or replacement of blocking verification, acceptance or accounting.

## Decisions

### Immutable publication

Use a private per-project, per-run namespace. A host-owned verifier must attest the complete record, including checks, interface, dependency pins and limitations. Compute byte and manifest hashes. Serialize compare-and-publish against an explicit predecessor under a guard. Handle exact retries without restoring older heads. Store immutable bytes with metadata in one versioned snapshot for small offline workloads. Mutable paths could change after verification.

### Eligibility at use

Require named pins with revision, hash and interface. Recheck the full dependency closure and consumer permission immediately before isolated use. Compute holds from exact edges and current heads on every lookup. A stale edge stays stale even when the replacement has the same interface. Historical inspection is a distinct operation. Keep prior checks and unrelated artifacts intact. Generic core receives bytes, never stack-specific paths. Existing adapter rules, test freeze, per-unit classifications and verification gates remain unchanged.

### Discussion

Use an existing authorized Handoff question and its assignment as stable identity. Persist the configured limit and escalation destination. Reserve a turn before invoking the host callback, retain pending state on interruption and store answers or a deterministic escalation. Keep caller operation IDs idempotent. A restart cannot reset the limit. Use the normal authority and accounting boundaries for any future paid transport. A summary cannot change contract_version, grants or approval.

## Risks / Trade-offs

- Whole-snapshot cost → limit this implementation to private host storage for bounded artifacts. Avoid a second blob store until scale requires it.
- Concurrent replacement → serialize admission and isolated use. Consumers must recheck at each subsequent effect.
- Missing or corrupt state → explicit initialization and version checks, no automatic reset.

## Migration Plan

Add new version-one stores only. Preserve old handoffs, ledger and current project state. Roll back by stopping consumption and retaining records separately. No conversion or deletion.
