# Tasks

## 1. Baseline and freeze

- [x] 1.1 Record worktree inventory, pending hashes and HEAD in openspec/changes/publish-production-artifacts/verification.md. Run uv sync --frozen and uv run pytest -q tests/test_worker_handoff.py tests/test_integration_failures.py tests/test_worker_knowledge.py offline. Require passing controls.
- [x] 1.2 Author tests/test_production_artifacts.py for isolated consumption, rejection, concurrency, selective holds, restart, history and bounded discussion. Run uv run pytest -q tests/test_production_artifacts.py --tb=short. Observe RED, record the failing behavior and freeze all test inputs by hash before implementation. Return fixture defects to planning.

## 2. Publish and bind

- [x] 2.1 Add src/unity_coder/core/production_artifacts.py with explicit initialization, immutable verified revisions, isolated use and current access checks. Run uv run pytest -q tests/test_production_artifacts.py -k publication. Require one winner on conflicting updates and zero unauthorized consumption.
- [x] 2.2 Add transitive eligibility and historical access in src/unity_coder/core/production_artifacts.py. Run uv run pytest -q tests/test_production_artifacts.py -k propagation. Require targeted holds across restart and unchanged independent evidence.
- [x] 2.3 Document host configuration, compatibility, rollback and isolation in docs/production-artifacts.md and link docs/README.md. Check the procedure against the publication and propagation tests.

## 3. Bound exchanges

- [x] 3.1 Implement persisted limits, replay and escalation in src/unity_coder/core/discussion.py using src/unity_coder/core/worker_handoff.py. Run uv run pytest -q tests/test_production_artifacts.py -k discussion. Require no extra calls across restart, interruption or resolution.
- [x] 3.2 Add escalation guidance to docs/production-artifacts.md. Run uv run pytest -q tests/test_production_artifacts.py tests/test_worker_handoff.py to GREEN, refactor production code only, rerun and compare frozen hashes.

## 4. Review and integrate

- [x] 4.1 Review all six scenarios in openspec/changes/publish-production-artifacts/specs/production-artifacts/spec.md against tests, then review implementation quality, resolve findings and rerun affected tests. Record both reviews in openspec/changes/publish-production-artifacts/verification.md.
- [x] 4.2 Run uv sync --frozen, uv run pytest -q offline without credentials or Unity, uv run langgraph dev --allow-blocking, pnpm exec openspec validate publish-production-artifacts --strict and git diff --check. Require successful checks and unity_coder discovery.
- [x] 4.3 Complete openspec/changes/publish-production-artifacts/verification.md with command outcomes, evidence hashes, limitations, rollback, M04 coverage and pending-change comparison. Verify no unrelated edits.
