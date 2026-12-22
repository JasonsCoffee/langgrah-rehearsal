# Brainstorm

## Outcome and acceptance criteria

M03 starts with the accounting part of HANDOFF.md phase 5 and the recovery boundaries in docs/loop-control.md. Follow docs/implementation-roadmap.md, docs/framework-capabilities.md and docs/engineering-requirements.md. Two hosts looking at the same evidence must agree on affordable work, unknown exposure and what a late receipt changes. One operation consumes capacity once even across a crash or successor.

## Current evidence and constraints

At 127afdf the isolated baseline passed 59 selected budget, governor, recovery, cycle, review and effect tests. An offline BudgetLedger probe allocated 500,000 input, settled 180,000 and left 40,000 and 50,000 reserved. totals() reported 270,000 input. Both outstanding records had exactly reserved, unit and version fields. The ledger alone cannot tell which worker is active and which result is unknown.

core/budget.py guards one run and protects final review. core/model_calls.py records separate request receipts and charges known failures. core/coder_extension.py reads a single extension record. Run-local guards alone cannot arbitrate the last shared capacity across runs. The uncommitted recovery experiments in other worktrees are outside this baseline.

## Alternatives and trade-offs

A reporting-only join would explain totals after the fact but allow overlapping admissions. Independent counters per level could diverge after a crash. Use one serialized admission boundary per shared allocation hierarchy, immutable transition identities and rebuildable projections. This adds coordination and requires short critical sections.

## Decisions and assumptions

The owner selected 127afdf, an isolated worktree and planning only. The proposed division assigns ledger accounting and evidence to this change and operational resumption to resume-authorized-work. Keep D-29 through D-32 binding. Demonstrate conditional successor renewal in an isolated policy fixture. Pending D-33 grants no production authority.

## Open questions

No blocker to planning. Production renewal requires a separately reviewed superseding decision. Until then the active policy must refuse it.
