# OpenSpec Verify — produce-character-preview

| Dimension | Result |
| --- | --- |
| Completeness | 26/26 tasks, five completed planning artifacts, six added requirements, no modifications, removals or renames |
| Correctness | Six requirements mapped and 16 scenarios reviewed. One warning on replay of retained inputs |
| Coherence | Reviewed design, ownership and code patterns. Portable core, stack adapters, synchronous checks and isolated scene writer follow the design. See W1 for evidence retention |

## Requirement and scenario evidence

| Requirement | Scenarios checked | Evidence |
| --- | --- | --- |
| Preserve editable revision | Relocation and changed inputs | Blender adapter, core/character_preview.py, test_character_preview.py, source and review manifests. W1 applies |
| Verify conversion | Inspect and reject import | PipStudy.cs, CreativeFixture.cs, compare and the five fault measurements followed by a clean import |
| Bind motion | Capture, locate faults and change rig | core/character_motion.py, sample_motion, test_character_motion.py, nine calibration samples, real greetings and loop records |
| Validate providers | Substitute, synchronize and limit formats | adapters/character_media.py, test_character_media.py, PipCue.cs and four measured listener outputs. Only pip-1, PNG and PCM16 claimed |
| Integrate revisions | Race and stale pins, authority, assembly | character_integration.py, test_character_integration.py, Assemble.cs, replacement digest and preserved native references |
| Localized preview | Exercise controls, diagnose defects and reject unrelated evidence | PipPanel.cs, test_character_observations.py, check_capture and audit. English and German coordinate dispatch in Editor and player with binding, overflow and occlusion controls |

## Findings

**Critical** — None.

**Warning W1 — Replay does not reopen nested calibration files.** In scripts/verify_character_preview.py, plan checks conversion.json and the files it names. The candidate and audit paths check the replacement manifest, which pins conversion.json but omits its nested files. All 55 files passed an independent reopen. With only the in-memory read of wave4.png made to raise FileNotFoundError, reopen returned false while audit still accepted the handoff. No retained files were altered. Before relying on replay for integrated media, recheck the pinned conversion inputs during candidate validation and audit. Add offline missing and changed file regressions that fail before launch or receipt creation. Preserve valid historical inspection.

**Suggestions** — None.

## Assessment

Ready for archive with W1 recorded. Strict change validation, the 191-file freeze, 102 focused offline tests and pinned r4 audit all passed during Verify. The original live results and 1,278-test full run are documented in verification.md. This review reused the retained evidence without a new live launch. Candidate deb52751, full Windows build 2809cfbd and handoff 81f5d8c1 match the accepted isolated composition. No product delivery or milestone closure. The next change verify-integrated-media retains its separate acceptance obligations.
