# Proposal

## Why

M07 verification found that revocation during one request can leave a stale model recommendation or expose a cached sheet containing a revoked member. Checking inventory freshness alone cannot establish that the permissions still hold.

## What Changes

- Require one consistent authorization decision across each asset search, reuse or adaptation selection, preview and local review packet, including required dependencies and destinations.
- Withhold stale results on the current request. Keep unaffected work available on fresh requests without replaying renders or sending material.
- **BREAKING** Asset hosts must supply a trusted authorization revision covering all applicable permission and eligibility changes. A host lacking this evidence cannot serve asset results.
- Freeze deterministic regressions for both W1 cases, revocation between checks, stable cache hits and safe denials.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-assets` — add a request-wide consistency requirement for mutable authorization across discovery and inspection.

## Impact

Corrective M07 follow-up to index-production-assets under docs/implementation-roadmap.md. Recheck KNW-003, KNW-004 and E1 against docs/framework-capabilities.md, docs/engineering-requirements.md and docs/requirements-traceability.md. Pass both archived W1 reproductions without stale results, extra renders or unauthorized packet disclosure.

Scope includes the callable asset host, preview checks, synthetic host setup, offline regressions and docs/production-assets.md. Preserve production-authority, publication pins, inventory generations, cache identity, accounting and presentation rules. No new dependency, live provider, game edits, creative approval, graph or runtime contract changes. Leave authorize-creative-tools separate.
