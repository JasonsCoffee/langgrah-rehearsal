# Brainstorm

## Outcome and acceptance criteria

Start M09 at fca8cb9014faaa6a04a8ec6b8799eccb179f36d3. A developer should be able to open the run seen in the CLI, inspect a selected asset and two playable revisions at alternate resolutions, launch the precise build and request a larger character whose feet stay planted. Show what changes, what remains valid and which decisions are still needed. Demonstrate DEV-004 live and DEV-005 by review, including E5. Follow docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/requirements-traceability.md and the next-generation design Q2, Q7, Q10 and Q12 indexed in docs/README.md.

## Current evidence and constraints

M06 production_controls shares status and usage across callers. Its existing command set lacks review browsing and launch. M08 scripts/verify_integrated_media.py and the private viewer demonstrate measured comparisons, separate decisions and playback of sampled poses at one resolution. The archived evidence is historical. No M09 grant follows from it. In the clean checkout, frozen dependencies installed offline and the production_controls, integrated, presentation and creative_baselines selection passed 91 tests.

## Alternatives and trade-offs

A static gallery is easy to distribute but cannot safely reflect revocation or current decisions. An independent dashboard service would duplicate authority and state. Use a local client of shared host operations with on-demand evidence retrieval. This adds a session boundary to test while retaining one source of truth.

## Decisions and assumptions

The owner requested proposal work only and preservation of pending work. Propose an isolated synthetic successor based on Pip and a browser client served locally. Keep private media outside Git. Reuse the same operations for CLI inspection. Leave formal task reconciliation, archive rehearsal and delivery to verify-controlled-delivery.

## Open questions

No scope question blocks planning. During Apply confirm available tools, resolution profiles, review capacity and measurable framing targets before freezing the live protocol. Obtain new independent and human decisions on actual evidence.
