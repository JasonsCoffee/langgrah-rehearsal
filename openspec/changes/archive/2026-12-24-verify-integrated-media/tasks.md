# Tasks

## 1. Establish the evidence boundary and freeze checks

- [x] 1.1 Capture git status --short --untracked-files=all, HEAD, index and private pending hashes. Run uv sync --frozen and uv run pytest -q -k "character or calibration or creative". Record the baseline and all 15 scenario owners in openspec/changes/verify-integrated-media/verification.md.
- [x] 1.2 Run uv run python scripts/verify_character_preview.py audit with the original r4 host pins. Verify deb52751, full tree 2809cfbd and handoff 81f5d8c1. Reconcile ART-002 through ART-005, DEL-001 and E3 against both M08 archives. Record source, import, rejection, replacement, audio and human evidence and any checks to renew in openspec/changes/verify-integrated-media/verification.md.
- [x] 1.3 Confirm authorized tools, short private directories, input method, device, performance protocol, independent review budget and final review reservation. Document grants and dependencies in openspec/changes/verify-integrated-media/verification.md. Flag missing capabilities before use.
- [x] 1.4 Have the test owner prepare tests/fixtures/integrated_media.json with target profiles, both locales, reference policy, exact regions, ordered samples, thresholds, journey state, performance limits and rubric. Verify uv run python -m json.tool tests/fixtures/integrated_media.json and record independent plan review and applicable owner decisions before production.
- [x] 1.5 Author tests/test_integrated_comparison.py for repeated observations, wrong host or build, altered evidence, missing time samples, misleading flags and local defects hidden by a passing global score. Confirm uv run pytest --collect-only -q tests/test_integrated_comparison.py covers positive and negative controls.
- [x] 1.6 Author tests/test_integrated_journey.py for restart persistence, cancellation, inconclusive input, missing player, noisy or incomplete measurements, measured breaches and recovery. Confirm collection with uv run pytest --collect-only -q tests/test_integrated_journey.py.
- [x] 1.7 Author tests/test_integrated_review.py for independence, evidence grants, higher-ranked mandatory failure, duplicate and advisory findings, unknown denominators, cost, stale decisions and denied delivery. Confirm collection with uv run pytest --collect-only -q tests/test_integrated_review.py.
- [x] 1.8 Run uv run pytest -q -k integrated. Demonstrate a behavioral RED with an existing observation accepted despite changed local evidence or a missing journey step. Retain a passing control and separate setup failures in openspec/changes/verify-integrated-media/verification.md.
- [x] 1.9 Freeze conftest.py and all tests/ paths and SHA-256 values in openspec/changes/verify-integrated-media/test-freeze.json. Independently recheck the full set before dispatch. Exclude implementation units from test ownership and return test or contract defects to planning.

## 2. Compare compatible evidence after freeze

- [x] 2.1 Implement controlled observation and comparison results in src/unity_coder/core/integrated_comparison.py. Run uv run pytest -q tests/test_integrated_comparison.py and verify incompatible inputs stop before scoring and localized failures survive a passing aggregate.
- [x] 2.2 Add capture and independent measurements to src/unity_coder/adapters/unity/integrated_media.py and scripts/integrated_fixture/Measure.cs. Verify raw frames, original images, bounds, foot heights and timestamps resolve by digest using offline doubles in tests/test_integrated_comparison.py.
- [x] 2.3 Add private preflight, capture and replay operations to scripts/verify_integrated_media.py. Document host pins, grants, evidence layout and rollback in docs/integrated-media.md. Check uv run python scripts/verify_integrated_media.py --help starts no tools.
- [x] 2.4 Use the authorized exclusive integration path to stage separate candidates. Confirm the original r4 hashes remain fixed and any changed reference has scoped approval. Record the exact scene, source and build identities in openspec/changes/verify-integrated-media/verification.md.
- [x] 2.5 Run uv run python scripts/verify_integrated_media.py capture on each host under approved grants. Repeat pinned controls and capture both poses, transition, event and loop. Record VER-004 and E4 measurements for isolated face obstruction, overflow, broken binding and foot penetration in openspec/changes/verify-integrated-media/verification.md. Require actual affected regions or intervals, passing global controls and rejection of a foreign build.

