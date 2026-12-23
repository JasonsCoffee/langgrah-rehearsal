# OpenSpec Verify — index-production-assets

2026-12-23. Inline verification of the first M07 Superpowers change on codex/index-production-assets.

| Dimension | Result |
| --- | --- |
| Completeness | All five planning artifacts, 20/20 tasks, five added requirements and no missing tracking files. |
| Correctness | 5/5 implementations located and 12/12 scenarios exercised. One warning affects reuse and disclosure when permission changes within a request. |
| Coherence | Adapter identity, scoped SQLite projection, private preview caching and existing scheduling boundaries follow the design. The inventory generation check does not establish consistent authorization across a batch. |

## Evidence

Implementation paths are relative to src/unity_coder/. The scenario table in verification.md supplies the detailed test mapping.

- Identity (3). core/asset_index.py:16–111 and adapters/unity/asset_inventory.py:10–21. tests/test_asset_index.py covers moves, conflicting observations, withdrawal, sibling isolation and equivalent rebuilds.
- Impact (2). core/asset_index.py:114–161. tests/test_asset_impact.py covers old and new reverse edges, shared texture replacement, missing and uncertain references and traversal bounds.
- Reuse (2). production_assets.py:31–98. tests/test_production_assets.py checks exact reuse, missing dependencies, restricted input, adaptation and ambiguity. Supplementary publication replay refused a superseded pin. See W1.
- Progressive retrieval (2). production_assets.py:100–144 and core/asset_previews.py:49–81. tests/test_asset_previews.py and tests/test_production_assets.py cover selection, recipient filtering and revocation before a request. See W1 for overlapping revocation.
- Preview reuse (3). core/asset_previews.py:15–85. Reopening gave three hits and zero additional renders. Changing view or content refreshed affected requests. Corruption recovery, interruption, resource denial and concurrent identical requests were checked. Two simultaneous requests used one render.

Fresh offline command `uv run pytest -q tests/test_encoded_asset_identity.py tests/test_production_artifacts.py tests/test_presentation_preparation.py tests/test_presentation.py tests/test_authority_disclosure.py tests/test_worker_knowledge.py tests/asset_fixture.py tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py --tb=short` exited 0 with 70 passes. Pytest used an absent external temporary directory and disabled its cache provider. Strict change validation passed. The frozen 176-file manifest matched verification.md. Apply supplied the earlier 1,191-pass suite and successful graph discovery. Neither was rerun during Verify.

## W1 — permission changes during a request

production_assets.py:55–98 and :105–144 check individual members in sequence. core/asset_index.py:91–97 checks the inventory generation only. Policy can change without any inventory update.

1. In the offline fixture, revoke model while the permit callback evaluates adaptation for variant. The current selection returned reuse for model. The next query returned adapt for variant.
2. Warm a sheet ordered model then icon. Revoke model during the final icon permission check on a cache hit. The current call returned the original sheet with both labels and bytes. The next call refused it. No external transport was used.

Require a consistent host authorization snapshot or a guarded batch decision across selection and return. If the policy changes, withhold stale results and retry against current authority or deny. Add frozen regression cases for both interleavings, including cached multi-member results, and confirm no unauthorized packet or extra rendering. Keep existing generation and recipient checks.

## Assessment

No critical findings. One warning, no suggestions and no skipped checks. Ready for archive with the noted follow-up. KNW-003 identity and impact checks passed. KNW-004 and E1 have passing ordinary offline evidence, with concurrent revocation unresolved. This finding qualifies the earlier Apply assessment. No production data or live services were used. Archive preserves the original requirements and does not close M07 or authorize deployment.
