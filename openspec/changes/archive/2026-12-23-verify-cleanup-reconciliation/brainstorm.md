# Brainstorm

## Outcome and acceptance criteria

Close M08 retention warning W1 with offline proof of lasting cleanup decisions. Q10 and KNW-006 in docs/framework-capabilities.md govern protection. Follow docs/production-retention.md and the isolation and authority boundaries of F6 and G4 in docs/engineering-requirements.md. After a restart, count only confirmed removals and keep unexplained losses on hold.

## Current evidence and constraints

The archived integrate-production-retention Verify report identified a coverage gap. In tests/test_retention_cleanup.py, test_retention_partial_cleanup ends after proving the pending plan blocks execution. The separate Verify probe substituted the guard and save. It could pass even if Store.reconcile never persisted its receipt. No runtime failure has been established.

## Alternatives and trade-offs

A mock can check arithmetic cheaply but misses disk writes. A second live Pip cleanup risks evidence and offers little control over interruption. A synthetic two-file test with real storage and a controlled interruption exercises the production path deterministically.

## Decisions and assumptions

The owner requested a corrective proposal and preservation of pending work. Assume a new test module keeps the original frozen tests intact. Cover both an intact survivor and unexplained disappearance. Limit effects to disposable test roots.

## Open questions

None for planning. A demonstrated production defect would require a separate scope decision.
