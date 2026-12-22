# OpenSpec Verify — synchronize-game-design

2026-12-22. Superpowers schema. Ready for archive with one warning. No critical issues, skipped checks or additional suggestions.

| Dimension | Result |
| --- | --- |
| Completeness | 5/5 artifacts, 15/15 tracked tasks, 5 added requirements implemented. |
| Correctness | 5/5 requirements mapped, 9/9 planned scenarios exercised. GDM-004 has a multi-revision limitation below. |
| Coherence | The five design decisions map to the modules below. Existing snapshot, confinement, adapter path rules and offline fixture patterns are reused. No runtime contract mutation. |

## Implementation and scenario coverage

Paths below refer to src/unity_coder/core and tests/test_game_design.py.

| Requirement | Implementation | Scenario evidence |
| --- | --- | --- |
| Preserve original design evidence | design_sources.py:40–103 | Lines 52–82 cover replay, revision, restart and invalid evidence. |
| Classify intent with provenance | design_intent.py:9–73 | Lines 83–99 cover the mixed brief and image provenance. |
| Reconcile conflicting authority | design_sources.py:104 onward and design_decisions.py:19–83 | Lines 112–147 exercise rejected resolutions, replay and the owner decision trail. Human acceptance recorded in verification.md. |
| Report incremental effects | design_sync.py:18–53 | Lines 148–188 check ten reordered requirements, downstream effects, replay and uncertain input. |
| Propose eligible feature scope | design_scope.py:7–48 | Lines 189 onward exercise playable selection, exclusions, scope expansion and cyclic holds. |

## Warning — GDM-004

An extra offline probe used complete v1 with bonus linked to task:bonus, followed by v2 with duplicate bonus anchors or an empty partial import, then complete v3 omitting bonus. In both cases v1 to v2 correctly widened review. Comparing v2 to v3 returned no removal, no effects and uncertain false. Comparing v1 to v3 correctly reported bonus removed and task:bonus affected.

In design_sync.py:28–36 the prior visible keys omit the unresolved identity. The current view alone determines uncertainty. Until corrected, compare against the last complete unambiguous baseline and retain earlier holds. Before compiler integration, add frozen three-revision regression cases and preserve unresolved identities across comparisons or require a reliable baseline. Verify confirmed removals propagate once and identical replay adds no effects.

## Checks

The Apply run passed 1,048 offline tests before the separate TestResult collection fix. Only evidence.py changed after Apply. Verify repeated collection with PytestCollectionWarning treated as an error and collected 1,048 cleanly. The four modules test_game_design, test_human_review, test_verification and test_adapters passed 67 tests with the same warning policy. All frozen test hashes matched. Strict change validation and git diff --check passed. The complete suite was not rerun during Verify.

The review covers a synthetic structured Harness. Contract generation and M05 completion remain outstanding.
