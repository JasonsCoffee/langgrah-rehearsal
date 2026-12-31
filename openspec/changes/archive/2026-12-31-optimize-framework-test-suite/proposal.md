# Proposal

## Why

The M11.3 Asus suite took over 42 minutes, while OptiPlex reached its 90-minute supervisor limit without finishing. Faster complete runs would make regressions easier to investigate while retaining the evidence required by docs/post-m10-readiness-audit.md.

## What Changes

- Provide one reproducible full-suite command for a provisioned Asus host with an end-to-end budget of at most 20 minutes on each of two consecutive runs.
- Profile real costs. Reduce redundant setup and schedule only demonstrably independent work concurrently. Preserve serial execution as the reference and fallback.
- Check every original and newly collected test against an independent inventory and record failures immediately. Keep the existing quick selection separate.
- Preserve the M11.3 candidate and prior observations. Report performance independently of qualification.

## Capabilities

### New Capabilities

- `framework-test-execution` — Complete offline regression execution with measured timing, case-level equivalence and safe isolation.

### Modified Capabilities

None. Existing framework compatibility, release baseline and delegated TDD requirements remain unchanged.

## Impact

Scope covers development tooling in scripts/, new frozen regression tests in tests/ and operating guidance in QUICKSTART.md and docs/. Use the existing Python and pytest environment. No runtime API, product scheduling, project data, dependency or authority change. A new source candidate requires separate pinning and qualification.
