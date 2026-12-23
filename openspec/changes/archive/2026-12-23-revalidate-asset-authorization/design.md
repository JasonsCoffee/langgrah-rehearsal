# Design

## Context

The archived W1 evidence and fresh offline replay identify a gap between the first permission check and the last. In src/unity_coder/production_assets.py, search and select finish by checking only the inventory generation. Preview and review call _members multiple times. Every pass still checks different members at different moments. The cache guard serializes writes to a key and has no control over host revocation.

## Goals / Non-Goals

**Goals**

Withhold stale choices, metadata, labels, preview bytes and packets on the same request. Preserve ordinary cache reuse, recipient checks and independent work. Make both recorded orderings deterministic in offline tests.

**Non-Goals**

No change to grant issuance, registry storage, asset revisions, adapter identity rules, preview formats, live tools, billing or transport. Do not grant permission based on a revision alone.

## Decisions

### 1. Bind one host revision to each operation

Add a keyword-only authorization revision reader to Library. Missing evidence must deny the operation before work. Use a host-controlled, immutable, non-repeating revision scoped to the authenticated host and applicable policies. A domain identity and monotonic sequence are sufficient if the host changes the domain on reset. Include grants, eligibility of published inputs, current rights, expiry, recipient and destination policy. The host must publish changes coherently with the corresponding decisions, including changes made inside callbacks. An update in progress is unavailable. A digest of present permissions misses revoke-then-restore.

Capture the revision once before the first lookup. Keep it local to that call and pass it through nested operations. The host supplies an atomic current-revision comparison as the decision point immediately before an effect or return. A later revocation governs later effects. Keep the existing per-member current and permit checks, generation validation and exact material checks. A stable revision cannot turn a denied check into permission.

### 2. Check the whole result

In search and select, collect results privately. Validate the original revision after the last eligibility callback and inventory check, before any outcome including ties, adaptation or missing reasons. Apply the same rule to all requested members and their transitive inputs through _members. Repeating a sequential scan alone leaves the same race.

For preview and review, pass the original revision through _inspect and the existing checks in src/unity_coder/core/asset_previews.py. Check before admission, before invoking the renderer, before publishing a new result and before returning cached or fresh data. Validate the recipient and byte-specific permission before the local disclosure check, then recheck after that callback and all final member checks. Never reset the revision inside a nested check. Do not hold an authorization lock across rendering or user callbacks.

### 3. Deny without replay

On missing, malformed, changed or unreadable evidence, route through a single safe denial. Do not include asset IDs, policy values, labels, private errors or bytes. Preserve valid cache entries and the actual render count. Do not charge a denied hit as a successful return. Respect the scheduler's distinction between known refusal and uncertain interruption. Settle known completed work and release its claim without masking unrelated failures. Avoid automatic retries. A fresh request starts from current permissions.

The revision belongs to the authorization decision only. Putting it into the render key forces needless refreshes after grants change. Existing cache digests, dependency pins, view inputs and inventory checks remain required.

## Risks / Trade-offs

- Incomplete host coverage → document the required update protocol, deny unsupported configurations and test unavailable evidence. A host that silently omits revocations cannot provide this guarantee.
- Overly broad invalidation → scope revisions to the relevant policy domain where possible. Verify fresh independent requests still work and cache hits survive.
- Flaky timing → use deterministic callback interleavings in a new regression module. Preserve existing assertions and migrate only synthetic host wiring before freezing. No sleeps or live accounts.
- Boundary drift → keep policy orchestration in the host and generic checks in core. Preserve adapter path rules, ownership, generated-file rules, per-unit classification, blocking verification and contract_version. OpenSpec planning stays separate from runtime contracts.

## Migration Plan

Update the sole in-tree host fixture and docs/production-assets.md together with the new boundary. A static synthetic policy can use a stable revision only while it is actually unchanged. Mutable tests must advance it on every transition. External hosts must supply equivalent evidence before enabling the service. If migration fails, disable affected operations and preserve all existing cache, source, grant and accounting records. Do not restore an unchecked return path.
