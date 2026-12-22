
# M04 publication verification

git worktree list --porcelain, git rev-parse HEAD, git ls-files -s and git status --porcelain -uall with private hashes captured across 16 worktrees at baseline. codex/scope-worker-context at b8c1bb0b78f715b48a7ae2851c9725b9d0eee612 had 50 pending files. Only new planning files since corrective archive. uv sync --frozen and uv run pytest -q tests/test_worker_handoff.py tests/test_integration_failures.py tests/test_worker_knowledge.py --tb=short exited 0, 13 passed. All checks offline.

## Test freeze

uv run pytest -q tests/test_production_artifacts.py --tb=short exited 1. All eight cases collected. Missing publication and discussion interfaces prevented isolated use, conflict handling, corruption checks, propagation and escalation. All data and callbacks are synthetic and defined within the new test file. Frozen before production edits.

    4116f2e7521b54b39d453c1f193992038503c04f3495bbe37b1ec17002dd31ef  tests/test_production_artifacts.py


## Focused commands

All pytest commands used uv run pytest -q with --tb=short, credentials filtered and separate short temporary directories. All exited 0 unless stated.

- tests/test_production_artifacts.py -k publication passed 5, including one winner for simultaneous replacements.
- tests/test_production_artifacts.py -k propagation initially exited 1. Direct head checks returned no hold for a dependent. After walking the exact dependency graph, 1 passed. The combined -k "publication or propagation" passed 6.
- tests/test_production_artifacts.py -k discussion passed 2.
- tests/test_production_artifacts.py tests/test_worker_handoff.py passed 9 before and 9 after sharing traversal across dependency branches, checking the storage envelope and rechecking discussion authorization at dispatch. Fixture hashes unchanged.
- -s tests/test_worker_knowledge.py tests/test_worker_handoff.py tests/test_scoped_context.py tests/test_compact_edits.py tests/test_context_efficiency.py tests/test_pinned_repair_targets.py tests/test_production_artifacts.py tests/test_integration_failures.py tests/test_authority_disclosure.py tests/test_authority_review.py passed 66. The prior offline child-process recovery probe repeated index loss and reconstructed a question, exchange and assignment with no change to private ledger bytes. Signature, method, component and dependency costs remained 3177, 3261, 8009, 8168. Only the last included dependency content.

## Inline specification review

| Scenario | Evidence and outcome |
| --- | --- |
| Consume an exact verified component | production_artifacts.py Registry.publish and use, test_publication_isolated_and_denied. Identical retry, verified bytes in a disposable destination, provenance and no approval effect. |
| Reject unsupported reuse | Same case and test_publication_compare_and_publish. Missing, incompatible, draft, unauthorized and stale revisions refused. |
| Replace a skeleton | Registry._reason, test_propagation_transitive_and_history. Old clip and binding held, independent texture eligible, explicit reverified replacements restore use. |
| Recover without stale authority | Registry.history and production_snapshot.py, test_publication_invalid_storage and propagation. Intact history separately accessible. Unsupported version, corruption and truncation refused without reset. |
| Persistent disagreement | discussion.py Discussion.turn and test_discussion_limit_and_resolution. Two calls, deterministic escalation, restart and no third call. A separate question resolves. |
| Resolution or interruption | Same case and test_discussion_interruption_and_revocation. Closed, revoked or uncertain attempts produce no extra calls. |

## Inline quality review

Checked private guard scope, compare-and-publish, content and metadata identity, transitive evidence checks, interrupted callbacks, duplicate IDs and separation of historical reads from authorized isolated use. New stores require explicit initialization, have independent v1 formats and no migration of older records. No dependencies added. The trusted host supplies exact evidence and permission checks and a confined integration callback. A callback must not re-enter the registry. The discussion gate retains unknown results for owner reconciliation. No changes to existing task state, provider dispatch, acceptance or ledger implementation. No blocking findings after the propagation correction and refactor.

## Final integration and milestone evidence

Python 3.12.16. All checks below exited 0.

- uv sync --frozen checked 93 packages. Offline uv run pytest -q passed 1,039 in 883.54 seconds with one existing PytestCollectionWarning about TestResult in tests/test_human_review.py.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> served unity_coder via POST /assistants/search (200). Listener closed after discovery.
- pnpm exec openspec validate publish-production-artifacts --strict and git diff --check passed.
- The 32 pending M04 docs, source and test files have aggregate SHA-256 a661c0eec12336be2988fb75adcc219feceb0ae0d9769037d36d41c7cb9a63b9. Hash each raw file, concatenate lowercase digest, two spaces, repository-relative slash path and LF in path order, then hash that stream. Only the checklist changed since the tested snapshot. Compared with the Apply baseline, existing edits are confined to the documentation index link and task ticks. Six additions cover documentation, evidence, three modules and the frozen tests. HEAD and index unchanged. All 15 other worktrees unchanged.

M04 offline coverage includes KNW-001/002/005/006, COL-001/002/003/004 and RES-003 across scoped context, pinned repair and publication, including D2, D3 and J3. Across three paired runs, lexical estimates fell from 3713/1751 to 580/80 with identical result bytes, no scoped disclosure marker and no renewal. These figures measure the fixture only.

The new facilities are opt-in for small private stores. The trusted host must supply evidence, permissions and isolated destinations. No live model, provider, Unity, human acceptance or release was exercised. For rollback stop consumers, retain private evidence and use a separate checkout at the recorded base. Do not reopen new state with an older reader.

