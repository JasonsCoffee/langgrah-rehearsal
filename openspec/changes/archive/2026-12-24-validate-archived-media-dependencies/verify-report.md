# Verify — validate-archived-media-dependencies

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, five artifacts complete, 11/11 tracked tasks, one modified requirement |
| Correctness | Inspect original evidence in context, 1/1 implementation mapped, 11/11 scenarios covered |
| Coherence | All three design decisions followed. Study-specific receipt handling stays in the host, with existing generic grants and browser controls. |

## Scenario evidence

- Comparison and incompatible evidence (1–2). src/unity_coder/review_workspace/review.js:39–77 and 117–135 align frames and serialize playback. tests/test_playable_workspace.py and the Apply browser replay cover original identity, native resolution changes and advancing frames. Incompatible pairs clear the display.
- Revocation, archived restart, rejected effects, archive substitution and active route loss (3–7). scripts/verify_playable_review.py:220–247 and 296–345 retain explicit route selection and read-only grants. src/unity_coder/playable_review.py:114–135 and 158–191 check current authority. tests/test_playable_archive.py:80–150 exercises restart, denied actions, altered pins and route loss.
- Changed companions and direct requests (8–9). scripts/verify_playable_review.py:250–289, 346–361 and 376–393 validate receipt bytes and complete inventories independently of approval readiness. tests/test_archived_media_dependencies.py:54–127 covers both roots, changed companions and invalid inputs.
- Loss during retrieval and intact replay (10–11). src/unity_coder/playable_review.py:22–33 compares grants around the original read. tests/test_archived_media_dependencies.py:41–50 and 130–150 cover repeated reads, restart, mutation and restoration. The Apply replay matched 144 originals and both clients after restart.

## Verification results

Inline review. Fresh W1 reproduction in a disposable archive changed only the RGB companion after successful retrieval. Both inspection and the media read refused disclosure. The earlier warning is resolved. The retained 1,576-file inventory still matches the Apply snapshot.

Fresh checks passed — 207 frozen paths matched, strict change validation, JavaScript syntax and `uv run pytest -q -k "playable or archived_media_dependencies"` (68 passed, 1370 deselected). The full 1,438-test run, graph discovery and browser timings are Apply evidence in verification.md. Playback can run slower than real time.

No critical issues, warnings, suggestions or skipped checks. Ready to archive. DEV-004 and E5 are satisfied for this evidence correction. M09 controlled delivery remains separate.
