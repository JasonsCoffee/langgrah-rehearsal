# Proposal

## Why

M07 established who may use a tool and which evidence can be trusted. M08 now needs to demonstrate that a character remains editable, correctly animated and usable after conversion and assembly in a target engine.

## What Changes

- Preserve editable Blender sources, construction scripts, textures, exported data, previews and validation linked to the exact imported revision. Compare geometry, rig, materials and shader compatibility before publication (ART-002).
- Bind motion to the reviewed rig. Capture two poses, their transition, key events and loop. Locate bone, contact and displacement defects in time and invalidate affected results when the rig changes (ART-003).
- Admit interchangeable providers for declared formats only. Verify real round trips and intended use, including audio duration, playback and event alignment. Reject incompatible results and report unavailable formats (ART-005).
- Give one integrator exclusive access to a disposable scene. Exercise the approved placeholder replacement process, camera, prefab references, localized controls and interaction. Block competing writers, stale dependencies and broken bindings (ART-004, DEL-001).
- Hand off the candidate, reproducible capture conditions, known failure cases and corrected evidence. Retain source and output hashes across the entire chain.

## Capabilities

### New Capabilities

- `character-preview` — Produce and integrate a verified character, motion and associated media into a revision-bound interactive preview.

### Modified Capabilities

None. Reuse production-assets, production-artifacts, creative-tools, presentation-baseline, production-authority and production-scheduling without relaxing existing requirements.

## Impact

This first M08 change follows docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/requirements-traceability.md and E3 and E4 of docs/engineering-requirements.md. Add portable validation and integration logic, Blender and Unity adapters, offline tests, opt-in demonstration tools and operator guidance. Keep private projects, sources, builds and captures outside framework source. No target-game changes or dependency installation are authorized here.

The follow-up verify-integrated-media owns VER-004, JDG-005 and VER-006, including comparison sensitivity, rubric evaluation, performance faults and full cross-build journeys. It must also confirm the integrated composition and close remaining E3 and E4 evidence. This proposal alone cannot close M08.
