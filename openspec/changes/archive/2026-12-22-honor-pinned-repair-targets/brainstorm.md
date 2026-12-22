# Brainstorm

## Outcome and acceptance criteria

Close the M04 warning in openspec/changes/archive/2026-12-22-scope-worker-context/verify-report.md. An authorized worker must be able to read its entire pinned target and repair only the assigned method. Keep the default excerpt small. Preserve disclosure, budget, frozen tests and blocking verification under HANDOFF.md phases 2–5, docs/runtime-resilience.md and docs/engineering-requirements.md D2, D3 and J3.

## Current evidence and constraints

Reproduced offline using tests/worker_context_probe.py data, a synthetic implementation unit, an allowing policy and a 40000 input allowance. In worker_context.select the unpinned method reserved 2760 estimated units. Adding the exact target digest failed with “Whole source requires authorized component context”. Starting at component failed with “Expansion requires previous package”. Changing pins between steps changes the binding. The existing whole-text test pins a separate rules file.

LocalExecutionServices._code compares every required path with its old text before checking for an already integrated result. A target pin will need a narrowly bounded replay check.

## Alternatives and trade-offs

Dropping the pin loses mandatory evidence. Starting at component bypasses expansion checks and exposes a larger edit interval. Instead, include authorized mandatory text independently and retain the adapter’s method boundaries. The larger request must fit the same allowance.

## Decisions and assumptions

The user requested a corrective proposal in the existing M04 worktree with pending work preserved. Assume the existing trusted per-unit hash policy identifies mandatory text. A pin alone grants no disclosure or write permission.

## Open questions

None affecting scope. Implementation requires a separate Apply request.
