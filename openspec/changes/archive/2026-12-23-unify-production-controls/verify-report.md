# OpenSpec Verify — unify-production-controls

2026-12-23. Inline review of the Superpowers change. All checks passed within the planned offline and human review scope. Ready for archive.

| Dimension | Result |
| --- | --- |
| Completeness | 5/5 artifacts, 19/19 tracked tasks and five added requirements. No unavailable tracking files. |
| Correctness | 5/5 requirements mapped and 12/12 scenarios covered. |
| Coherence | All four design decisions followed. Both clients use the same host, read-only projections, durable command receipts and existing delegated execution. Core stays stack-neutral. |

## Evidence by requirement

Paths below are relative to src/unity_coder/ for implementation and tests/ for tests.

| Requirement and scenarios | Implementation | Verification |
| --- | --- | --- |
| Readiness (2). Both schemas, invalid delegation | core/production_controls.py:53–104 and production_controls.py:21–66 validate identity, pins, route and protected output. | test_control_onboarding.py:10–42 and test_scheduled_execution.py:73 cover optional tools, host, route, root, changed pins and denied execution. |
| Shared operations (2). Switch clients, deny stale or repeated effects | cli.py:64–90 and production_controls.py:137–188 share the Architect handler. Intent is recorded before dispatch. A matching completed receipt suppresses replay. | test_control_interfaces.py:9 and test_production_controls.py:7 cover both directions, matching state, conflicting reuse and outstanding charges. |
| Observation (3). Active lease, unavailable evidence, reconnect at review | core/control_observation.py:13–110 checks ledger projections, checkpoints, waits and heartbeat before returning a consistent view. | test_control_observation.py:7–48 and test_control_interfaces.py:9 cover lease and file preservation, unknown quota, corrupt records, stale progress, memory waits and exact candidate parity. See paired traces in verification.md. |
| Milestone (2). Ordinary plan, one material increase | core/production_controls.py:107–126, core/control_observation.py:106–110 and production_controls.py:69–99,162–176 expose plan, contract and durable scoped question. | test_control_interfaces.py:31 and the owner-accepted DEV-003 replay in verification.md. A scheduled synthetic U1 check completed during the U2 hold. A fresh CLI recovered the same question with all 12 calls available. |
| Intervention (3). Pause and resume, scope or cancellation, candidate-specific authority | production_controls.py:102–145 and core/production_controls.py:53–69 enforce steering, reconciliation and exact scope. Commands cannot confer publication rights. | test_production_controls.py, test_authority_steering.py and the Apply suite's test_authority_review.py:58–96 cover dependent holds, settlement, cancellation, changed candidate and independent transfer authorization. |

## Checks and milestone assessment

- Fresh offline run of `uv run --frozen pytest -q tests/test_control_onboarding.py tests/test_control_observation.py tests/test_production_controls.py tests/test_control_interfaces.py tests/test_authority_steering.py tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short -p no:cacheprovider --basetemp <unique-disposable-directory>` exited 0 with 53 passes in 126.38 seconds.
- Strict change validation passed. The 171-file frozen test manifest matched the digest in verification.md. Apply recorded 1,168 full-suite passes and successful LangGraph discovery of unity_coder. Those two results are carried forward.
- The archived schedule-production-resources review and fresh scheduling tests cover EXE-001, RES-005, TOL-001, TOL-002 and A2. Shared controls cover DEV-001, DEV-002 and A1, A3, A4. The owner accepted DEV-003 on 2026-12-22. All seven M06 capabilities and A1–A4 met their planned criteria. None remain unmet.
- No live provider, live Editor, visual workspace or delivery claim. The decision covers the framework demonstration only.

No critical findings, warnings, suggestions or skipped checks.
