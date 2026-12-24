# Proposal

## Why

The M04 policy can reclaim eligible scratch files, but production does not yet register those files or preserve an accepted package independently of its workspace. M08 exposes that gap because Pip's accepted build relies on sources, approval evidence and calibration records held outside its successor folder.

## What Changes

- Register outputs as they are produced and reconcile existing packages from verified manifests. Apply Q10 tiers across approval, supersession, interruption and restart.
- Preserve an accepted revision and its dependencies in a separate private store. Verify independent recovery before reporting durable retention.
- Expose read-only usage and cleanup previews. Connect authorized execution to the existing reclamation policy with fresh ownership, reference and edit checks.
- Exercise the workflow on isolated copies of Pip, protecting the original, all prior decisions and ongoing M08 verification work.

## Capabilities

### New Capabilities

- `production-retention` — Manage production records from creation through preservation, storage reporting, controlled reclamation and recovery.

### Modified Capabilities

None. Compose the existing worker-context retention policy, production-artifacts revision checks, production-controls authority and character-preview evidence rules without changing their guarantees.

## Impact

This M08 integration of KNW-006 precedes M09 and supports verify-integrated-media. Governing references are the Q10 design, docs/implementation-roadmap.md, docs/framework-capabilities.md and docs/engineering-requirements.md F6, G4 and I1–I3. Changes during Apply would affect host controls, lifecycle registration, private storage, the character runner, offline tests and operator guidance.

Acceptance requires an observed production caller, an exact storage breakdown, safe preview and execution, restart after interruption and recovery of accepted Pip content without access to the original workspace. No new dependency, mandatory directory layout, remote transfer, expiry schedule, cleanup of original assets or change to approval authority.
