# Design

## Context

See proposal.md and the framework-test-execution delta. The fixture in tests/test_local_executor.py supplies two real unit worktrees, a fake worker with a two-party barrier and an offline verifier. The executor creates both worktrees before dispatch. The wrapper in tests/test_production_observation_cancel.py signals on first entry, before the fake worker reaches its barrier. A second worker can still encounter the executor cancellation check. Heartbeat and verification have a single verifier each.

## Goals / Non-Goals

**Goals:** Prove the targeted work is in flight, preserve interruption and evidence assertions, and distinguish readiness failure from slow completion on both hosts.

**Non-Goals:** No changes to src/, shared fixture behavior, graph routing, runtime contracts, blocking verification, adapters, ownership, authority, budgets, admission, worker scheduling or real Git. No new dependencies, external services, engine or delivery. Keep planning records and private observations outside runtime contract storage.

## Decisions

### Observe the exact participants

Use a test-only condition with synchronized arrival, release and exit records. Derive the expected pair from the fixture contract and verify two distinct implementation IDs in green. Require both callbacks parked before one cancellation request. Reject repeats, wrong stages and foreign IDs. A count alone can accept a duplicate. Do not use progress timestamps, guards or sleeps to infer readiness. Keep the original two-party worker barrier after release.

Use one verifier arrival for each verifier test. Preserve the existing prepare boundary in the heartbeat case and the full graph in both cancellation cases. Record the cancellation request before releasing in finally. Confirm successful joins, both green calls and the original HEAD and outcome checks. Preserve verifier evidence and zero coding. Keep the three-second heartbeat observation, sequence, stage, revision, attempts and post-completion stability checks intact.

### Separate liveness from behavior

Proposed bounds for review are 30 seconds from submission to readiness, 45 seconds maximum parked time per callback and 30 seconds from release to completion. Use absolute monotonic deadlines. The parked time allows the first arrival to wait through readiness and observation. Do not extend clocks on wakeups or progress. Six seconds to the first observed guard is evidence for headroom, not a production latency target. Keep all unrelated bounds, including the shared worker barrier, unchanged.

Notify waiters on callback failure or future completion. Report a raised exception immediately when available. Treat early normal return as failure. Always signal release on error. Preserve the primary traceback and append cleanup failures, phase, expected and arrived identities and elapsed times without private paths. Do not silently continue on timeout.

A timed future cannot bound a blocking executor context exit. Use an owned, supervised test process for the affected scenarios with a proposed 120-second outer deadline per case, covering cleanup. Keep fixture creation and execution together inside the controlled boundary, with one pytest result per original ID. Avoid recursive collection. Persist diagnostic output before terminating only the owned process tree on timeout. Exercise the hang path with short injected test bounds. A thread alone cannot guarantee containment. Apply the same protection to ordinary and optimized runs.

### Review the new freeze explicitly

The only proposed exception to original deadline preservation concerns synchronization in this module. Record the original file and module-ID digests from scripts/framework_test_inventory.json and the MANIFEST digest from scripts/run_framework_tests.py. Obtain owner approval before editing the frozen fixture. Freeze independent acceptance tests in a separate module first. Keep test coordination support test-owned and pin its bytes. Compare the reviewed diff and preserve every existing module ID digest and unrelated file pin. Recompute the canonical manifest digest using the runner's existing algorithm. Reject stale files or unapproved drift without fallback. Do not regenerate expectations automatically from a failing checkout.

## Risks / Trade-offs

- Process startup and paths on Windows → retain short isolated roots, real Git and exclusive scheduling. Verify no orphan processes or shared test outputs.
- A failed readiness attempt may finish synthetic work during release → retain the failure and its original logs. Do not count it as cancellation.
- New helper coverage could escape collection → check all 1,873 existing IDs plus additional cases and inspect both runner paths without starting a full run.
- Historical evidence has different pins → preserve dfc81ee, RETURN-6 and RETURN-7. The new freeze requires fresh qualification authority.

## Migration Plan

After approval, prove failure with delayed startup, then review and freeze the correction. Require focused results for identical reviewed bytes on both hosts before closing the correction. Retire a failed successor by returning to the previous test and manifest pair together in isolation. Preserve all failures. A new candidate, full runs and qualification require separate decisions.
