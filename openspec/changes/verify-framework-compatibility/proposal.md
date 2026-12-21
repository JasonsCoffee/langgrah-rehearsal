# Proposal

## Why

M01 needs a measurable reference before adopting pending changes. A passing test suite alone cannot show whether an older run remains inspectable or whether replay preserves accounting and acceptance boundaries.

## What Changes

- Require the verified preserve-framework-baseline handoff before Apply. Freeze and measure five synthetic cases before admitting any optimization.
- Add offline adapter, ownership and failure checks and a per-format compatibility matrix backed by copy-only migration and history drills.
- Compare original and candidate accounting, verify two clean checkouts at one exact candidate commit and publish reproducible setup and discovery evidence.

## Capabilities

### New Capabilities

- `framework-compatibility` — Reproducible offline regression measurements and evidence of storage, history and execution compatibility.

### Modified Capabilities

None. Existing runtime recovery, ownership, verification and human acceptance requirements remain in force.

## Impact

Complete M01 evidence for ARC-001, ARC-003, ARC-004, G1–G4, H1, I1–I3 and J1 together with the preceding change. Follow docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/requirements-traceability.md, docs/engineering-requirements.md and docs/decisions.md. Scope covers offline tooling, fixtures, documentation and isolated evaluation of reviewed sources. Exclude new optimizations, paid calls, live data conversion, automatic grant renewal, branch promotion and delivery.
