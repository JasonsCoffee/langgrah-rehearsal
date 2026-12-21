# Brainstorm

## Outcome and acceptance criteria

Finish M01 under docs/implementation-roadmap.md, docs/framework-capabilities.md and docs/engineering-requirements.md. Measure a frozen reference before optimization, then demonstrate repeatable offline behavior, storage compatibility, accounting continuity and two independent candidate checkouts. Require the preserve-framework-baseline handoff before Apply.

## Current evidence and constraints

src/unity_coder/core/adapters.py delegates path rules to StackAdapter. tests/test_cycle_transition.py exercises usage history and tests/test_production_effect_recovery.py covers crash windows. Neither establishes portability across every persisted format. langgraph.json names unity_coder. The pending recovery checkout cannot stand in for a clean baseline.

## Alternatives and trade-offs

Running only existing tests is inexpensive but misses replay and migration evidence. Live production runs consume quota and vary with external state. Choose pinned synthetic replay plus isolated migration drills. Label unsupported capabilities and simulated counts explicitly.

## Decisions and assumptions

The user approved M01 planning and requires preservation of uncommitted work. Assume no live requests, production migration, policy activation or promotion. The exact reference and candidate depend on reviewed preservation evidence and separate authorization for any new commit.

## Open questions

None for planning. Missing evidence blocks the relevant gate during execution.
