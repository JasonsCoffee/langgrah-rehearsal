# Brainstorm

## Outcome and acceptance criteria

Start M07 from the verified M06 handoff 3c270db32e198f52d49a4c8d12617d3011a51704. An Architect looking for a model can explain which revision is reusable, what is missing, what a replacement affects and which previews may be shared. Exercise KNW-003 and KNW-004 offline and E1 with synthetic inputs. Follow docs/implementation-roadmap.md, docs/framework-capabilities.md, docs/requirements-traceability.md, docs/engineering-requirements.md and Q6, Q10 and Q11 in docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md.

## Current evidence and constraints

The M06 worktree was left intact. The new worktree started clean. Offline installation from both locks succeeded. The 44 baseline cases in test_encoded_asset_identity, test_production_artifacts, test_presentation_preparation, test_presentation and test_authority_disclosure passed.

knowledge_index.Index covers scoped sources. production_artifacts.Registry consumes verified pins and propagates holds. Neither provides an asset browser with native identity continuity and render reuse. The Unity adapter already requires observed mappings for encoded identities. The authority tests distinguish disclosure from local use.

## Alternatives and trade-offs

Path keys break on rename. Content-only keys merge separate licenses and miss camera changes. Keep stable project IDs with adapter observations and pinned relationships. A disposable SQLite projection costs rebuild time but isolates worktree updates. Cache derived bytes separately so a camera change can reuse unrelated previews.

## Decisions and assumptions

The owner requested a new worktree and a proposal only. Assume a trusted host supplies authorized inventory and synthetic renderers for offline checks. Reuse an eligible model while holding a separate incomplete dependency chain. Also exercise a missing dependency on the model itself. No rights, production spending or external transfer are granted.

## Open questions

None for the offline slice. The second M07 proposal, authorize-creative-tools, owns the live provider, containment, session and creative review evidence.
