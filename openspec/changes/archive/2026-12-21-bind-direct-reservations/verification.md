# Direct reservation verification

## Baseline

Git worktree list, rev-parse HEAD, ls-files -s -z and status --porcelain=v1 -z -uall captured 15 HEADs, logical index hashes and SHA-256 of pending paths in private session storage. M03 starts at 127afdf6934f40d5b81981029e439fa24fda2357 on codex/reconcile-execution-ledger. All five existing ledger modules and the outcomes fixture matched the archived verification hashes. No stash, reset or import from another worktree.

## RED and freeze

uv run pytest -q tests/test_ledger_binding.py --tb=short exited 1. All 14 cases failed in 2.27s. Lines 34 and 116 observed an empty persisted string before lookup. Invalid values passed protected admission. Host lookup was missing. Freeze before production edits covers tests/test_ledger_binding.py including embedded child process and synthetic fixtures. SHA-256 D886E3D8EE6F3B19DD97281B35A19E0F845367834A6EEFF0222E9509251A5950. Existing six inputs remain pinned to the archived change. Commands use offline uv with scrubbed credentials and unique short sibling basetemp via PYTEST_ADDOPTS.

## Targeted verification

Both commands used --tb=short and separate short temporary roots.

- uv run pytest -q tests/test_ledger_binding.py tests/test_ledger_admission.py initially exited 1 after admission changes. 16 passed and eight awaited request_binding. The replay and all malformed admission checks passed. After host lookup and refactoring, exit 0 with 24 passed in 7.78s.
- uv run pytest -q tests/test_ledger_binding.py tests/test_ledger_restart.py tests/test_ledger_settlement.py tests/test_model_calls.py tests/test_authority_dispatch.py exited 0 with 39 passed in 12.29s. Repeat after refactoring exited 0 with 39 passed in 12.53s.

The docs/delegated-apply.md example uses the same authenticated 5/1 settlement exercised by test_w1_after_two_restarts. The host supplies real approval and proof checks. The fixture supplies synthetic decisions. Historical behavior in docs/storage-compatibility.md matches the three copied-record cases.

## Inline specification review

| Admission scenario | Evidence |
| --- | --- |
| Last shared capacity | test_one_winner ran both races. Only one process could spend the final 70 of 100. |
| Downstream protection | test_shared_final_protection_and_transfers preserved final capacity. The final operation converted it once across identical replay. |
| Replay or identity conflict | test_durable_default_and_replay retained distinct identities across two runs and two operations. Replay after another attempt left bytes unchanged and changed stage failed. |
| Direct reservation survives interruption | test_w1_after_two_restarts observed the same persisted identity in two leased processes. The 20/5 hold remained, dispatch intent stayed absent and no transport receipt appeared. Owner denial left bytes unchanged. Version 2 settled version 1 once at 5/1 even with duplicate proof. |
| Explicit request identity | test_final_and_explicit_identity preserved spaces. test_model_digest_preserved matched the serialized provider identity with one fake send. test_binding_is_scoped_and_conflicts_block denied cross-run lookup and conflicting settlement. |
| Invalid binding | Five malformed inputs failed with identical ledger and projection bytes and one protected Judge call. |
| Historical unresolved reservation | Missing, empty and whitespace-only bindings retained 20/5 plus peer 2/1. Dispatch, replay, replacement and release were denied. The source copy stayed intact. Unshared reconciliation retained its wire format. |

## Inline code quality review

Self-review after the scenario review covered budget.py, execution_ledger.py and ledger_report.py. The guarded lookup reads the recorded operation in the original run without recalculating from the latest contract. Authority checks stay outside shared locks. Admission derives only from immutable fields after resolving the attempt. The shared guard still precedes the run guard. Reports expose waiting without exposing bindings. Missing historical evidence blocks peers before recovery and becomes unknown under leased recovery. No automatic release, resend or historical identity reconstruction was introduced.

Refactoring isolated admission identity and kept missing replay fields distinct from explicit null scope. The two targeted reruns above cover these changes. No blocking findings remained. The implementation, documentation and task changes reversed in memory to the original pending file hashes.

## Fresh integration evidence

- Python 3.12.16. uv sync --frozen and uv run pytest -q exited 0 offline. 860 passed in 849.92s. The existing PytestCollectionWarning for TestResult in tests/test_human_review.py remains.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> started on loopback. POST /assistants/search returned HTTP 200 listing unity_coder. The probe stopped its own process tree and confirmed the listener closed, exit 0.
- pnpm exec openspec validate bind-direct-reservations --strict and git diff --check exited 0. The seven frozen inputs matched. SHA-256 of the sorted pending implementation manifest (same method as the preceding change) was 85d3879f88b24d507b183ed135beac2c4ce482b6e2330151a773abfd1dcf3c6d across 16 source, test and documentation paths.
- All 14 other worktrees matched their original HEAD, index and pending-file snapshots. M03 retained its HEAD and index. Only the three ledger modules, two host documents and task checkboxes changed in existing files. Added the binding tests and this verification record.

All seven scenarios met. W1 is resolved for new enrolled reservations. Historical unbound holds remain reserved for owner review. No migration, provider calls, standing replacement approval or allowance renewal. M03 remains open for resume-authorized-work. Formal OpenSpec Verify and archive remain separate.
