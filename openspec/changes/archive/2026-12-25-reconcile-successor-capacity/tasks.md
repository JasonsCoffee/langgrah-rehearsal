# Tasks

## 1. Reproduce and freeze

- [x] 1.1 Snapshot worktree files, index, HEAD and private accounting digests. In tests/test_successor_capacity.py reproduce three protected runs, four settled calls per role, 90,290 input and 8,457 output. Confirm one spendable call becomes zero with a fourth protection and a feature-only increase fails.
- [x] 1.2 Add offline scenarios in tests/test_successor_capacity.py for exact approval, stale or revoked authority, mismatched paths, siblings, role exhaustion, token bounds, converted protection, unresolved holds and correct attribution. Verify seven remaining calls and six spendable after reconciliation.
- [x] 1.3 Add tests/test_successor_capacity_restart.py with real process contention, interruption before and after publication, two restarts, conflicting replay, missing mirrors, incompatible readers, old-run resume and offline model sends. Assert exactly one outcome and no unauthorized effects.
- [x] 1.4 Run uv run pytest -q tests/test_successor_capacity.py tests/test_successor_capacity_restart.py. Record meaningful RED failures and freeze hashes for all tests and helpers in openspec/changes/reconcile-successor-capacity/verification.md before implementation. Return fixture or contract defects to planning.

## 2. Reconcile and enforce

- [x] 2.1 Add read-only preview and exact authenticated approval in src/unity_coder/core/budget.py and src/unity_coder/core/execution_ledger.py. Verify denial leaves state byte-identical and recheck all affected leases, limits and histories under guard.
- [x] 2.2 Implement versioned publication and recovery in src/unity_coder/core/execution_ledger.py. Verify predecessor retirement and successor protection become effective together, with old enrollment bindings intact and incompatible writers refused.
- [x] 2.3 Enforce cumulative role caps, final conversion and retirement in src/unity_coder/core/budget.py, src/unity_coder/core/execution_ledger.py and src/unity_coder/core/model_calls.py. Verify stale processes, direct calls, retries and resumed sends cannot bypass the transition.
- [x] 2.4 Expose provenance and balances in src/unity_coder/core/ledger_report.py. Document the approval, operator preflight, recovery and rollback limits in docs/production-rehearsal.md. Reproduce the documented totals with the offline fixture.
- [x] 2.5 Repeat 1.4 for GREEN and run uv run pytest -q tests/test_ledger_grants.py tests/test_ledger_admission.py tests/test_ledger_reporting.py tests/test_ledger_restart.py tests/test_ledger_binding.py. Refactor only owned implementation files, rerun both selections and verify frozen hashes.

## 3. Review and verify

- [x] 3.1 Review all seven scenarios in openspec/changes/reconcile-successor-capacity/specs/execution-ledger/spec.md against observed results, then review code quality, race handling and compatibility. Record findings, corrections and reruns in openspec/changes/reconcile-successor-capacity/verification.md.
- [x] 3.2 Run uv run pytest -q, uv run langgraph dev --allow-blocking, pnpm exec openspec validate reconcile-successor-capacity --strict and git diff --check. Confirm graph discovery, preserved worktrees and unchanged live accounting. Record commands, results, evidence limits and outstanding live steps in openspec/changes/reconcile-successor-capacity/verification.md.

## Workflow follow-up

- Verify, sync and archive separately when authorized. Before resuming M10 task 4.5, review the exact live preview and obtain authority for the transition. Revalidate host, provider policies and source pins before spending.