## 3. Verify journeys and performance

- [x] 3.1 Implement state and timing checks in src/unity_coder/core/integrated_journey.py. Run uv run pytest -q tests/test_integrated_journey.py and require Editor-only, inconclusive and under-sampled claims to remain blocked.
- [x] 3.2 Add scripts/integrated_fixture/Journey.cs and connect src/unity_coder/adapters/unity/integrated_media.py and scripts/verify_integrated_media.py. Document private state, input, relaunch and timing conditions in docs/integrated-media.md. Verify uv run python scripts/verify_integrated_media.py journey --help.
- [x] 3.3 Run uv run python scripts/verify_integrated_media.py journey in Editor and Windows x64 player. Verify both locales, pending selection, confirmed state, cancelled alternative and state after process restart. Retain input evidence and any inconclusive attempts in openspec/changes/verify-integrated-media/verification.md.
- [x] 3.4 Run uv run python scripts/verify_integrated_media.py performance on each target. Record raw timing, sample counts, p95, frozen limits, diagnostics, an observed breach and clean repeat in openspec/changes/verify-integrated-media/verification.md. Hold VER-006 if the injected breach is unmeasured.
- [x] 3.5 Rerun capture, journey and performance operations on the same corrected revision per target after all fixture changes. Recheck E3 dependencies and E4, VER-004 and VER-006 regressions. Resolve faulty and corrected originals from openspec/changes/verify-integrated-media/verification.md using private relative identifiers.

## 4. Assess quality and obtain scoped decisions

- [x] 4.1 Implement rubric and metric handling in src/unity_coder/core/integrated_review.py. Run uv run pytest -q tests/test_integrated_review.py. Confirm higher scores cannot reverse a mandatory failure, missing observations remain unknown and duplicate findings do not inflate rates.
- [x] 4.2 Connect the authorized review and human decision boundaries in scripts/verify_integrated_media.py. Document evidence access, rubric, usage and limitation reporting in docs/integrated-media.md. Run uv run pytest -q -k "integrated or authority_review" and verify denied disclosure and stale approvals stop.
- [x] 4.3 Obtain independent read-only assessment of two exact candidates using the approved rubric and authorized evidence. Record comparative ranking, blocking findings, advisory actions, dispositions, denominators and reconciled costs for JDG-005 in openspec/changes/verify-integrated-media/verification.md. Recheck affected work and secure final review before human acceptance.
- [x] 4.4 Present launch instructions, references, motion, outcomes and unresolved limitations for the corrected candidate. Record separate owner behavior and visual decisions against exact hashes in openspec/changes/verify-integrated-media/verification.md. Confirm neither prior acceptance nor a Judge recommendation grants delivery.

## 5. Verify and report the milestone

- [x] 5.1 Run uv run pytest -q -k "integrated or character or calibration or creative" to confirm GREEN. Refactor within owned files, rerun and compare openspec/changes/verify-integrated-media/test-freeze.json. Repeat affected live checks and renew stale decisions.
- [x] 5.2 Review compliance with openspec/changes/verify-integrated-media/specs/integrated-media/spec.md before code quality, portability and ownership. Record findings, repairs and reruns in openspec/changes/verify-integrated-media/verification.md.
- [x] 5.3 Run uv sync --frozen and uv run pytest -q offline without creative tools. Run uv run langgraph dev --allow-blocking, verify unity_coder discovery and stop only the verification listener. Record exits in openspec/changes/verify-integrated-media/verification.md.
- [x] 5.4 Run pnpm exec openspec validate verify-integrated-media --strict and git diff --check. Reopen the final private evidence, compare retained hashes and pending worktrees, and finalize openspec/changes/verify-integrated-media/verification.md with per-ID outcomes, commands, usage, authority, limitations and remaining gaps. Leave M08 open if any required evidence is missing.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately before formal milestone closure. No automatic commit, push, merge, cleanup or delivery.
