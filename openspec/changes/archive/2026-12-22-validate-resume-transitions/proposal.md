# Proposal

## Why

M03 verification found that changing one checkpoint field can restart an operationally stopped run or enter repair before a human decides. The worker needs durable proof of permission to leave the exact stop, including when a crash interrupts retirement of its result.

## What Changes

- Reject unsupported transitions before any service call, accounting recovery or change to run evidence. Explain the required reconciliation to the host.
- Require matching operational authorization or an authenticated human decision for the particular candidate and successor. Preserve terminal and pending outcomes.
- Recover valid interrupted retirements without repeating effects, charges or decisions. Preserve readable history and explicitly stop on insufficient proof.
- Freeze both W1 reproductions and positive crash controls before implementation. Compare two fresh-process reconnects to an uninterrupted control.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `execution-lifecycle` — Define the evidence needed to leave a stopped checkpoint and the permitted recovery states during retirement.

## Impact

HANDOFF.md phase 5 and docs/implementation-roadmap.md M03 govern this correction. Follow docs/runtime-resilience.md, docs/storage-compatibility.md, docs/framework-capabilities.md EXE-002/004/005 and docs/engineering-requirements.md F1/H2. Review src/unity_coder/core/resume.py, core/executor.py and the CLI and delegated entry points under src/unity_coder. Preserve previous M03 accounting and frozen fixtures.

Acceptance requires zero work and unchanged records in denied cases, exactly one authorized effect across valid reconnects and passing offline milestone gates. No new dependencies, live dispatch, automatic acceptance, budget change or game work.
