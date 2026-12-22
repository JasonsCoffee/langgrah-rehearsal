
# M03 operational recovery verification

## Baseline

On codex/reconcile-execution-ledger at 127afdf6934f40d5b81981029e439fa24fda2357, captured git worktree list --porcelain, HEADs, logical index hashes and pending-file SHA-256 values from git status --porcelain -uall for all 15 worktrees. The 43-path fingerprint ecc28cdae5d7422bfc258a4c0ae00972443032d67fd214bf8c422d93c3e85906 and 20 frozen pins match archived M03 evidence. For isolated rollback inspection use that uncommitted composite. Retain all subsequent decisions, receipts and holds and keep affected workers paused.

Offline uv sync --frozen succeeded. uv run pytest -q tests/test_resume_worker.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_ledger_restart.py passed all 53 controls in 37.53s. Both exited 0.

## Frozen regression inputs

uv run pytest -q tests/test_operational_ledger_recovery.py --tb=short collected 20 and exited 1 before production edits. 18 failed and 2 passed in 5.80s. test_order[changed,revoked] entered accounting and test_order[eligible] skipped owner authorization. All nine test_refused_before_accounting cases entered recovery. test_receipt_boundary[proof,permission] skipped the owner query and [cancel] changed the checkpoint and added records. test_pending_publication finished writes despite refusal. Both test_fresh_reconnects cases missed the expected owner query. The absent and eligible receipt controls passed.

SHA-256 frozen before implementation, including the fresh-process helper. Existing inputs retain their prior pins.

```
tests/operational_ledger_worker.py f45a60a4b5cae5e3edd9f7c29257f2ac5ffba490f77742ecde5b16d54a4f6f1e
tests/test_operational_ledger_recovery.py c16dddfd2844ab95684893a2bd291f96ffe876fd6f6739305d795ef47bf635d2
```

## Implementation checks

All commands below exited 0 offline. Rechecked the 20 archive hashes and both new hashes after the implementation-only refactor.

- uv run pytest -q tests/test_operational_ledger_recovery.py tests/test_resume_worker.py --tb=short passed 25 in 14.03s.
- uv run pytest -q tests/test_operational_ledger_recovery.py tests/test_ledger_binding.py tests/test_ledger_settlement.py tests/test_ledger_restart.py --tb=short passed 45 in 17.25s.
- uv run pytest -q tests/test_operational_ledger_recovery.py --tb=short passed 20 in 9.88s, then 20 in 9.82s after extracting the repeatable refusal check and pinning the checkpoint before the initial authorization callback.
- uv run pytest -q tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_effects.py --tb=short passed 52 in 73.19s.

The four rows in docs/runtime-resilience.md match test_order. In the original failing trace, changed and revoked recorded ended then account. The fixed worker refuses before account. Only the eligible case reaches account after prepare and the owner's query.

## Scenario review

Inline review against specs/execution-lifecycle/spec.md. Source names below are relative to src/unity_coder/core. Test IDs refer to tests/test_resume_transitions.py, tests/test_resume_transition_recovery.py and tests/test_operational_ledger_recovery.py.

| Scenario | Enforcement and observed result |
| --- | --- |
| Operational stage edit | transitions.classify and executor._read, test_stage_only with prepare. No entry or ledger recovery. |
| Pending review edit | Same checks with repair, rework and finalize. No implied approval through worker, executor or CLI. |
| Different transition | transitions.validate_transitions and resume._Retry.current, test_contradictory_retirement, test_review_drift_after_authorization and test_refused_before_accounting. Mismatched decisions, candidate, operation and proof refused. |
| Authorized recovery | resume.run_worker and executor.resume_operational, test_receipt_boundary and test_fresh_reconnects. One eligible continuation at 5/1. |
| Authenticated review | executor.resume_review, test_exact_successor. Implementation, contract and acceptance entered repair, rework and finalize respectively. |
| Interrupted retirement | transitions.issue and executor.advance, test_retirement. Control and nine interruptions retained the original result, 25/10 and one service effect. |
| Incomplete or terminal history | transitions.classify, test_final_outcome and test_contradictory_retirement. No fabricated decision or restart. |
| Missing or changed proof | resume.run_worker and _Retry.current, test_order absent and changed. Full file snapshots identical, active 20/5, zero service calls. |
| Revoked retry | _Retry.refusal, test_order revoked and test_pending_publication. No owner query on stage denial. Neither ledger nor pending publication changed. |
| Uncertain usage | budget.recover and execution_ledger.requires_review, test_order eligible and test_fresh_reconnects. Only budget.json and execution-ledger.json changed. Full 20/5 unknown once. Subsequent waits were byte-stable. |
| Drift after accounting | run_worker and _Retry.publish, test_receipt_boundary. Recovered 5/1 retained on lost permission, changed proof or cancellation. No transition or service. |

