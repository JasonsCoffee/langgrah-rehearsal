# Tasks

## 1. Establish the offline baseline and freeze tests

- [x] 1.1 Record the M07 HEAD, index and pending file hashes privately. Run `uv run pytest -q tests/test_encoded_asset_identity.py tests/test_production_artifacts.py tests/test_presentation_preparation.py tests/test_presentation.py tests/test_authority_disclosure.py tests/test_worker_knowledge.py` offline. Require a clean pass before adding tests.
- [x] 1.2 Author tests/asset_fixture.py with isolated accepted and sibling inventories, pinned native observations, permissions, revisions and renderer, inspection, generator and recipient spies. Check fixture construction without a live tool and record initial hashes and zero callbacks.
- [x] 1.3 Add tests/test_asset_index.py for rename, identical bytes with different rights, conflicting native or encoded mappings, case rules, withdrawals, sibling isolation and rebuild parity. Assert stable IDs and rejection of stale pins.
- [x] 1.4 Add tests/test_asset_impact.py for material, prefab, scene and reference chains. Assert precise transitive impact through shared inputs, bounded cycles, missing texture and uncertain dynamic uses while unrelated hashes stay fixed.
- [x] 1.5 Add tests/test_asset_previews.py for labeled sheets, selected detail and native inspection, cold and warm render counts, changed camera, content, import, dependency and renderer, damaged bytes, interruption and revoked access. Assert no unrelated renders or disclosures.
- [x] 1.6 Add tests/test_production_assets.py for the callable E1 workflow. Assert compatible reuse ahead of adaptation, blocked incomplete model, restricted alternative, no match and exact recipient checks with zero paid generation or external calls.
- [x] 1.7 Run `uv run pytest -q tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py --tb=short`. Record meaningful RED failures after resolving fixture errors. Freeze the sorted SHA-256 manifest of all tracked and nonignored untracked files under tests/ including helpers before production edits. Return test or contract defects to planning.

## 2. Index identity and impact after freeze

- [x] 2.1 Implement trusted native observations in src/unity_coder/adapters/unity/asset_inventory.py using src/unity_coder/adapters/unity/presentation.py. Run `uv run pytest -q tests/test_encoded_asset_identity.py` and confirm unobserved encoded mappings remain rejected.
- [x] 2.2 Implement stable identity, scoped incremental projection and generation checks in src/unity_coder/core/asset_index.py with src/unity_coder/core/knowledge_index.py. Run `uv run pytest -q tests/test_asset_index.py tests/test_worker_knowledge.py` to GREEN including restart, conflicting IDs and cross-worktree isolation.
- [x] 2.3 Add reverse dependency and uncertainty queries in src/unity_coder/core/asset_index.py. Run `uv run pytest -q tests/test_asset_impact.py tests/test_production_artifacts.py` to GREEN and compare unchanged pins.
- [x] 2.4 Document source ownership, native observation, rebuild and stale selection recovery in docs/production-assets.md. Link from docs/README.md and verify the documented index example against tests/test_asset_index.py.

## 3. Retrieve authorized previews and select reusable assets

- [x] 3.1 Build progressive requests and verified private caching in src/unity_coder/core/asset_previews.py. Run `uv run pytest -q tests/test_asset_previews.py` to GREEN. Inspect rendered labels and require zero repeat renders after reopen.
- [x] 3.2 Compose the host workflow in src/unity_coder/production_assets.py with existing authority, resource admission and publication checks. Run `uv run pytest -q tests/test_production_assets.py tests/test_authority_disclosure.py` to GREEN. Prove cache hits cannot bypass recipient restrictions and selections confer no grant.
- [x] 3.3 Extend docs/production-assets.md with the host example, cache inputs, denial reasons and rollback to 3c270db. Replay the example with the synthetic fixture and match the selected revision and callback counts.
- [x] 3.4 Repeat the command from 1.7 to GREEN. Refactor within the assigned production files only, repeat the checks and require the original frozen test manifest to match.

## 4. Verify the integrated workflow

- [x] 4.1 Replay tests/test_production_assets.py with the same library twice. Record candidate IDs, affected consumers, missing and uncertain dependencies, selected packet, render and cache counts and zero unauthorized effects. Compare original sources and approved records by hash.
- [x] 4.2 Review implementation against all twelve scenarios in openspec/changes/index-production-assets/specs/production-assets/spec.md and KNW-003, KNW-004 and E1. Map each to evidence and resolve discrepancies before the quality review.
- [x] 4.3 Review code quality for adapter isolation, namespace and path confinement, concurrent snapshot changes, cache integrity, selective invalidation and disclosure at use. Record findings and rerun affected checks after fixes.
- [x] 4.4 Run `uv sync --frozen`, `uv run pytest -q` and `uv run langgraph dev --allow-blocking` offline. Require passing tests and unity_coder discovery. Stop only the owned listener. Require `pnpm exec openspec validate index-production-assets --strict` and `git diff --check` to pass.
- [x] 4.5 Write openspec/changes/index-production-assets/verification.md with fresh commands, exits, freeze digest, RED and GREEN results, scenario mapping, review outcomes, preservation checks and met or unmet criteria. Distinguish supporting B2, D2, E3 and J2 evidence from later live and review obligations. Leave formal Verify, sync, archive and publication separate.
