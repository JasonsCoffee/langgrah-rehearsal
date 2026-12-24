# Tasks

## 1. Establish and freeze the regression boundary

- [x] 1.1 Snapshot worktrees, HEAD, index and pending hashes. Record the baseline in openspec/changes/validate-archived-media-dependencies/verification.md. Run uv sync --frozen and uv run pytest -q -k playable. Reconcile differences from 47 passing tests.
- [x] 1.2 Author tests/test_archived_media_dependencies.py using a disposable study and socket-free host. Pin PNG, RGB and measurement files before opening. Cover both revision roots, direct, repeated and restarted reads, changed companions with unchanged receipt and PNG, and readiness false. Verify uv run pytest --collect-only -q tests/test_archived_media_dependencies.py.
- [x] 1.3 Add missing, extra, malformed, unreadable, linked and foreign inputs and a deterministic change during retrieval in tests/test_archived_media_dependencies.py. Assert no restricted bytes, path disclosure or effects and retain intact controls. Run uv run pytest -q tests/test_archived_media_dependencies.py and record the actual inspection denial and incorrect media success in openspec/changes/validate-archived-media-dependencies/verification.md separately from setup failures.
- [x] 1.4 Freeze conftest.py and all tests/ paths including untracked files in openspec/changes/validate-archived-media-dependencies/test-freeze.json. Recompute and compare the complete SHA-256 inventory before implementation. Exclude tests from implementation ownership and return test defects to planning.

## 2. Validate capture dependencies at disclosure

- [x] 2.1 After freeze, share the pinned session check between observation and media authorization in scripts/verify_playable_review.py. Run uv run pytest -q tests/test_archived_media_dependencies.py and confirm inspection and media deny the same invalid capture independently of readiness.
- [x] 2.2 Verify the before and after grant checks in src/unity_coder/playable_review.py against both archive roots. Make only necessary integration changes. Run uv run pytest -q tests/test_archived_media_dependencies.py tests/test_playable_archive.py tests/test_playable_workspace.py to GREEN, including changes during retrieval, repeat reads and valid originals.
- [x] 2.3 Document invalid capture recovery and read-only replay in docs/playable-review.md. Verify uv run python scripts/verify_playable_review.py --help and match documented remedies to the denial cases without exposing private paths.
- [x] 2.4 Use the documented archived serve mode in scripts/verify_playable_review.py with the authorized retained study. Compare uv run python -m unity_coder.cli review inspect with the browser before and after restart. Verify 144 originals, both resolutions, actual native frame advancement, unchanged decisions and no effects. Record timings and before/after hashes in openspec/changes/validate-archived-media-dependencies/verification.md. Keep unavailable live checks open.

## 3. Review and hand off

- [x] 3.1 Check every scenario in openspec/changes/validate-archived-media-dependencies/specs/playable-review/spec.md against implementation and evidence. Then review confinement, error handling, ownership and playback cost. Record findings and resolutions in openspec/changes/validate-archived-media-dependencies/verification.md. Refactor only within ownership and repeat uv run pytest -q -k "playable or archived_media_dependencies" to GREEN.
- [x] 3.2 Recheck openspec/changes/validate-archived-media-dependencies/test-freeze.json. Run uv run pytest -q offline and uv run langgraph dev --allow-blocking. Verify unity_coder discovery, stop only the test listener and record exits and limits in openspec/changes/validate-archived-media-dependencies/verification.md.
- [x] 3.3 Run pnpm exec openspec validate validate-archived-media-dependencies --strict and git diff --check. Compare initial worktree hashes and index. Record fresh W1, DEV-004 and E5 results individually in openspec/changes/validate-archived-media-dependencies/verification.md.

## Workflow follow-up

- Request Verify, sync and archive separately. Keep M09 open for verify-controlled-delivery.
