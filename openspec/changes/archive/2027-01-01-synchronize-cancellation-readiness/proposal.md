# Proposal

## Why

M11.3 cannot compare full results while a three-second wait can expire before the test issues cancellation. The dfc81ee failure and controlled Asus reproduction show that real setup time can consume the entire interval.

## What Changes

- Synchronize the three observation tests on actual callback entry. Require both expected green workers before requesting coding cancellation.
- Separate readiness, blocked-callback release and completion bounds from the existing heartbeat observations. Surface early failures and retain diagnostics on hangs.
- Propose one explicitly reviewed successor freeze for the affected module. Preserve the old pins, test IDs, behavioral assertions, real integration boundaries and unrelated deadlines.
- Exercise slow entry, partial arrival, failure and cleanup controls before any renewed qualification.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `framework-test-execution` — specify callback readiness and the single permitted deadline transition across approved freezes. Serial and optimized execution must still share identical inputs.

## Impact

Follow HANDOFF.md, docs/post-m10-readiness-audit.md and docs/framework-test-execution.md. Scope covers tests/test_production_observation_cancel.py, new test-only support and regression cases, the exact inventory pin in scripts/framework_test_inventory.json and scripts/run_framework_tests.py, and test guidance. No new dependency, runtime API, production-controls change or network policy change.

Acceptance requires the original outcomes and focused evidence on Asus and OptiPlex, including delayed readiness and bounded failure. Keep the old diagnostics, full-suite authorization, performance acceptance, section 4 and release qualification separate.
