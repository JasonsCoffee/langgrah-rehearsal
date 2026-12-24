# OpenSpec Verify — review-playable-candidates

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, 5/5 artifacts, 27/27 tracked tasks, 5 added requirements |
| Correctness | 5/5 mapped, 14 scenarios examined, one approval timing gap |
| Coherence | Core, adapter and client separation followed. The private listener depends on an active delta. |

No critical issues. Two warnings. Ready for archive with the limitations below. No implementation edits during Verify.

## Requirement and scenario review

Paths below use src/unity_coder unless prefixed with scripts or tests.

| Requirement | Evidence and scenarios |
| --- | --- |
| Share review state across clients | production_controls.py:30–62 and core/control_observation.py:97–112. Reconnect, capacity and missing route covered by tests/test_playable_workspace.py:13–52, both schema routes and the Edge/CLI reconnect record. |
| Inspect original evidence in context | playable_review.py:17–138 and review_workspace/review.js:39–68. Paired native samples, unavailable frames and revocation checked against tests/test_playable_workspace.py:55–104 and live browser observations. |
| Launch a verified candidate | adapters/unity/playable_review.py:13–66 and playable_review.py:189–209. Guided launch, duplicate and uncertain effects and incomplete journeys covered by tests/test_playable_launch.py and the pinned process receipt. |
| Route revision requests by impact | core/playable_review.py:44–97 and scripts/verify_playable_review.py:306–363. Fixed feet and widened dependencies covered by tests/test_playable_decisions.py and the isolated successor. |
| Decide separately on the current revision | core/playable_review.py:100–146 and playable_review.py:153–209. Choices, premature approval and material changes covered by tests/test_playable_decisions.py and owner history, with the timing exception below. |

## Warnings

1. **W1 — Readiness can lapse during decision recording.** In a disposable synthetic ReviewHost, inspection and submission observed ready, then both rechecks observed unready with unchanged scope. Four reads produced one persisted behavior vote. The host passes earlier readiness into Decisions.record and its current callback checks only scope. See playable_review.py:151–164, 189–209 and core/playable_review.py:116–146. Recheck current mandatory results and the independent recommendation under the decision guard before publication. Freeze a regression for unchanged identity with withdrawn readiness, including reopening. This probe used no real owner records.
2. **W2 — The study browser requires the active delta.** scripts/verify_playable_review.py:233–246 reads a fixed active planning path. Archive removes that path. Keep live actions closed on route loss. Provide an explicitly authorized read-only archived review using a pinned artifact and test reopening after archive. The independent receipt replay does not require the listener.

## Verification evidence

Fresh focused pytest selection including the previously intermittent direct receipt case passed 105 tests. All 204 frozen hashes matched. JavaScript syntax and strict change validation passed. Apply recorded 1383 passes on its full rerun after one intermittent failure. Verify reused that full-run and graph evidence. No fresh Unity runs or model calls.

Replayed 144 original images across both revisions, checked packet a2dc1be5, Judge ebc96f08 and decisions 90063886. Evidence 1075bac0 remained ready for candidate 96504651, build fc85b142. Both owner decisions matched, a different build failed completion and delivery remained false. No evidence of readiness withdrawal in this study.

DEV-004, DEV-005 and E5 demonstrated in the bounded study. W1 and W2 remain follow-up work. M09 stays open for controlled delivery. No target reconciliation or delivery granted.
