# OpenSpec Verify — retain-unresolved-design-identities

2026-12-22. Ready for archive. No critical findings, warnings, suggestions or skipped checks.

| Dimension | Result |
| --- | --- |
| Completeness | All five Superpowers artifacts present and 10/10 tracked tasks complete. One modified requirement, Report incremental effects. |
| Correctness | 1/1 requirement mapped and 6/6 scenarios covered. Both archived GDM-004 failure sequences passed after restart. |
| Coherence | The comparison uses existing projections, immutable records, authority and traversal conventions. No new grants, mutable storage, compiler behavior or runtime contract changes. |

## Correctness and design evidence

In src/unity_coder/core/design_sync.py:20–49, uncertain observations retain comparison evidence by document and scope with historical image pins. Lines 52–69 use endpoint authority and distinguish return from readdition. Lines 70–91 propagate downstream reasons with cycle protection and widen review for missing edges.

| Scenario | Evidence |
| --- | --- |
| Reorder ten requirements | tests/test_game_design.py:148 preserves nine approvals and follows the changed requirement to its stale check. |
| Reconcile incomplete evidence | tests/test_game_design.py:170 and tests/test_design_sync_history.py:122 retain ambiguity and flag missing dependencies. |
| Confirm removal after duplicate anchors | tests/test_design_sync_history.py:32 verifies no premature removal and a single confirmed effect per dependent. |
| Confirm removal after a partial import | The same restart test checks reopened history, deterministic results and empty replay. |
| Resolve repeated uncertainty independently | tests/test_design_sync_history.py:58 and :112 distinguish settled removals from unresolved or never-established identities. |
| Recover a visible identity | tests/test_design_sync_history.py:76, :91 and :102 check edited and unchanged returns, media pins, approval loss and genuine readdition. |

## Verification runs

The worktree matched the Apply handoff before Verify. The full offline run in verification.md passed 1,058 tests without warnings. Verify freshly ran uv run pytest -q tests/test_design_sync_history.py tests/test_game_design.py with 19 passes. Frozen file hashes matched. Both documented examples returned bonus removed and task:bonus, output:b and check:b affected. The supplemental probe repeated 2,500 adjacent transitions, replay and scope checks successfully. Strict change validation passed.

The prior warning in synchronize-game-design is resolved for the documented complete authenticated register history. Filtered history is outside this guarantee. M05 still requires compile-production-contracts.
