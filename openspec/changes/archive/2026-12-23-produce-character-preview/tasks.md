# Tasks

## 1. Establish the fixture and freeze independent checks

- [x] 1.1 Run git status --short --untracked-files=all and uv sync --frozen against uv.lock. Record HEAD, private pending hashes and baseline results in openspec/changes/produce-character-preview/verification.md. Confirm uv run pytest -q -k "creative or asset or unity_cli or presentation" passes.
- [x] 1.2 Map every scenario in openspec/changes/produce-character-preview/specs/character-preview/spec.md to its owner and evidence in openspec/changes/produce-character-preview/verification.md. Inventory actual Blender, CLI, Editor, build, recording and provider capabilities. Identify unavailable operations, authority and costs before use. Flag new dependencies before introduction.
- [x] 1.3 Independently author tests/fixtures/character_preview.json with original inputs, rig and material expectations, supported profiles, two locales, camera, time samples, frozen tolerances, negative cases and approval boundaries. Verify uv run python -m json.tool tests/fixtures/character_preview.json parses and each failure has a measurable expected outcome.
- [x] 1.4 Author tests/test_character_preview.py for portable reconstruction, source drift, missing resources, units, bounds, seams, normals, rig, material and shader failures. Check uv run pytest --collect-only -q tests/test_character_preview.py lists positive and negative cases.
- [x] 1.5 Author tests/test_character_motion.py and tests/test_character_media.py for pose and loop checks, timing faults, rig changes, provider substitution, audio and unsupported claims. Verify uv run pytest --collect-only -q -k character includes the injected cases.
- [x] 1.6 Author tests/test_character_integration.py and tests/test_character_observations.py for racing scene writers, stale pins, interrupted staging, replacement denial, broken controls, overflow, occlusion and foreign build evidence. Confirm collection offline with uv run pytest --collect-only -q -k character.
- [x] 1.7 Run uv run pytest -q -k character before implementation. Record behavioral RED failures and passing controls in openspec/changes/produce-character-preview/verification.md. Resolve setup failures separately.
- [x] 1.8 Freeze conftest.py and all files under tests/ in openspec/changes/produce-character-preview/test-freeze.json. Check every path and SHA-256 before dispatch. Exclude implementation units from test ownership and return test or contract defects to planning.

## 2. Establish editable sources and conversion after freeze

- [x] 2.1 Implement manifest and normalized inspection checks in src/unity_coder/core/character_preview.py. Run uv run pytest -q tests/test_character_preview.py and confirm defective revisions cannot qualify for publication.
- [x] 2.2 Add source preparation, reopen, export and independent inspection in src/unity_coder/adapters/blender/character_preview.py. Connect actual import and material checks in src/unity_coder/adapters/unity/character_preview.py. Verify tests/test_character_preview.py passes with offline adapter doubles.
- [x] 2.3 Add scripts/verify_character_preview.py and document private setup, commands and rollback in docs/character-preview.md. Verify uv run python scripts/verify_character_preview.py --help lists source, motion, media and scene operations without launching tools.
- [x] 2.4 Resolve applicable direction using src/unity_coder/core/creative_baselines.py. Record current inherited authority or obtain human approval for a bounded representative engine preview before final work. Verify the approval scope, permitted variation and exact revision in openspec/changes/produce-character-preview/verification.md.
- [x] 2.5 Run uv run python scripts/verify_character_preview.py source under current grants. Reopen editable Blender sources in another location, compare export and actual import, retain rendered proof and reject missing texture, material, broken binding, incompatible shader and geometry faults. Require fresh passing ART-002 evidence for the corrected model.

## 3. Bind motion and media to the verified revision

- [x] 3.1 Implement rig-bound sampling and time-based diagnostics in src/unity_coder/core/character_motion.py and src/unity_coder/adapters/unity/character_preview.py. Verify uv run pytest -q tests/test_character_motion.py passes including rest-pose and rig revision changes.
- [x] 3.2 Run uv run python scripts/verify_character_preview.py motion on the pinned rig. Record both poses, transition, events and loop. Demonstrate bone mismatch, foot penetration and displacement with failing times, then revalidate corrected motion. Document timing units and ART-003 results in docs/character-preview.md and openspec/changes/produce-character-preview/verification.md.
- [x] 3.3 Add replaceable provider and audio checks in src/unity_coder/adapters/character_media.py. Verify uv run pytest -q tests/test_character_media.py passes including denied fallback, incompatible results and missing playback.
- [x] 3.4 Run uv run python scripts/verify_character_preview.py media for each authorized claim. Verify round trip, actual use, rejection controls and audio output duration and alignment. Record ART-005 results per provider and format in openspec/changes/produce-character-preview/verification.md and explain support limits in docs/character-preview.md.

## 4. Assemble the isolated preview

- [x] 4.1 Implement exclusive integration in src/unity_coder/character_integration.py using existing scheduling, registry and presentation checks. Run uv run pytest -q tests/test_character_integration.py. Confirm a second writer and stale dependencies cause zero scene writes, interrupted work stays private and compatible pins produce exact source and candidate hashes.
- [x] 4.2 Implement localized assembly and observation in src/unity_coder/adapters/unity/character_preview.py. Run uv run pytest -q tests/test_character_observations.py and confirm wrong build, changed state and mismatched evidence fail closed.
- [x] 4.3 Document the independent replacement decision in docs/character-preview.md. Obtain separate approval for the exact compatible replacement before applying it in an isolated successor. Verify frozen baseline hashes and references remain intact in openspec/changes/produce-character-preview/verification.md.
- [x] 4.4 Run uv run python scripts/verify_character_preview.py scene. Exercise localized controls and actual interactions in Editor and player. Demonstrate missing binding, overflow and face occlusion, retain affected regions and corrected captures, rerun applicable checks and record human composition review against the exact candidate in openspec/changes/produce-character-preview/verification.md.
- [x] 4.5 Confirm GREEN with uv run pytest -q -k "character or presentation or creative". Refactor only within owned files, rerun and compare openspec/changes/produce-character-preview/test-freeze.json. Recheck affected live evidence after changes.

## 5. Verify and hand off

- [x] 5.1 Review compliance against openspec/changes/produce-character-preview/specs/character-preview/spec.md before code quality and ownership review. Record both reviews, corrections and reruns in openspec/changes/produce-character-preview/verification.md.
- [x] 5.2 Run uv sync --frozen and uv run pytest -q offline without creative tools or credentials. Run uv run langgraph dev --allow-blocking, verify unity_coder discovery against langgraph.json and stop only the verification listener.
- [x] 5.3 Run pnpm exec openspec validate produce-character-preview --strict and git diff --check. Verify the freeze and existing worktree hashes. Finalize openspec/changes/produce-character-preview/verification.md with commands, exits, revisions, actual settings, evidence hashes, decisions, usage, blockers and per-ID results. Check H1–H3 and applicable I1–I3. Keep missing mandatory evidence open.
- [x] 5.4 In openspec/changes/produce-character-preview/verification.md identify the private handoff manifest for verify-integrated-media. Reopen the exact candidate and verify capture settings, corrected and faulty samples, expected regions and intervals are resolvable. Distinguish production evidence from outstanding E3, E4, VER-004, JDG-005 and VER-006 checks.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately. No automatic commit, push, merge or cleanup.
- Continue with verify-integrated-media before claiming M08 complete.
