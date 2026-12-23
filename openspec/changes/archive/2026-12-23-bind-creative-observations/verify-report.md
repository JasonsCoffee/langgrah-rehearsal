# OpenSpec Verify — bind-creative-observations

## Scorecard

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, 5/5 planning artifacts, 15/15 tasks, one modified requirement. |
| Correctness | 1/1 requirement implemented, 8/8 scenarios covered. |
| Coherence | Trusted host lookup, adapter identity checks and stack-neutral verification follow the design and repository conventions. |

No critical issues, warnings, suggestions or skipped checks. W1 from authorize-creative-tools is resolved. Ready for sync and archive.

## Scenario evidence

Paths are repository-relative. The requirement is Bind observations to actual execution.

- Distinguish modes and match independent results. scripts/verify_creative_tools.py:176-267 ties the four launches to the observed snapshot, Editor reports and player process. tests/test_creative_observations.py:34-46 checks the four controls. Fresh replay accepted eight outputs with the recorded launch identities.
- Select an engine operation and reject a foreign capture. src/unity_coder/adapters/unity/creative_tools.py:11-36 and tests/test_unity_creative_tools.py:7-42 cover CLI priority, authorized fallbacks and foreign sessions. Same-candidate foreign identity was denied again on copied evidence.
- Relabel a player frame, substitute output and substitute tool version. tests/test_creative_observations.py:38-55,83-89 and src/unity_coder/core/creative_tools.py:45-75 cover checks at issuance. Independent replay on isolated copies accepted the matching player frame and denied a live label, batch report bytes, the other frame and a wrong version.
- Reopen incomplete evidence. scripts/verify_creative_tools.py:129-174,270-312 and tests/test_creative_observations.py:58-107 cover current consumption. Missing, duplicate, stale, failed, foreign-root, unsupported and version-conflicting records failed before review history creation. Rewriting both the submitted file and receipt did not authorize either frame.

## Verification and milestone disposition

Fresh checks passed with exit 0 for uv run pytest -q -k "creative or asset or unity_cli" (93 passed), uv run python scripts/verify_creative_tools.py replay and the sourcing case. The seven-file candidate, 185 frozen files, private execution record and 24 original evidence hashes matched Apply. Both old comparisons reopened with two owner decisions, four refusals and only HUD and Menu stale. No new approval or asset generation occurred.

The full 1,239-test run, graph discovery and actual Unity launches are Apply evidence in verification.md. Verify replayed their saved outputs. The trusted host must protect execution records. Historical receipts alone remain insufficient for current authorization. The recorded Unity shutdown and licensing diagnostics did not prevent successful observation.

M07 exit criteria are met. The index-production-assets and revalidate-asset-authorization records cover KNW-003, KNW-004 and E1, including unchanged preview reuse. The authorize-creative-tools archive retains VER-002, VER-003, TOL-003, ART-001 and E2 evidence, including human decisions, script containment and local sourcing. This correction completes TOL-004. No M07 criteria remain open. No broader media production, delivery or release claim is made.
