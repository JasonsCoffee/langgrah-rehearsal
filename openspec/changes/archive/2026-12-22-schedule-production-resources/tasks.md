# Tasks

## 1. Establish evidence and freeze tests

- [x] 1.1 Record HEAD, index, pending hashes and the four-module baseline in the isolated milestone checkout. Run `uv run pytest -q tests/test_resume_resources.py tests/test_production_planning.py tests/test_executor_graph.py tests/test_delegated_apply.py --tb=short` and confirm the 41 existing checks still pass.
- [x] 1.2 Add tests/scheduling_fixture.py with a pinned synthetic graph, two isolated workers, a dependent integrator, one exclusive verifier, a recorded provider, fake clock and two host instances sharing a private capacity registry. Pin numeric headroom, resource units and an interactive response threshold.
- [x] 1.3 In tests/test_production_scheduling.py cover deterministic priority and replay, missing authority, changed ownership, stale lease, failed or stale inputs, independent progress and a held product decision. Require zero routine model calls.
- [x] 1.4 In tests/test_resource_admission.py cover every configured dimension, queue limits, protected capacity, concurrent import and render, elapsed interactive response, quota loss, mid-run memory pressure and resumption. Race two runs for one slot and interrupt before receipt. Assert no double claim, charge or dispatch.
- [x] 1.5 In tests/test_tool_sessions.py exercise missing and downgraded tools, command, permission and mode changes, all four ownership classes, changed process identity, contention, timeout and cancellation. Compare session, revision, project locks and dirty user file hashes before and after.
- [x] 1.6 In tests/test_scheduled_execution.py drive the production stage path through both delegated schemas. Record overlap using barriers, exclusive verification and integration only after both passes. Cover reconnect, stale pins, changed route and absent host with no target writes, model calls or fallback on denial.
- [x] 1.7 Run `uv run pytest -q tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short`. Observe RED for missing behavior after removing setup errors. Record the failure reasons and hash all tests and fixtures under tests/ before production edits. Return test or contract defects to planning.

## 2. Implement behind existing gates

- [x] 2.1 After freeze define typed capability and session observations in src/unity_coder/core/tool_sessions.py at the src/unity_coder/core/adapters.py boundary. Implement readiness, scoped exclusions and exact managed action checks. Keep tool commands outside core. Run `uv run pytest -q tests/test_tool_sessions.py` to GREEN.
- [x] 2.2 Implement deterministic eligibility, ranking and wait reasons in src/unity_coder/core/production_scheduling.py using the admitted plan and existing TDD and authority checks. Run `uv run pytest -q tests/test_production_scheduling.py` to GREEN.
- [x] 2.3 Implement shared capacity checks and recoverable exclusive claims in src/unity_coder/core/resource_admission.py using existing storage guards, route checks and accounting boundaries. Run `uv run pytest -q tests/test_resource_admission.py` to GREEN.
- [x] 2.4 Connect the decisions to src/unity_coder/core/local_executor.py and src/unity_coder/core/executor.py before worker submission and blocking verification. Protect shared groups and isolate worktrees. Persist waiting evidence without advancing defect or contract counters.
- [x] 2.5 Recheck the same gates on entry and reconnect in src/unity_coder/delegated_apply.py and src/unity_coder/core/resume.py. Require current host, plan, route and session identity. Run `uv run pytest -q tests/test_scheduled_execution.py tests/test_delegated_apply.py tests/test_resume_resources.py` to GREEN.
- [x] 2.6 Repeat the four new modules from 1.7 to GREEN. Refactor only within owned production files and rerun. Reconcile frozen hashes and observed grants, usage, calls and operation receipts.

## 3. Review and verify

- [x] 3.1 Review all twelve scenarios against EXE-001, TOL-001, TOL-002, RES-005 and A2. Compare normalized replay traces and record the scheduling evidence for A1, A3, A4, F6, H2, H3 and J2. Keep full shared controls acceptance pending.
- [x] 3.2 Review code quality separately for lock ordering, freshness, duplicate effects, resource leaks, adapter boundaries and backward compatibility. Resolve findings and rerun affected tests.
- [x] 3.3 Run `uv sync --frozen`, `uv run pytest -q` and `uv run langgraph dev --allow-blocking` offline. Confirm zero failures and unity_coder discovery. Stop only the verification listener. Run `pnpm exec openspec validate schedule-production-resources --strict` and `git diff --check`.
- [x] 3.4 Write openspec/changes/schedule-production-resources/verification.md with exact results, freeze evidence, concurrency peaks, decision traces, session preservation, measured fixture limits and unmet criteria. Separate simulated and live evidence. Compare prior worktree hashes. Leave unify-production-controls and milestone closure for subsequent work.
