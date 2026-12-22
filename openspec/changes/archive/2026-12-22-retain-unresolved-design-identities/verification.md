# Apply evidence — retain unresolved design identities

## Baseline

M05 on codex/synchronize-game-design at d1a4a77a177c820ded705f6ef06024d29d6e48b1. Private HEAD, index and pending-file SHA-256 inventories of all 17 worktrees matched the planning handoff. The existing source, tests, documentation, warning fix and OpenSpec records remain uncommitted. Offline uv sync --frozen and uv run pytest -q tests/test_game_design.py exited 0. All nine control tests passed.

## Regression and freeze

uv run pytest -q tests/test_design_sync_history.py --tb=short exited 1 before production edits. Eight failures and two passes. Duplicate, partial and unanchored intermediates all returned an empty removal set and no task:bonus reason after restart. Mixed uncertainty, both returns, historical media and missing-link widening failed too. Settled readdition and never-established identity controls passed. Removing the prior visible key from the comparison baseline explains the false absences and additions.

Frozen SHA-256 digests checked before editing production code and again on verification.

- tests/test_design_sync_history.py 85e104b0093aee4f8e7b5cd1f2e733b77bb6465664ddaa4fafaaa7f3ae904c6c
- tests/test_game_design.py ad8c58d31a73ce1d93deed8ada11f3e690a54da19ae60f0620c6b7e68719a616
- tests/fixtures/game_design/brief.json aa01400c93b191211df41662b459f3ae6624318389aaf8ae10090d187604a553
- tests/fixtures/game_design/decisions.json 601ee2e1f886c9928d090478f662f5e539e34b0e380d4954af983e294cec0fb0
- tests/fixtures/game_design/expected.json e36dbcff0ef16c8574e6c9d4ac5ba4b38f14263d8b8d61f7f095b593580bfcf3
- tests/fixtures/game_design/reference.png 4371149be76808ede2e39736bd07c9a9209f1d6207cfb3a530c7a2e84ab1a5a2

## Implementation and focused verification

- uv run pytest -q tests/test_design_sync_history.py passed 10 (exit 0).
- uv run pytest -q tests/test_design_sync_history.py tests/test_game_design.py passed 19 before and 19 after refactoring (exit 0 both times). Frozen digests matched.
- The initial standalone example probe could not import test_game_design outside pytest. Including tests on the disposable interpreter's import path fixed the probe without editing tests. Executing the Python example in docs/game-design-model.md against reopened registers passed for both partial and duplicate imports (exit 0). Each report removed only bonus, identified task:bonus, output:b and check:b with reason bonus, and had no new effects on replay.

## Inline specification self-review

All six scenarios of Report incremental effects mapped to src/unity_coder/core/design_sync.py and the following offline tests. No coverage gaps identified.

| Scenario | Behavior and evidence |
| --- | --- |
| Reorder ten requirements | The complete baseline uses the existing visible map. tests/test_game_design.py test_impact_one_of_ten retains nine approvals, identifies move and follows the chain to check:c. |
| Reconcile incomplete evidence | The observation merge retains unknown omissions. test_impact_uncertain and tests/test_design_sync_history.py test_missing_link_keeps_review_wide cover distinct change classes and missing edges. |
| Confirm removal after duplicate anchors | test_confirm_removal_after_restart checks no early removal, then a precise reason across cyclic links. |
| Confirm removal after a partial import | The same test reopens an empty partial revision, checks exact downstream effects and verifies deterministic comparison, unchanged history and empty replay. Also covers an unanchored row. |
| Resolve repeated uncertainty independently | test_independent_absence_is_settled_once carries bonus over three gaps while settling stage exactly once. test_ambiguity_alone_never_establishes_presence rejects invented presence. |
| Recover a visible identity | test_return_does_not_grant_approval covers original and changed content, withheld approval and dependent holds. test_media_is_pinned_at_last_observation checks the prior image. test_real_readdition_after_settled_absence distinguishes a new addition. |

## Inline quality self-review

The complete, unambiguous fast path uses the current map. Otherwise _baseline visits the trusted history once, extracts each earlier revision of the same document once with then-current image heads and reuses the final view. Cost includes reading each relevant document and its image map. _observe forgets a settled absence while retaining uncertain prior entries. _identity uses the decision, approval and conflict state at the compared endpoints. Historical content cannot populate current eligibility. No mutable cache, contract changes, dependencies or register writes. Existing visited sets bound downstream traversal. Full trusted history from the same register remains required.

A disposable offline Python probe enumerated 625 four-step sequences of visible, absent, partial, duplicate and unanchored observations after an initially visible item. It checked 2,500 adjacent transitions against expected additions and removals, empty replay effects, unrelated document isolation and rejection of different scopes and document keys (exit 0). No blocking findings.

## Final integration

- Offline uv run pytest -q passed 1,058 tests in 883.12 seconds with no warnings (exit 0). Credentials were filtered and Unity was not used.
- With PYTHONUTF8=1, uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> served unity_coder via POST /assistants/search (HTTP 200). Discovery probe closed its own server and confirmed listener shutdown (exit 0).
- pnpm exec openspec validate retain-unresolved-design-identities --strict and git diff --check exited 0. No trailing whitespace found in the changed comparison, new regression tests or updated guide.
- Frozen hashes matched. All 16 other worktrees matched their initial inventories. M05 HEAD and index stayed unchanged. Only design_sync.py, the Game Design Model guide and this change's task list were updated. Added the regression file and this report. The previous warning fix, archive, synced spec and unrelated pending content were preserved.

GDM-004 corrective acceptance is met offline. The original six scenarios in this change include the two inherited cases and four new cases. Formal Verify, sync and archive remain separate. M05 compiler and milestone acceptance remain open.
