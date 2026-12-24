# Tasks

## 1. Reproduce W1 and freeze test ownership

- [x] 1.1 Record git status --short --untracked-files=all, HEAD, index and private pending-file hashes in openspec/changes/revalidate-calibration-evidence/verification.md. Run uv sync --frozen and uv run pytest -q -k character. Confirm the baseline passes with offline tools.
- [x] 1.2 Author tests/test_calibration_evidence.py with an independent temporary study, review, replacement, conversion, successor and pinned handoff. Collect with uv run pytest --collect-only -q tests/test_calibration_evidence.py and confirm intact replay, missing PNG, altered measurement, unreadable file, invalid or empty pins, wrong review, escape and restored-file cases.
- [x] 1.3 Cover staging, candidate, exercise, fresh audit and historical replay in tests/test_calibration_evidence.py with fake effects. Include drift after planning, during a build and before handoff publication. Assert the next effect is withheld, unrelated paths are never read and completed effects and prior records survive.
- [x] 1.4 Run uv run pytest -q tests/test_calibration_evidence.py. Record meaningful RED in openspec/changes/revalidate-calibration-evidence/verification.md showing existing code accepts nested drift with intact outer hashes. Require a passing intact control. Resolve setup errors separately.
- [x] 1.5 Freeze conftest.py and all files under tests/ in openspec/changes/revalidate-calibration-evidence/test-freeze.json. Recompute every path and SHA-256 before implementation. Exclude tests from implementation ownership and return test defects to planning.

## 2. Enforce retained evidence checks after freeze

- [x] 2.1 In scripts/verify_character_preview.py share conversion validation between preparation and candidate reuse. Authenticate the correct report before reading its confined file set. Run uv run pytest -q tests/test_calibration_evidence.py -k candidate and verify missing or altered evidence produces safe diagnostics.
- [x] 2.2 In scripts/verify_character_preview.py guard staging, build, player launch, successful replay and receipt publication. Run uv run pytest -q tests/test_calibration_evidence.py and verify all positive and denial controls turn GREEN with no unauthorized writes, launches or receipts.
- [x] 2.3 Refactor only within the runner. Run uv run pytest -q -k "character or calibration or creative" and compare all frozen hashes. Require passing controls for direct source drift, old handoff integrity and unchanged valid approvals.
- [x] 2.4 Update docs/character-preview.md with nested file requirements, diagnostic handling and read-only recovery. Check uv run python scripts/verify_character_preview.py --help and verify the documented audit path remains available without starting tools.

## 3. Verify the correction

- [x] 3.1 Run uv run python scripts/verify_character_preview.py audit against the retained r4 package using its original host pins. Confirm candidate deb52751, full build 2809cfbd and handoff 81f5d8c1. Compare before and after hashes. Demonstrate W1 denial by simulating a missing wave4.png read without changing private evidence. Report unavailable evidence separately.
- [x] 3.2 Review all six scenarios in openspec/changes/revalidate-calibration-evidence/specs/character-preview/spec.md against implementation and tests. Then review ownership, path safety, compatibility and code quality. Document findings and reruns in openspec/changes/revalidate-calibration-evidence/verification.md.
- [x] 3.3 Run uv sync --frozen and uv run pytest -q offline without Unity or Blender. Run uv run langgraph dev --allow-blocking, confirm unity_coder discovery and stop only the verification listener. Record results and limits in openspec/changes/revalidate-calibration-evidence/verification.md.
- [x] 3.4 Run pnpm exec openspec validate revalidate-calibration-evidence --strict and git diff --check. Recheck freeze, worktree hashes and original decisions. Finalize openspec/changes/revalidate-calibration-evidence/verification.md with exits, revisions, per-scenario outcomes and outstanding M08 work.

## Workflow follow-up

- Request Verify, sync and archive separately. No automatic commit, push, merge or cleanup.
- Continue with verify-integrated-media after W1 is resolved.
