# Archived media validation — Apply evidence

## Baseline

On codex/review-playable-candidates at fca8cb9, recorded 21 worktrees with HEAD, staged entries (git ls-files -s -z), porcelain status and SHA-256 for pending files including untracked files. M09 had 45 pending paths and index inventory 312026557b341ce13e1d6189ccc4ddaba31334e232daffb208b3bdac1f5b8f02. Tests use UV_OFFLINE=1, isolated short temporary roots and no pytest cache.

- `uv sync --frozen` exited 0, 93 packages checked.
- `uv run pytest -q -k playable` exited 0, 47 passed and 1370 deselected.

## Regression boundary

`uv run pytest --collect-only -q tests/test_archived_media_dependencies.py` exited 0 with 21 tests. Before implementation, `uv run pytest -q tests/test_archived_media_dependencies.py` exited 1 with 18 failures and 3 passes, no setup errors. With unchanged receipt, image, companion size and timestamp, ready inspection raised ValueError as expected but the next media read succeeded on both roots. Direct requests without readiness and changes between grants also escaped. The intact restart control and existing mapping digest and traversal protections passed. The grant checked only receipt bytes. The reader already repeats the grant, so both checks missed changed companions.

The complete tests and conftest.py inventory is in test-freeze.json. The implementation excludes these paths.

## Implementation and retained replay

- Freeze creation and independent comparison agreed on 207 paths, manifest SHA-256 da47e9c890c296e8223516b6c7da46117ea58fd7210530a7a815204e5324751e.
- `uv run pytest -q tests/test_archived_media_dependencies.py` exited 0, 21 passed. `uv run pytest -q tests/test_archived_media_dependencies.py tests/test_playable_archive.py tests/test_playable_workspace.py` exited 0, 44 passed. Media.read already asks for matching grants on both sides of confined retrieval and checks bytes. No generic interface change was needed.
- `uv run python scripts/verify_playable_review.py --help` exited 0. The operator guidance keeps the archive selection, history and delta pins fixed during recovery and requires a complete trusted capture.
- Used the documented archived environment and `uv run python -u scripts/verify_playable_review.py serve` with private stop markers. All three listeners exited 0 and cleared credentials. For each browser comparison, `uv run python -m unity_coder.cli review inspect` and the authenticated Edge workspace returned identical JSON. Candidate 96504651, evidence 1075bac0, stamp e95cc4d0f8b503be8143e680d41f81e7b902c1b6fa1428ae01cbb22ba02cd664. History stayed request_changes, behavior, visual with no actions or launch. No production requests.
- Private Node probes via `node -` enumerated 144 distinct frame keys from both revisions. All 144 authenticated media responses matched CLI SHA-256 values in 52.727 s (median 380 ms, max 850 ms, exit 0). The original Playwright motion check exited 1 after 6.5 s without a fresh loaded pair. A 250 ms interval kept invalidating slower requests. Wait for the paired request to finish before scheduling another step, keep superseded selections discarded and publish identities with the returned pair. `node --check src/unity_coder/review_workspace/review.js` exited 0.
- Final Playwright checks exited 0 before and after a further listener restart. Each compared the full CLI response, hidden controls and both new loaded image URLs, natural dimensions and displayed revision/digest labels for the selected sample. Play to loaded pair measured 831/838 ms at 960×600 and 816/774 ms at 1280×800 (player, German), including scheduling and UI overhead. Native toggle worked. Playback is sampled and can be slower than real time.
- Before/after SHA-256 inventory of 1,576 study files excluding Library, Temp and Logs matched exactly. Decision history remained 90063886708b11a2b049b988728276e4b388a47cd4c48948aa239067bd0cf7c4. Only sibling listener state and private diagnostic artifacts were used for replay.

## Inline self-review

1. Comparison and incompatible evidence — native pair tests, live resolution and sample changes, and the existing camera, time and state checks preserve aligned originals. Unavailable pairs stop playback.
2. Revocation, exact selection, restart, rejected effects, substitution and active route loss — existing archive and workspace regressions plus retained CLI/browser comparisons cover the five corresponding scenarios. Archive grants stay inspect-only and no fallback route is introduced.
3. Changed companions, direct requests, mid-read loss and intact replay — new tests exercise both roots with readiness on and off, equal-size replacements, preserved timestamps, retries, restart and mutation between grants. The external receipt pin precedes parsing. Each grant verifies the owning session, selected name, digest and current permission. Inspection checks both capture groups regardless of approval eligibility.
4. Quality review — host-owned paths only, canonical session IDs, link and junction rejection before descent, file list equality and content hashes. Errors hide private paths. No cache or added dependency. The existing trusted local operator boundary remains. Slow playback was corrected within the presentation layer. No test edits after freeze, no runtime contract edits.

## Final checks and disposition

- `uv run pytest -q -k "playable or archived_media_dependencies"` exited 0, 68 passed and 1370 deselected. The 207-file freeze matched before and after the full suite.
- Offline `uv run pytest -q` exited 0, 1438 passed in 1535.59 s.
- `uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port>` served HTTP 200 at assistants/search with unity_coder. The discovery probe exited 0 after terminating only its listener process tree.
- `pnpm exec openspec validate validate-archived-media-dependencies --strict` and `git diff --check` exited 0. Compared all 21 worktrees. HEAD and staged entries match, no prior paths missing, no changes elsewhere. M09 changes relative to entry are the study script, playback JS, operator guide, new regression module and this change's tasks, verification and freeze.
- **W1 resolved in Apply.** Direct, repeated, restarted and interrupted reads now depend on the complete pinned session.
- **DEV-004 review scope met.** CLI and browser match, both revisions and resolutions replay, controls remain restricted. Passive inspection made no model requests.
- **E5 evidence scope met.** The retained journey, measurements and original frames remain bound to the same reviewed pair and historical decisions. This was read-only replay. No fresh Unity journey, independent assessment, owner decision or delivery was requested or performed. M09 still requires verify-controlled-delivery.
