# Apply evidence — revalidate-playable-reviews

## Baseline

M09 codex/review-playable-candidates, HEAD fca8cb9014faaa6a04a8ec6b8799eccb179f36d3. Index 312026557b341ce13e1d6189ccc4ddaba31334e232daffb208b3bdac1f5b8f02. Private snapshot includes HEAD, index and pending path hashes across 21 worktrees including 34 pending M09 paths. uv sync --frozen exited 0 with 93 packages checked. uv run pytest -q -k playable exited 0 with 13 passed and 1370 deselected. Offline commands use unique private short temporary directories and disabled pytest cache.

## Regression boundary

Separate uv run pytest --collect-only -q tests/test_playable_readiness.py and uv run pytest --collect-only -q tests/test_playable_archive.py exited 0 with 18 and 16 tests. uv run pytest -q tests/test_playable_readiness.py tests/test_playable_archive.py exited 1 with 26 failed, 8 passed. Fixed-scope withdrawal failed to raise and stale completion survived. Missing guard API was a separate setup failure. The old study listener raised FileNotFoundError for the former active path after a synthetic move despite retained originals. No live project or socket involved.

## Implementation and GREEN evidence

Frozen conftest.py and tests/ including both new synthetic modules, 206 files. Recomputed test-freeze.json digest 060ec1593bfc2ebd11c6e2d21178c9fc0ab7f65ac0edca2e0c7ca1013cac96f3 before implementation. The test owner alone authored cases. No dependency added.

W1. Replaced scope-only host observations with current eligibility at guarded entry, final publication, duplicate receipt and completion. Publishers must share the book guard. Pure scope fixtures remain supported. uv run pytest -q tests/test_playable_readiness.py exited 0 with 18 passes. Adding tests/test_playable_decisions.py gave 21 passes. Stable separate votes, authorized change requests and restart history survived. A stale or missing check prevented publication. A competing eligibility writer waited through publication. No real votes written.

W2. uv run python scripts/verify_playable_review.py --help exited 0. After exact route validation, uv run pytest -q tests/test_playable_archive.py reported 15 passes and one remaining missing historical label. After host changes, uv run pytest -q tests/test_playable_archive.py tests/test_playable_workspace.py tests/test_playable_launch.py exited 0 with 26 passes. node --check src/unity_coder/review_workspace/review.js exited 0. Active paths stay fail-closed. Archive sessions refuse all effects before acquiring action guards.

## Historical study

Twice ran uv run python -u scripts/verify_playable_review.py serve with REVIEW_ARCHIVE=2026-12-24-review-playable-candidates, explicit inspection grant and external pins from the M09 handoff. Compared uv run python -m unity_coder.cli review inspect with the actual Edge workspace using local Playwright. Both returned identical JSON and stamp e95cc4d0f8b503be8143e680d41f81e7b902c1b6fa1428ae01cbb22ba02cd664 before and after restart. Replayed both revisions, 144 originals, evidence 1075bac0 and three historical decisions under 90063886. Both panes loaded 960×600, stepped through motion during playback and switched to German player 1280×800 and native display. Hidden launch, note and action controls. Both servers exited 0 and cleared the isolated credential. Rehashed all 1576 study files outside Library, Temp and Logs. No additions, changes or losses. No new model, Unity, acceptance or delivery operation.

## Inline review

Spec first. Reviewed both modified requirements and all 13 scenarios. Existing comparison, missing-frame, revocation, choice, premature approval and changed-scope coverage retained. New cases cover four archive scenarios and three eligibility scenarios. DEV-004 historical access and DEV-005 approval corrections demonstrated. E5 uses the original accepted journeys and read-only replay. No fresh gameplay acceptance claimed.

Quality second. Checked action then decision guard ordering, host-only credentials, path confinement, active route denial and package boundaries. Archive presentation uses explicit hidden styling to override existing grid and flex rules. Ephemeral listener state stays outside original evidence. No outstanding issue identified in the targeted checks.

## Final checks

uv run pytest -q -k playable exited 0 with 47 passed and 1370 deselected. The complete offline uv run pytest -q exited 0 with 1417 passed in 1651.60 s. Both parallel direct receipts were present. All 206 frozen files matched before and after the suite. uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port> returned HTTP 200 with unity_coder from assistants/search. The discovery harness stopped only its own process tree and exited 0.

pnpm exec openspec validate revalidate-playable-reviews --strict and git diff --check exited 0. The initial snapshot comparison found 20 unchanged sibling worktrees, unchanged M09 HEAD and index, no missing paths and only scoped edits and additions. W1 and W2 met for Apply. No commit, merge, push, sync or archive. OpenSpec Verify and controlled delivery remain separate.
