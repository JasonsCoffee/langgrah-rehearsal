
# M03 archive validation evidence

## Baseline

At 127afdf6934f40d5b81981029e439fa24fda2357 on codex/reconcile-execution-ledger, captured git worktree list --porcelain, git rev-parse HEAD, git ls-files -s and git status --porcelain -uall with private file hashes across 15 worktrees. The pending 45-path SHA-256 ab47d39d0d5f1bb441d9207470c3a757e919fb82aac6371235ca029683acc861 and 22 test pins match the archived authorize-before-ledger-recovery composite. This uncommitted composite is the rollback reference. Pause affected workers and inspect a copy, retaining later charges and decisions.

uv sync --frozen checked 93 packages. uv run pytest -q tests/test_operational_ledger_recovery.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py --tb=short passed 62 in 39.63s. Both exited 0 offline.

## Regression freeze

uv run pytest -q tests/test_archive_before_recovery.py --tb=short collected 22 and exited 1 before production edits. 18 failed and 4 passed in 10.60s. The initial conflict changed budget.json and execution-ledger.json with active exposure. With clear accounting it wrote the checkpoint, reconciled proof and transition. Six inspection cases returned current. Pending accounting completed. Four direct or review cases did not raise and two CLI cases missed archive guidance. Two callback conflicts reached recovery and one after accounting missed the archive reason. Matching controls and both reconnect cases passed.

Frozen before implementation. All earlier 22 pins remain unchanged, including the reused child worker.

```
tests/test_archive_before_recovery.py 7355c5ab9b24f7ca398c4f55c1ebd594e12853aab07d34347f7aa230c1deb3d0
```

## Shared validation

uv run pytest -q tests/test_archive_before_recovery.py tests/test_resume_transitions.py --tb=short exited 1 with 44 passes and 7 remaining failures in 19.55s. Initial W3 ledger and transition failures resolved, including pending publication. Direct and review callbacks still reached issuance because their state was read before the callback. CLI entry and three drift probes needed archive-specific handling. The next change rechecks under the executor guard and preserves the conflict signal through worker and CLI paths.

## Focused checks and inline specification review

uv run pytest -q tests/test_archive_before_recovery.py tests/test_operational_ledger_recovery.py tests/test_resume_transition_recovery.py --tb=short passed 55 in 37.74s and again in 45.24s after implementation-only refactoring. Both exited 0. All 23 test pins matched. The four outcomes below match docs/runtime-resilience.md. The unchanged W1 and W2 controls plus the new W3 fixtures exercise the following scenarios. Source names refer to src/unity_coder/core unless stated otherwise.

| Scenario | Implementation and observed evidence |
| --- | --- |
| Operational stage edit | transitions.classify and executor._read. test_stage_only refused prepare without the decision. |
| Pending review edit | Same gate and test refused repair, rework and finalize through worker, executor and CLI. |
| Different transition | transitions.validate_transitions and _decision. test_contradictory_retirement and test_review_drift_after_authorization rejected mismatches. test_prior_archive covers the earlier W3 window. |
| Authorized operational recovery | resume.run_worker and executor.resume_operational. test_receipt_boundary retained 5/1 and entered once on valid evidence. |
| Authenticated review | executor.resume_review. test_exact_successor selected only the appropriate repair, rework or finalize stage. |
| Crash during retirement | executor._retire and transitions.issue. test_retirement matched the control across the archive, removal, marker, pending and result interruption cases. |
| Incomplete history or final outcome | transitions.classify. test_final_outcome and test_contradictory_retirement prevented fabricated restarts. |
| Missing or invalid proof | resume._Retry.current and run_worker. test_order preserved active 20/5 and stopped before accounting. |
| Denied permission | _Retry.refusal. test_order revoked and test_pending_publication preserved all bytes. |
| Uncertain usage | budget.recover and the review gate. test_fresh_reconnects retained 20/5 unknown, then settled 5/1 once. |
| Later authority or evidence drift | _Retry.publish and run_worker. test_receipt_boundary blocked the successor and preserved recovered usage. |
| Conflicting archive before accounting | transitions._archive_present. test_prior_archive retained active 20/5, unchanged files and zero consent or service calls. test_pending_ledger left interrupted publication alone. test_bad_archive and test_versioned_lookup rejected invalid content and isolated cycle paths. |
| Conflicting archive with clear accounting | executor._read, resume_local in src/unity_coder/cli.py. test_prior_archive kept 0/0 and original bytes. test_entry refused direct and review paths. |
| First retirement and exact reuse | transitions.validate_transitions and executor retirement. test_prior_archive changed only the ledgers to unknown 20/5 on uncertainty, or ran prepare once with clear usage. test_reconnect preserved formatted archive bytes across two more launches. |
| Archive changes during recovery | executor._recheck_stop and resume.run_worker. test_entry and test_drift preserved external changes, prevented proof and transition writes, retained 20/5 before recovery or confirmed 5/1 afterwards. |

