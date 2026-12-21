# Brainstorm

## Outcome and acceptance criteria

Close the M02 scenario 13 warning under docs/implementation-roadmap.md, docs/loop-control.md and decisions D-13 and D-23. After either review detects regression, observe safe owned bytes before a retry or contract referral. Preserve frozen tests, unrelated work, usage and review history across restart.

## Current evidence and constraints

The archived preserve-repair-evidence verification isolated a final review with one issue followed by two on the same verified input. The policy returned restore_retry, the effect spy saw zero applications and the executor returned code. That probe established the missing call. It did not exercise revised candidates. In src/unity_coder/core/local_executor.py the mechanical path consumes restore actions. Both _final_review and the authenticated repair/rework path inspect classification alone. Human behavior is inferred from inspection and needs a failing executor test. The current snapshots slot is overwritten during refactor. A no-change refactor can leave it pointing at the regressing implementation.

## Alternatives and trade-offs

Repeating the mechanical handler verbatim risks restoring the wrong revision. Resetting a checkout would lose peer work. Pin the reviewed baseline for each repair and reuse the guarded durable apply path. This costs private snapshot references and makes replay auditable.

## Decisions and assumptions

The owner requested a corrective proposal covering both handlers with all pending changes preserved. The proposed baseline is the affected unit immediately before its reviewed repair started. The existing Green snapshot still governs mechanical refactor failure. No policy change or implementation approval is assumed.

## Open questions

None for planning. Unprovable snapshot identity must stop execution for reconciliation.
