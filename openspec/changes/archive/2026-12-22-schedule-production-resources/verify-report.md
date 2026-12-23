# OpenSpec Verify — schedule-production-resources

2026-12-22. Ready for sync and archive. No critical findings, warnings, suggestions or skipped checks within the planned offline scope.

| Dimension | Result |
| --- | --- |
| Completeness | All five Superpowers artifacts, 17/17 tasks and five added requirements accounted for |
| Correctness | 5/5 requirements implemented and 12/12 scenarios covered |
| Coherence | Host observations drive deterministic selection. The existing stage driver retains blocking verification, durable effects, authorization and recovery. No model schedules work. |

## Evidence

The Apply worktree inventory matched at Verify entry. The 165-file freeze matched the approved refreeze. Fresh strict change validation and git diff --check passed. The following command passed 74 checks in 77.26 seconds.

```text
uv run pytest -q tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short tests/test_delegated_apply.py tests/test_resume_resources.py tests/test_executor_graph.py tests/test_production_planning.py
```

The unchanged Apply candidate also passed 1,151 offline tests and LangGraph discovery. See verification.md for the freeze history, commands, full-suite evidence and measurement limits.

## Requirement and scenario review

Implementation paths below are relative to src/unity_coder/. Test names refer to tests/.

| Requirement and location | Scenario evidence |
| --- | --- |
| Discover operation readiness — core/tool_sessions.py lines 15–30 and core/production_scheduling.py lines 62–81, 110–114 | test_discovery_is_operation_scoped distinguishes absent tools and incompatible versions. In fresh replay, removing the verify command after reservation blocked invocation. Independent code remained eligible. |
| Schedule eligible work deterministically — core/production_scheduling.py lines 24–38, 83–100 and core/local_executor.py lines 1170–1203 | test_scheduled_apply exercises overlapping workers in disposable Git worktrees. Two fresh compiled-plan replays each observed B and C occupying two slots, a single verifier and G admitted only after both passes. test_integrator_requires_exact_passes rejects missing and stale inputs. test_rank_and_replay and reversed input probes held C for an owner decision and favored B over A with one slot. |
| Reserve shared capacity before dispatch — core/resource_admission.py lines 69–117 and core/production_scheduling.py lines 102–135 | test_headroom_resume_and_interactivity queues one heavy operation and meets the simulated response limit. test_recheck_quota_and_authority_before_invocation and test_scheduled_apply cover quota and memory drops. A fresh replay admitted a zero-quota tool while a prior claim was outstanding. test_one_winner_and_crash covers contention, interrupted claims and stale release. |
| Protect project sessions — core/tool_sessions.py lines 35–51 and core/production_scheduling.py lines 40–49, 117–135 | test_protected_session preserves human, shared and unknown sessions. test_project_lock_and_cancel, test_managed_identity_requires_action_grant and test_uncertain_timeout_keeps_lock distinguish confirmed release, process identity changes and uncertain timeouts. |
| Enforce delegated scheduling boundaries — delegated_apply.py lines 174–245, core/executor.py lines 174–221 and core/resume.py lines 160–195 | test_denied_preflight and test_scheduled_apply exercise invalid entry and authorized reconnect in spec-driven and superpowers. Read-only observations preserved the pending operation. Both resumed to human review after a full-suite request and matching verified result. |

## Milestone boundary

EXE-001, TOL-001, TOL-002, RES-005 and A2 meet their offline criteria for this change. The fixture measures simulated capacity and session behavior. Live provider quota, hardware latency and Editor behavior remain unverified. The remaining M06 shared-control work and end-to-end acceptance belong to unify-production-controls.
