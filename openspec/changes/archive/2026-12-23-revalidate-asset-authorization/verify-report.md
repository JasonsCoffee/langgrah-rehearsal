# OpenSpec Verify — revalidate-asset-authorization

2026-12-23. Inline review of the M07 Superpowers correction. W1 from index-production-assets is resolved within the trusted offline host scope.

| Dimension | Assessment |
| --- | --- |
| Completeness | Five planning artifacts done, 14/14 tracked tasks complete, one added requirement. All tracking inputs readable. |
| Correctness | 1/1 requirement implemented, 6/6 corrective scenarios covered. The prior twelve production-assets scenarios retained passing coverage. |
| Coherence | Request-local revision checks complement the inventory generation, existing authority callbacks and resource admission. The cache key is unchanged. The migration and rollback guidance matches the implementation. |

## Scenario evidence

References use src/unity_coder/ and tests/test_asset_authorization.py. See verification.md for the original failures, approved fixture correction and full-suite evidence.

| Scenario | Evidence |
| --- | --- |
| Revoke the leading match | production_assets.py:93–123, tests at lines 8 and 97. Both grant withdrawal and changed publication eligibility deny the original selection. A fresh selection can recommend variant. |
| Revoke an earlier sheet member | production_assets.py:130–159 and core/asset_previews.py:60–68, test at line 28. Revocation on the final icon check withheld the entire warm sheet. No hit was counted and no new render occurred. Restoring permission allowed a fresh hit. |
| Change authority during search or inspection | production_assets.py:85–91 and core/asset_previews.py:69–91, tests at lines 55 and 75. Revocation followed by restoration invalidated the earlier decision. Completed work remained counted and capacity was released. |
| Revoke recipient | production_assets.py:161–178, test at line 114. Both recipient interleavings denied packet return with no external transfer or private audit content. |
| Missing or unreliable evidence | production_assets.py:61–76 and 125–128, tests at lines 142 and 155. Missing, malformed and failing revision reads denied work without exposing callback diagnostics. |
| Stable independent work | production_assets.py:85–114 and 144–178, tests at lines 28, 164 and 182. A nested lookup retained independent authority. Stable cache entries remained usable. Interrupted rendering retained the claim for reconciliation. |

## Verification results

- Fresh offline command `uv run pytest -q tests/test_asset_authorization.py tests/test_encoded_asset_identity.py tests/test_production_artifacts.py tests/test_presentation_preparation.py tests/test_presentation.py tests/test_authority_disclosure.py tests/test_worker_knowledge.py tests/asset_fixture.py tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py --tb=short` exited 0 with 88 passes in 6.95 seconds. Pytest used a unique external temporary directory and disabled its cache provider.
- A two-thread replay denied stale ranking while allowing an independent lookup. A pre-render revocation released admission with no render or packet. The documented example reported three renders and one hit. Revocation added one denial without increasing renders, hits or transfers.
- The approved 177-file test manifest matched. Strict change validation passed. Apply recorded 1,209 suite passes and successful unity_coder discovery. These last two checks were not repeated during Verify.

No critical findings, warnings, suggestions or skipped checks in the planned scope. Ready for archive. KNW-003, KNW-004 and E1 retain offline evidence. The host must advance its atomic revision for every relevant policy change, including restoration. This review grants no authority for later effects. M07 creative controls and live evidence remain separate.