No unmet scenario identified in this review.

## Inline code quality review

Shared validation reads the confined path for this run, version and step. It rejects ambiguous JSON keys, malformed files and type differences while allowing formatting changes. First retirement permits absence. A retired step still needs its archive. The refactor extracted one callback recheck for direct and review entry, kept the active receipt check and distinguished a missing file from a failed read.

The lease and executor guard remain in place around transition issuance. Worker checks run before budget.recover and after its return. execution_ledger.locked still acquires the shared guard before the budget guard. No host callback or archive read was introduced under those ledger guards. The owner predicate remains single-use per attempt. No new dependency or policy change. The host must still enforce exclusive ownership. Checks cannot prevent arbitrary external writes between reads.

## Integrated evidence

- uv run pytest -q tests/test_archive_before_recovery.py tests/test_operational_ledger_recovery.py tests/test_resume_transitions.py tests/test_resume_transition_recovery.py tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py tests/test_ledger_binding.py --tb=short exited 0 with 148 passed in 128.85s.
- uv run pytest -q tests/test_ledger_admission.py tests/test_ledger_binding.py tests/test_ledger_grants.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_settlement.py exited 0 with 40 passed in 16.33s.
- Replayed the archived four-case probe via offline uv run python - with exit 0. Both conflicts returned an archive reconciliation wait at the original ended checkpoint, with no permission calls, service calls or changed bytes. The active case kept 20/5 active. The clear case kept 0/0. The matching cases produced a 20/5 unknown hold and a single prepare effect respectively.

Compared the complete integrated fixture roots after child exit, hashing sorted JSON maps of relative paths to content hashes. Excluded heartbeat timestamps. For W3 normalized only the deliberate archive formatting difference as well. Both controls produced the same 17-file digest ee61d73d5a2c7e193fdd4432c063c4da73be6fb1914424d9670eb249131deb03. Each additional reconnect separately preserved all bytes. W2 reproduced 60914d3b992ecab4a701b7aacef23aef1c56a34b275bc0314c53784dd3fbcec4. The first comparison while tests were running had only four W1 roots. Repeated after completion with all ten. Following the previous W1 normalization of progress sequences and the verified duplicate prepare observation during result interruption, all ten matched 47170866ce7ca004a404d45c33e56faed0022950e58cc61e83113c7bf925a2c0.

## Final offline gates

The candidate is the uncommitted M03 composite at the baseline HEAD. The 46-path manifest is c35050c996f40b74b70ba9cbc12e557dbe5106c9f05d102ac3b1e4ce7048cb3a before and after the full suite. Compute SHA-256 over sorted unique paths from git ls-files --modified --others --exclude-standard -- src tests docs. Each UTF-8 row contains lowercase SHA-256 of file bytes, two spaces, the Git path and LF.

- uv sync --frozen exited 0 with 93 packages checked. uv run pytest -q exited 0 with 994 passed in 877.32s. One existing PytestCollectionWarning concerns the TestResult dataclass imported in tests/test_human_review.py.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> loaded unity_coder. The local POST /assistants/search returned 200 with that graph. Probe exited 0 after closing its own process tree and checking listener closure.
- pnpm exec openspec validate validate-archive-before-recovery --strict and git diff --check exited 0. All 23 frozen hashes matched. Across 15 worktrees HEADs, logical indexes and unrelated pending edits matched the baseline. In-memory reversal of this change to the four Python files, guidance and task checks restored their original hashes.

## M03 acceptance

EXE-002 and F1 met for stopped results and durable effects. The shared guard rejects conflicts before writes. EXE-004 and F2 met for explicit retry authority, unchanged initial exposure, retained known charges and uncertain holds. EXE-005 and H2 met through independent reconnects, lease exclusion, crash controls and matching traces. The W3 probe now passes alongside W1 and W2.

The integrated tests retained EXE-003 repair routing, F6 owned recovery, RES-002 subscription routing, F3 final review protection and fallback denial. RES-001/004 and F4/F5 retained replay-safe extensions, forecasts, the 46 percent allowance example and unavailable provider quota. RES-006 and J2 retained attribution including late receipts and rejected usage. D-33 remains gated to simulation. Production resumption never grants renewal.

No outstanding Apply gap identified within the offline M03 scope. Inline self-review only. There was no live model, editor, paid dispatch, merge or release. Formal OpenSpec Verify, synchronization, archive and milestone closure are separate.
