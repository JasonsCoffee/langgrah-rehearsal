# OpenSpec Verify — verify-integrated-media

Verified 2026-12-24 under the superpowers schema. This is an inline review of implementation and evidence. The independent candidate assessment and the two human decisions are separate inputs.

| Dimension | Result |
| --- | --- |
| Completeness | Five artifacts done. All 27 tracked tasks complete. Six added requirements found. |
| Correctness | All 15 scenarios mapped to code and offline or live evidence below. |
| Coherence | Five design decisions checked. Engine-neutral evaluation, adapter-specific measurements and disposable host orchestration follow the existing boundaries. |

## Requirement and scenario mapping

Paths below are relative to the repository. Test names refer to the matching test_integrated_*.py modules in tests. The archived verification.md contains the session, report and decision digests.

| Requirement | Implementation | Scenario checks |
| --- | --- | --- |
| Comparable observations | scripts/verify_integrated_media.py:96–162,272–291 and src/unity_coder/adapters/unity/integrated_media.py:12–65 | Reproduced both controls, reopened original files, rejected substituted build identities on each host. Comparison tests at lines 64–90,105–152 cover incompatible pairs and file substitution. |
| Local and temporal failures | src/unity_coder/core/integrated_comparison.py:10–104 and scripts/verify_integrated_media.py:232–271 | Comparison tests at lines 40–59,73–104,114–144 plus 12 live comparisons. Face mask, German overflow, missing action despite matching pixels and left-foot excursion detected. Corrected frames passed on both hosts. |
| Journeys | src/unity_coder/core/integrated_journey.py:6–36 and scripts/verify_integrated_media.py:163–210 | Journey tests at lines 7–39 and reopened 20 steps across eight processes. Confirm survived cancellation and restart. Missing player and inconclusive input blocked. Original Game View attempt retained. |
| Performance | src/unity_coder/core/integrated_journey.py:38–60 and scripts/verify_integrated_media.py:211–231 | Journey tests at lines 41–73. Recomputed four timing reports from raw samples. Both controlled breaches failed, both corrected runs passed. |
| Ranking and compliance | src/unity_coder/core/integrated_review.py:5–49 and scripts/verify_integrated_media.py:292–313 | Review tests at lines 7–48,64–76 cover mandatory failure despite a higher rank, disclosure, counts and missing windows. Verified 270 files against the independent index. Clean scores tied. Only c has complete normal evidence. |
| Scoped human decisions | src/unity_coder/core/integrated_review.py:51–62 and scripts/verify_integrated_media.py:314–331 | Review tests at lines 49–63 plus owner record replay. Distinct decisions for 9c4aff22 follow the independent review. Stale and incomplete approvals blocked. No delivery grant. |

## Verification basis

- Rechecked all 200 frozen files. Reran uv run pytest -q -k "integrated or character or calibration or creative or authority_review" with 145 passed and 1225 deselected. Strict change validation passed.
- Reopened both successor hosts, original r4 audit, signed-off evidence 94cb7893 and the owner record. Independent verification of receipt hashes, regional and interval assertions, journey states, timing windows and review inputs succeeded. The host returned completed true and delivery false. No fresh model call or live capture was necessary.
- Retained Apply results include 1370 passing offline tests, frozen dependency sync and HTTP 200 graph discovery for unity_coder. These are Apply results, not a second full-suite run.
- The approved dedicated Editor window and targeted player input support this isolated demonstration. Physical input, continuous visual inspection between samples, unsupported formats and deployment are outside the claim. The prior indexing and shutdown diagnostics remain documented. Unobserved usage and escape rates stay unknown.

## Assessment

No critical issues, warnings, suggestions or skipped Verify checks. Ready for archive. Together with produce-character-preview and revalidate-calibration-evidence, the verified scope covers M08 ART-002 through ART-005, DEL-001, VER-004, VER-006, JDG-005, E3 and E4. M09 delivery remains separate.
