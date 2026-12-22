# OpenSpec Verify — publish-production-artifacts

2026-12-22. Pass. No critical findings, warnings or suggestions.

| Dimension | Result |
| --- | --- |
| Completeness | All five planning artifacts done, 10/10 tasks, 3/3 requirements and 6/6 scenarios covered. |
| Correctness | Exact pins, dependency holds and discussion bounds passed the offline scenarios. The final focused rerun of tests/test_production_artifacts.py and tests/test_worker_handoff.py passed 9/9. |
| Coherence | Explicit opt-in stores and trusted host checks match the design. No new authority to complete tasks, accept work or deliver it. |

## Implementation evidence

Under src/unity_coder/core/, production_artifacts.py lines 64–155 implement publication and use. Lines 89–118 walk dependency pins and separate history from current access. production_snapshot.py lines 11–43 guard persisted state. discussion.py lines 47–101 enforce durable attempts and escalation.

| Scenario | Evidence and outcome |
| --- | --- |
| Consume an exact verified component | production_artifacts.py Registry.publish and use, test_publication_isolated_and_denied. Identical retry, verified bytes in a disposable destination, provenance and no approval effect. |
| Reject unsupported reuse | Same case and test_publication_compare_and_publish. Missing, incompatible, draft, unauthorized and stale revisions refused. |
| Replace a skeleton | Registry._reason, test_propagation_transitive_and_history. Old clip and binding held, independent texture eligible, explicit reverified replacements restore use. |
| Recover without stale authority | Registry.history and production_snapshot.py, test_publication_invalid_storage and propagation. Intact history separately accessible. Unsupported version, corruption and truncation refused without reset. |
| Persistent disagreement | discussion.py Discussion.turn and test_discussion_limit_and_resolution. Two calls, deterministic escalation, restart and no third call. A separate question resolves. |
| Resolution or interruption | Same case and test_discussion_interruption_and_revocation. Closed, revoked or uncertain attempts produce no extra calls. |

See verification.md for frozen inputs, integrated results, scope and rollback. The full suite passed with one existing collection warning. Evidence is offline and does not establish live production deployment.
