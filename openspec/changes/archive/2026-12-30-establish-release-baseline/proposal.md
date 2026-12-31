# Proposal

## Why

M10 proved a synthetic Windows study on a measured working tree. The M11 maintainer needs to distinguish that evidence from the published commit, the subsequent audit and mutable branch tips before selecting a release candidate.

## What Changes

- Establish a read-only source baseline for the approved bc44c7a handoff. Identify the remote default, main, M10 and audit refs, their exact tips and ancestry. Report divergence or unavailable provenance explicitly.
- Inventory every registered worktree privately with its owner, disposition and state. Preserve pending layers independently of the committed distribution.
- Bind complete tracked inputs, locks, environment, exclusions and rollback references to a versioned manifest. Reconcile measured and committed identities against original evidence without transferring authority.
- Require independent readback. Block mismatches, missing or private inputs and stale observations. Provide a portable, redacted outcome with actionable reasons.

## Capabilities

### New Capabilities

- `release-baseline` — establish and recheck source identity, checkout preservation and evidence provenance before release qualification.

### Modified Capabilities

## Impact

M11.1 addresses F1 and the inventory portion of F2 in docs/post-m10-readiness-audit.md. Follow docs/implementation-roadmap.md, docs/requirements-traceability.md and docs/storage-compatibility.md. Preserve framework-source-preservation, framework-compatibility, assessment-evidence and production-rehearsal semantics. ARC-001, ARC-003, ARC-004 and G1–G4 guide boundary, ownership and rollback checks. I1–I3 and J1 constrain compatibility and reference preservation.

Add maintainer tooling, offline tests and operating notes. Accept only when all registered checkouts are accounted for, a clean independent check reproduces the pinned baseline, negative controls block, and source and historical records remain unchanged. No new dependency, runtime contract, migration or target change. Defer guide refresh to M11.2, two-environment qualification and rollback rehearsal to M11.3, and host onboarding to M12. No promotion, cleanup or publication.
