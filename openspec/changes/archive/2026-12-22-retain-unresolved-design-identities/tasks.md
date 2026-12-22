# Tasks

## 1. Reproduce and freeze

- [x] 1.1 Record HEAD, index and pending file hashes privately. Summarize the baseline in openspec/changes/retain-unresolved-design-identities/verification.md. Run uv sync --frozen and uv run pytest -q tests/test_game_design.py. Require nine passing controls.
- [x] 1.2 Author tests/test_design_sync_history.py using disposable registers and tests/fixtures/game_design/brief.json. Cover both archived three-revision failures, restart, repeated mixed uncertainty, independent removal, return unchanged or edited, confirmed absence followed by addition, and replay. Check expected downstream reasons and unchanged authority against all six scenarios.
- [x] 1.3 Run uv run pytest -q tests/test_design_sync_history.py --tb=short. Record RED in openspec/changes/retain-unresolved-design-identities/verification.md. Confirm both warning cases fail because bonus and task:bonus are missing from the final impact.
- [x] 1.4 Freeze the new tests, tests/test_game_design.py and all inputs under tests/fixtures/game_design in openspec/changes/retain-unresolved-design-identities/verification.md by SHA-256. Recheck before production edits. Return fixture defects to planning.

## 2. Correct comparison and document usage

- [x] 2.1 Implement comparison against reliable prior observations in src/unity_coder/core/design_sync.py. Run uv run pytest -q tests/test_design_sync_history.py. Require confirmed removals and their downstream effects exactly once across restart, no false addition after uncertainty and no renewed approval.
- [x] 2.2 Run uv run pytest -q tests/test_design_sync_history.py tests/test_game_design.py to GREEN. Refactor only src/unity_coder/core/design_sync.py and repeat. Compare frozen hashes and verify the original one-of-ten result, uncertain review, cyclic traversal and deterministic replay.
- [x] 2.3 Update docs/game-design-model.md with the trusted history requirement and an adjacent-revision example. Check the example against tests/test_design_sync_history.py and show the confirmed removal, dependent effects and empty replay.

## 3. Review and integration

- [x] 3.1 Map both existing and all four added scenarios in openspec/changes/retain-unresolved-design-identities/specs/game-design-model/spec.md to behavior and passing tests in openspec/changes/retain-unresolved-design-identities/verification.md. Resolve coverage gaps.
- [x] 3.2 Review src/unity_coder/core/design_sync.py for scope isolation, evidence ordering, conservative uncertainty, bounded traversal, authority and compatibility. Record findings in openspec/changes/retain-unresolved-design-identities/verification.md and repeat affected tests after corrections.
- [x] 3.3 Record fresh offline uv run pytest -q, uv run langgraph dev --allow-blocking discovery of unity_coder, pnpm exec openspec validate retain-unresolved-design-identities --strict and git diff --check in openspec/changes/retain-unresolved-design-identities/verification.md. Require successful checks without Unity or credentials, unchanged frozen hashes and preserved prior edits. Distinguish GDM-004 evidence from remaining M05 compiler work.
