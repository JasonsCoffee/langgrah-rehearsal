# Brainstorm

## Outcome and acceptance criteria

M10 task 5.1, J3 and J4 require comparable measurements. Under HANDOFF.md, docs/implementation-roadmap.md, docs/engineering-requirements.md and docs/production-rehearsal.md, an unchanged pinned offline repair should remain eligible. A cheaper but inconsistent result must fail before an owner decision.

## Current evidence and constraints

The W2 control used deep copies of measurement a2b98a42. Six variants reached a simulated positive decision. They changed both result or original pins, units, scoped counts, spread or response evidence. Changing one result alone failed. The generation probe checks the exact output. The later check in scripts/production_rehearsal.py compares pairs to each other and checks relative reductions. It cannot establish that both sides still match the pinned workload.

Three existing synthetic assessment suites supply placeholder originals and results and omit the repair envelope fields. Strict validation will expose that setup conflict. Preserve all existing frozen inputs during planning.

## Alternatives and trade-offs

Hashing the supplied report only records a substitution. Replaying the full workflow on every read adds cost. Prefer a reviewed independent reference for the deterministic repair and compare fresh local replay against it. Keep the five compatibility cases separate.

## Decisions and assumptions

The owner authorized this proposal. No fixture changes or implementation were authorized. Assume the deterministic workload remains reproducible under its pinned interpreter and counting rules. A changed reference requires an explicit review.

## Open questions

No unresolved design choice. Before Apply changes any frozen setup, obtain a separate decision for the three synthetic fixtures and preserve their existing assertions.
