# Brainstorm

## Outcome and acceptance criteria

Unblock the accounting prerequisite for M10 task 4.5 under docs/production-rehearsal.md, docs/engineering-requirements.md J2 and J4, and docs/decisions.md. Demonstrate a safe handoff offline with one protected final review, enforceable role limits and no repeated dispatch.

## Current evidence and constraints

The parent verification report reproduces the stop. Eight settled calls plus three unused final reservations leave one spendable call under a shared ceiling of twelve. Protecting the successor consumes the last slot. BudgetLedger.protect_final pins each run independently. execution_ledger.balances sums them. The existing feature amendment cannot exceed its ceiling or parent allocations. Even retiring all three would leave only four calls for five required operations.

## Alternatives and trade-offs

A new ledger loses shared enforcement. Raising only the call limit leaves multiple review obligations and old dispatch paths open. Choose one auditable transition covering both call authority and review ownership. Retain historical reservations as records.

## Decisions and assumptions

The owner approved eight coder and seven Judge calls in aggregate and requested a proposal. Assume the replacement exclusively supersedes three dormant runs for one feature. The host must prove this and authenticate the exact transition before mutation. No permission to spend, migrate live state or accept work follows from planning.

## Open questions

None for planning. Ambiguous ownership, open requests or missing evidence block live reconciliation.