## Implementation review

The worker snapshots the stopped checkpoint and serializes the grant privately. Only a detached copy enters the owner callback. Repeatable stage permission surrounds that callback and is queried again after accounting and any resource check. Evidence paths remain confined. The lease, cancellation, result, checkpoint digest, proof and any existing transition are checked before accounting and again under the executor guard before publication. A conflicting record is never replaced.

BudgetLedger.recover retains its lease check and execution_ledger.locked takes the shared guard before the run guard. Only authorized recovery may finish pending accounting here. No host callbacks run under these guards. They are released before executor.resume_operational acquires its guard. Publication there uses local checks and the original grant format. transitions.issue checks proof hashes and links the exact successor. The existing nonterminal path remains available without a new retry decision. No lock inversion or duplicate service effect observed. The worker depends on the trusted host enforcing its lease and supplying authoritative permission answers.

## Integrated restart comparison

uv run pytest -q tests/test_operational_ledger_recovery.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short exited 0 with 126 passed in 125.83s.

Read-only Python comparison of the two test_fresh_reconnects state roots matched across all 17 files after removing heartbeat_utc from status and progress. SHA-256 of the sorted JSON map of relative paths to file hashes was 60914d3b992ecab4a701b7aacef23aef1c56a34b275bc0314c53784dd3fbcec4. Each denied reconnect preserved active bytes. Eligible reconnects retained the full unknown reservation. Delivering the authenticated settlement twice yielded 5/1 once. Each control recorded one permission for v1-step1-prepare and one effect for v1-step2-prepare. Reopening the final cancelled run changed no bytes.

For the ten test_retirement roots all non-progress files matched byte for byte. The result interruption emitted one extra prepare progress observation. Checked its payload against its neighbor before excluding the repeat, sequence numbers and heartbeats. All 16 normalized files then matched with digest 47170866ce7ca004a404d45c33e56faed0022950e58cc61e83113c7bf925a2c0. No duplicated effect. test_restart also retained the expected control stages, effects and charges or the original full ambiguous hold.

## Final gates and acceptance

The candidate remains the uncommitted composite on the baseline HEAD. Using the archived M03 fingerprint method over pending src, tests and docs paths, the 45-path SHA-256 is ab47d39d0d5f1bb441d9207470c3a757e919fb82aac6371235ca029683acc861. For rollback inspection use the recorded 43-path baseline with workers paused. Do not revert subsequent accounting or decisions.

- uv sync --frozen checked 93 packages. uv run pytest -q passed 972 in 880.32s. Both exited 0 offline. One existing PytestCollectionWarning concerns TestResult imported by tests/test_human_review.py.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> loaded unity_coder. POST /assistants/search returned 200 and listed the graph. The probe stopped its own process tree, confirmed listener closure and exited 0.
- pnpm exec openspec validate authorize-before-ledger-recovery --strict and git diff --check exited 0. All 22 frozen hashes matched. Across 15 worktrees HEADs and logical indexes matched. Other worktrees and unrelated pending changes were unchanged. Reversing only the worker substitutions, documentation append and checklist ticks in memory reproduced all three original hashes.

EXE-004 met within the offline correction. Exact retry permission gates accounting and continuation. Uncertainty still requires settlement and no replacement is issued. Existing replacement and final capacity controls remain in force. F1 and H2 met for the worker and tested interruption boundaries through lease contention, durable checkpoint checks, two reconnects and control comparisons. F2 met through separate active, uncertain and confirmed states, duplicate settlement, late receipts, rejection, overrun and conflict coverage. No outstanding Apply gap identified for these scenarios.

These results cover isolated synthetic hosts and local graph discovery only. No live provider, Unity, paid request, release or new standing authorization. Formal OpenSpec Verify and milestone closure remain separate.
