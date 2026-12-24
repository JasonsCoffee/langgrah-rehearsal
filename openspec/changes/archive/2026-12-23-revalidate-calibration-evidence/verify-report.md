# OpenSpec Verify — revalidate-calibration-evidence

| Dimension | Status |
| --- | --- |
| Completeness | 13/13 tasks, five planning artifacts complete. One modified requirement, no additions, removals or renames. |
| Correctness | 1/1 requirement mapped. All six scenarios covered. W1 resolved. |
| Coherence | Design and code patterns reviewed. Host-side blocking checks reuse portable confinement and manifest validation. No new dependencies or changes to historical authority. |

## Evidence for Preserve the editable character revision

| Scenario | Verification |
| --- | --- |
| Reopen a character | Existing relocation record in the produce-character-preview archive, independent temporary studies and the retained r4 package. Paths resolve under the selected calibration stage. |
| Change a retained input | tests/test_character_preview.py checks direct drift. tests/test_calibration_evidence.py checks staging after planning and under the claim. |
| Replay complete evidence | Intact and restored synthetic replay leave byte snapshots unchanged. Pinned r4 replay recovered the approved candidate and observations. |
| Reject nested calibration drift | Missing, altered and unreadable inputs fail validation. Simulating a missing wave4.png in memory stopped both candidate and audit with that relative path. |
| Reject an invalid calibration record | The runner checks the authenticated report, review identity, conversion result and confined paths. Invalid, empty, absent, escaping, wrong-review, failed and unpinned cases are covered. |
| Detect drift between operations | Fake effects confirmed that completed build output survives while player launch is withheld. Late drift blocks new handoff publication. |

## Verification scope

Reviewed scripts/verify_character_preview.py at the conversion and replacement checks, scene claim, candidate, launch and audit boundaries. The checks follow the design and protect each operation boundary. They provide no atomic snapshot during concurrent writes. The accepted historical build still requires its complete pinned tree.

Fresh strict change validation and uv run pytest -q -k "calibration or character or creative" passed with 87 tests. All 192 frozen hashes matched. The runner and new test module matched the recorded Apply hashes. The 1,296-test full run and graph discovery are in verification.md. Verify replayed retained evidence without a new production run.

After normal reads resumed, candidate deb52751, full Windows build 2809cfbd and handoff 81f5d8c1 matched. The before and after maps for 338 files both hashed to 4e454d81961af53ebb805760b4e1cc6406bbea9bc753e90e7b4b084e8ffa053a.

## Assessment

No critical findings, warnings or suggestions. Ready for archive. The separate verify-integrated-media change still owns the remaining M08 work.
