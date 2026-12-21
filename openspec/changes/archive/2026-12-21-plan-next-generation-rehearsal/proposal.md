# Proposal

## Why

The approved architecture, capability specification and engineering criteria define the destination after the Unity CLI handoff, but the matrix gives prerequisites rather than a delivery sequence. A dependency-checked roadmap lets the team preserve existing work, quantify improvements and know when an implementation claim requires live evidence.

## What Changes

- Establish the roadmap in design.md, with gates for preserving pending work, proving compatibility and measuring the pre-optimization baseline.
- Assign one primary milestone to each of the 69 capabilities and 41 criteria, retaining every cross-cutting check from docs/requirements-traceability.md. Require exact coverage, prerequisite order and a final integrated rehearsal.
- Plan publication of the reviewed roadmap in docs/implementation-roadmap.md with a link from docs/README.md. Keep downstream implementation changes independently scoped.
- Identify where current rules require a separate superseding decision. No settled decision changes here.

## Capabilities

### New Capabilities

None. This roadmap organizes already approved requirements. The documentation-only change declares `skip_specs: true`.

### Modified Capabilities

None. The current architect-execution, execution-lifecycle, parallel-tdd and presentation-baseline contracts continue to apply.

## Impact

The governing inputs at 7563bc3 are docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md, docs/framework-capabilities.md, docs/engineering-requirements.md and docs/requirements-traceability.md. The handoff, decision log and current runtime specifications constrain every phase. Only planning and future documentation publication are in scope. No runtime API, dependency, branch promotion, provider use or implementation is authorized.
