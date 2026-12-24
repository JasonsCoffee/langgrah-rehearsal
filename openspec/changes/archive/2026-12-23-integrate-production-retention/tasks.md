# Tasks

## 1. Establish the baseline and freeze checks

- [x] 1.1 Run git status --short --untracked-files=all and uv sync --frozen. Record HEAD, index and private pending hashes, ownership boundaries, Pip source pins and available storage in openspec/changes/integrate-production-retention/verification.md. Confirm uv run pytest -q -k "worker_knowledge or production_controls or calibration" passes.
- [x] 1.2 Independently author tests/test_production_retention.py for automatic registration, all tiers, shared references, uncertain ownership, duplicate imports, acceptance, supersession and restart. Verify uv run pytest --collect-only -q tests/test_production_retention.py lists the intended controls.
- [x] 1.3 Author tests/test_retention_recovery.py for independent restore, nested evidence drift, path escapes, unsupported records, interrupted preservation and denied old-root reads. Author tests/test_retention_cleanup.py for read-only totals, stale authority, racing writers, user edits, links, partial effects and replay. Verify uv run pytest --collect-only -q -k retention covers every delta scenario.
- [x] 1.4 Run uv run pytest -q -k retention offline. Record a behavioral RED showing an existing production output lacks a retention record alongside a passing M04 control in openspec/changes/integrate-production-retention/verification.md. Separate missing imports from the observed defect.
- [x] 1.5 Freeze conftest.py and all files under tests/ in openspec/changes/integrate-production-retention/test-freeze.json. Recompute every hash before implementation. Exclude test files from implementation ownership and return test or contract defects to planning.

## 2. Connect production events and protect accepted work

- [x] 2.1 Implement the portable catalog in src/unity_coder/core/production_retention.py and host integration in src/unity_coder/production_retention.py. Run uv run pytest -q tests/test_production_retention.py -k catalog and verify stable identities, references and conservative classifications across restart.
- [x] 2.2 Connect output publication and authenticated decisions through src/unity_coder/production_controls.py and scripts/verify_character_preview.py. Run uv run pytest -q tests/test_production_retention.py and prove a normal production path registers artifacts without manual import, protects accepted dependencies and retains rejected history.
- [x] 2.3 Implement verified local preservation and fresh-destination restore in src/unity_coder/production_retention.py. Run uv run pytest -q tests/test_retention_recovery.py and require complete recovery with old roots denied, safe interrupted retry and rejection of drift without changing decisions.
- [x] 2.4 Document storage roots, ownership, tier transitions, version compatibility, recovery and rollback in docs/production-retention.md. Check the documented transitions against tests/test_production_retention.py and tests/test_retention_recovery.py.

## 3. Inspect and reclaim safely

- [x] 3.1 Expose report and preview in scripts/production_retention.py through the host service. Verify uv run python scripts/production_retention.py --help and uv run pytest -q tests/test_retention_cleanup.py -k preview. Compare before and after hashes, shared byte totals, exclusion reasons and plan identities.
- [x] 3.2 Connect approved execution to src/unity_coder/core/knowledge_policy.py through src/unity_coder/production_retention.py. Run uv run pytest -q tests/test_retention_cleanup.py with disposable test roots. Confirm an eligible file is reclaimed, stale plans have no effect, live references win races and uncertain outcomes stay held after restart.
- [x] 3.3 Document preview, execution grants and interrupted cleanup in docs/production-retention.md. Run uv run pytest -q -k "retention or worker_knowledge or calibration" to GREEN. Refactor within ownership limits, rerun and verify the complete frozen set.

## 4. Rehearse with Pip and verify

- [x] 4.1 Run uv run python scripts/verify_character_preview.py audit read-only with the original r4 pins. Verify archived owner decision, candidate deb52751, handoff 81f5d8c1, full build 2809cfbd and calibration dependencies. Retain before hashes and report any unavailable evidence in openspec/changes/integrate-production-retention/verification.md.
- [x] 4.2 Exercise scripts/production_retention.py against an authorized private Pip copy. Record exact commands, automatic registration, repeat import, r3 history, r4 protection, active holds and preview totals. Demonstrate that preview alone removes nothing. Limit any authorized removal to new disposable rehearsal scratch and report unavailable authority separately.
- [x] 4.3 Use scripts/production_retention.py to preserve and restore the accepted Pip package into fresh isolated storage with original and staging access denied during recovery. Compare all required bytes, source lineage, approvals, scene references, nested evidence and full build. Confirm unchanged original hashes and no regenerated receipts in openspec/changes/integrate-production-retention/verification.md.
- [x] 4.4 Review each scenario in openspec/changes/integrate-production-retention/specs/production-retention/spec.md for compliance, then review code quality, ownership, concurrency and recovery. Record findings and affected reruns in openspec/changes/integrate-production-retention/verification.md.
- [x] 4.5 Run uv sync --frozen and uv run pytest -q offline without creative tools. Run uv run langgraph dev --allow-blocking, verify unity_coder discovery and stop only that listener. Record results separately from the Pip rehearsal in openspec/changes/integrate-production-retention/verification.md.
- [x] 4.6 Run pnpm exec openspec validate integrate-production-retention --strict and git diff --check. Recheck frozen hashes, pending work and original evidence. Finalize openspec/changes/integrate-production-retention/verification.md with exits, per-ID outcomes, blockers, storage costs and outstanding M08 obligations.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately. No automatic commits, pushes, merges or cleanup.
- Keep verify-integrated-media and the later M09 delivery rehearsal separate.
