# OpenSpec Verify for authorize-creative-tools

## Summary

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, 5/5 planning artifacts, 27/27 tasks checked. All six added requirements have implementation evidence. |
| Correctness | 6/6 mapped, 5 fully supported. All 17 scenarios reviewed. Distinguishing execution modes and rejecting unverifiable captures have incomplete negative coverage (W1). |
| Coherence | Core, adapters, host and opt-in fixture follow the design boundaries. Observation binding diverges from the design (W1). |

No critical omissions, one warning, no skipped checks. Ready for change archive with a corrective follow-up. Keep M07 open until TOL-004 is verified against mismatched evidence. This report qualifies the earlier Apply disposition.

## Evidence by requirement

Paths below are relative to src/unity_coder unless explicitly under tests or scripts.

- Inheritance, conflicting alternatives and representative review. core/creative_baselines.py:12-29 and creative_baselines.py:65-100. tests/test_creative_baselines.py and the owner's two decisions demonstrate bounded exploration, inherited mint, held amber and independent placeholders.
- Failed comparator replacement, promotion and uncertain impact. creative_baselines.py:41-109 and core/creative_baselines.py:32-40. Reopened both comparisons and confirmed two approvals, four refusals and only HUD and Menu stale. The frozen history test covers changed and unknown consumers.
- Reuse and adaptation. creative_tools.py:15-21 and production_assets.py:96-124. tests/test_creative_sourcing.py, tests/test_asset_previews.py and the local sourcing trace cover reuse, selection for adaptation and cache hits.
- Variant, replacement provider and permission changes. creative_tools.py:24-88 and adapters/creative_sourcing.py:22-53. tests/test_creative_tools.py and tests/test_creative_sourcing.py exercise interruption, limits, changed grants and bad imports. Both stored imports passed fresh checks.
- Native preference, permitted transformation and limits. adapters/creative_isolation.py:10-61, tests/test_creative_isolation.py and scripts/verify_creative_tools.py:42-84. Reviewed the live WebAssembly transform, import denials, memory trap, timeout and unchanged canary in verification.md. No general script host claim.
- Modes, routing and foreign captures. adapters/unity/creative_tools.py:13-58, core/creative_tools.py:34-48 and scripts/verify_creative_tools.py:126-186. tests/test_unity_creative_tools.py covers routing and rejects an unrelated session. All four original receipts matched their bytes, and the wrong-session probe failed closed. See W1 for receipt creation.

## W1 — Bind observations to independent execution evidence

The adapter at adapters/unity/creative_tools.py:25-34 copies requested mode and output into the receipt and hashes whatever bytes it receives. core/creative_tools.py:43-48 then checks those same bytes. The existing test changes the request after receipt creation. It does not exercise an incorrectly attributed result at creation.

Using the stored player operation and session 7260, observe followed by verify returned true for the original capture. Three independent changes also returned true. The player frame was labeled live, the batch report was supplied instead of the player PNG, or the version was changed to other. No stored files were changed. The original approved evidence remains intact.

Freeze these three negative cases before the corrective implementation. Bind mode, environment, output identity and content digest to a trusted observation produced by the actual operation. Compare them with the request and retrieved evidence before issuing a receipt. Retain the matching capture and foreign-session controls.

## Rechecks

The 17-file candidate and 184-file test manifest matched the hashes in verification.md. Offline uv run pytest -q -k "creative or asset or unity_cli" exited 0 with 81 passes. The sourcing replay, archived comparison reads, receipt checks and strict change validation passed. The full 1,227-test result, graph discovery and live execution are Apply evidence. Verify reused those records without starting another Editor or provider.
