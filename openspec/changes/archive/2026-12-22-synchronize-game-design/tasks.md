# Tasks

## 1. Establish controls and freeze tests

- [x] 1.1 Record HEAD, pending-file inventory and offline baseline in openspec/changes/synchronize-game-design/verification.md. Run uv sync --frozen and uv run pytest -q tests/test_production_authority.py tests/test_worker_knowledge.py tests/test_adapters.py tests/test_contracts.py. Require 85 passing controls.
- [x] 1.2 Author tests/fixtures/game_design/brief.json, tests/fixtures/game_design/reference.png, tests/fixtures/game_design/decisions.json and independent tests/fixtures/game_design/expected.json. Check mixed categories, ten stable requirements, downstream references, exclusion, incomplete module and playable slice against all nine scenarios.
- [x] 1.3 Author tests/test_game_design.py with source, intent, conflict, impact and selection cases. Run uv run pytest -q tests/test_game_design.py --tb=short and record meaningful RED failures for missing behavior in openspec/changes/synchronize-game-design/verification.md.
- [x] 1.4 Freeze all cycle tests and fixtures by SHA-256 in openspec/changes/synchronize-game-design/verification.md before production edits. Recompute and compare hashes. Return fixture or contract defects to planning.

## 2. Preserve sources and classify intent

- [x] 2.1 Implement src/unity_coder/core/design_sources.py. Run uv run pytest -q tests/test_game_design.py -k source. Require replay, historical bytes, restart, corrupt or conflicting revisions and unsafe locator controls to pass.
- [x] 2.2 Implement src/unity_coder/core/design_intent.py. Run uv run pytest -q tests/test_game_design.py -k intent. Require exact expected inventory, applicability, provenance and zero implicit approvals.
- [x] 2.3 Document Harness setup and structured input limits in docs/game-design-model.md and link docs/README.md. Check the example against the frozen source and intent cases.

## 3. Reconcile decisions and select scope

- [x] 3.1 Implement scoped authority and supersession in src/unity_coder/core/design_decisions.py. Run uv run pytest -q tests/test_game_design.py -k conflict. Require unauthorized and stale resolutions to fail and unrelated planning to remain available.
- [x] 3.2 Implement incremental comparison and downstream effects in src/unity_coder/core/design_sync.py. Run uv run pytest -q tests/test_game_design.py -k impact. Require one change, nine preserved records, empty replay effects, additions, removals and conservative ambiguous matches.
- [x] 3.3 Implement inventory and proposed scope in src/unity_coder/core/design_scope.py. Run uv run pytest -q tests/test_game_design.py -k selection. Require repeatable eligible scope, dependency holds, deferral and rejected expansion with zero dispatches.
- [x] 3.4 Extend docs/game-design-model.md with review, impact, compiler handoff and rollback examples. Run uv run pytest -q tests/test_game_design.py to GREEN, refactor only owned production files and repeat with unchanged frozen hashes.
- [x] 3.5 Present the GDM-003 synthetic demonstration showing both sources, dependent holds, unrelated planning, resolving authority and replay. Record the human decision in openspec/changes/synchronize-game-design/verification.md. Leave open pending explicit acceptance.

## 4. Review and integration

- [x] 4.1 Map all nine scenarios from openspec/changes/synchronize-game-design/specs/game-design-model/spec.md to implementation and passing evidence in openspec/changes/synchronize-game-design/verification.md. Resolve coverage gaps within the frozen plan.
- [x] 4.2 Review authorization, isolation, atomic writes, stable identities and compatibility against docs/game-design-model.md. Record findings in openspec/changes/synchronize-game-design/verification.md and rerun affected cases after corrections.
- [x] 4.3 Record fresh offline uv run pytest -q, uv run langgraph dev --allow-blocking discovery of unity_coder, pnpm exec openspec validate synchronize-game-design --strict and git diff --check in openspec/changes/synchronize-game-design/verification.md. Require successful checks without Unity or credentials, unchanged frozen hashes and preserved prior worktrees. List GDM acceptance and remaining M05 compiler obligations separately.
