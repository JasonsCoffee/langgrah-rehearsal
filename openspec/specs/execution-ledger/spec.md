# execution-ledger Specification

## Purpose

Provide reproducible spending decisions and traceable balances for concurrent game production work across runs and contract revisions.

## Requirements

### Requirement: Admit work against shared capacity
The framework SHALL check all applicable provider, project, milestone, feature, contract, unit and request limits together before paid dispatch. It MUST protect mandatory final review calls and token capacity and bind each admission to an authorized request identity. Every new shared reservation MUST persist a nonblank binding that the trusted host can recover for authenticated settlement. A binding alone MUST confer no authority.

#### Scenario: Last shared capacity
- **WHEN** two processes in separate runs compete for the last affordable shared allocation
- **THEN** only one reservation succeeds and the losing operation consumes no capacity or provider call at any level

#### Scenario: Downstream protection
- **WHEN** a competing request would breach a call or token ceiling or leave insufficient capacity for the mandatory final Judge
- **THEN** the request stops before dispatch and a qualifying final request converts its protection exactly once

#### Scenario: Replay or identity conflict
- **WHEN** a previously admitted operation is submitted again
- **THEN** an exact replay returns its recorded state without another debit or send and changed scope, backend, input or allocation under that identity is rejected

#### Scenario: Direct reservation survives interruption
- **WHEN** a direct shared caller omits the binding or supplies the empty default and the host crashes after reserving 20 input and 5 output
- **THEN** two leased restarts expose the same operation-specific binding and retain the full hold without dispatch
- **AND** after a revision, duplicate authorized evidence for 5 input and 1 output replaces the original hold exactly once

#### Scenario: Explicit request identity
- **WHEN** a direct host supplies a valid binding or the model gateway supplies a request digest
- **THEN** the original value is preserved exactly and a changed binding cannot replay or settle the operation

#### Scenario: Invalid binding
- **WHEN** a shared caller supplies whitespace alone or a non-string binding
- **THEN** admission fails before any debit, dispatch or conversion of protected review capacity

#### Scenario: Historical unresolved reservation
- **WHEN** the host encounters a prior shared hold with no usable binding
- **THEN** the host reports the missing evidence, retains the hold for review and refuses to invent a binding, release capacity or dispatch a replacement

### Requirement: Reconcile usage from attributable evidence
The framework SHALL distinguish proven non-dispatch, active reservations, unresolved outcomes and confirmed usage. It MUST retain the full uncertain reservation until trustworthy evidence settles it, preserve the original attribution and enforce current explicit owner reconciliation for unknown paid outcomes.

#### Scenario: Failed or unused request
- **WHEN** dispatch is proven absent or a receipt establishes usage for rejected, unusable or oversized output
- **THEN** proven non-dispatch releases its hold and confirmed consumption is charged in full, including overruns that block further unaffordable work

#### Scenario: Interrupted dispatch
- **WHEN** the host loses a result after reservation and cannot establish non-dispatch
- **THEN** restart retains full exposure and reports waiting, without automatic replacement, fallback, overage, renewal or a new unit defect

#### Scenario: Late receipt crosses a revision
- **WHEN** a matching late receipt arrives after a successor transition and is delivered twice
- **THEN** the original hold becomes actual usage once, all applicable totals reconcile and neither the successor nor the original unit lineage is charged twice

#### Scenario: Conflicting evidence
- **WHEN** a receipt conflicts with a previous settlement or cannot be bound to the original request
- **THEN** reconciliation stops for review, preserves the prior accounting and rejects further affected dispatch until resolved

### Requirement: Separate extensions from renewal
The framework SHALL apply authenticated grants once within their approved scope and retain cumulative consumption, holds and lineage. A fresh allowance window MUST require a valid consecutive successor and explicit governing authority. Pending policy text alone MUST confer no permission.

#### Scenario: Successive grants
- **WHEN** two separately approved extensions are applied and each is replayed after restart
- **THEN** each authorized increment appears once, prior usage remains intact and altered grants, invalid predecessors or parent overflow are rejected

#### Scenario: No implicit reset
- **WHEN** a worker repairs, retries, reconnects or resumes, or a revision merely seeks to bypass exhaustion
- **THEN** no new allowance is issued and the existing ceilings, final protection and recovery gates remain binding

#### Scenario: Conditional successor
- **WHEN** a valid successor transition is replayed under a policy explicitly permitting renewal
- **THEN** it opens one current window without unused carryover, retains prior exposure and cumulative charges, respects parent limits and preserves the configured 50,000-token Coder output ceiling

#### Scenario: Current policy
- **WHEN** a successor requests renewal without an approved superseding decision
- **THEN** the renewal is refused while existing authorized recovery remains available on its original terms

### Requirement: Report and redistribute resources independently
The framework SHALL provide read-only, attributable balances and expected, conservative and maximum forecasts per resource. Only authorized unused capacity of the same resource and compatible scope may move. Reports MUST distinguish framework capacity, protected amounts and provider-reported quota.

#### Scenario: Balance without quota telemetry
- **WHEN** 500,000 input tokens are allocated, 180,000 consumed, 40,000 active and 50,000 unresolved
- **THEN** the report shows 230,000 remaining (46 percent) before protection, shows spendable capacity separately and marks missing subscription quota unavailable

#### Scenario: Shortfall and transfer
- **WHEN** forecasts expose a shortfall and an authorized transfer competes with a reservation or another transfer
- **THEN** only available compatible headroom moves once, preserving parent limits, holds and protected review, and cross-resource exchange is denied

#### Scenario: Cost attribution
- **WHEN** a report includes successes, rejected output, retries, replacements and pending results
- **THEN** totals reconcile by feature, contract, unit, role, stage, attempt and outcome, failures contribute to cost, unresolved exposure stays separate and absent metrics or zero-success ratios are unavailable

### Requirement: Recover accounting without duplicate effects
The framework SHALL preserve evidence for interrupted ledger transitions, enforce exclusive ownership and make repeated recovery deterministic. It MUST refuse ambiguous or unsupported state without manufacturing a receipt, dispatch or approval.

#### Scenario: Crash and restart
- **WHEN** execution stops at reservation, dispatch, receipt, settlement or grant publication and a fresh process reconnects twice
- **THEN** proven effects appear once, conflicting leases are refused and normalized before and after snapshots reconcile to the reference with interrupted exposure shown separately

#### Scenario: Historical or damaged state
- **WHEN** a reader inspects a historical, truncated or future record
- **THEN** it reports compatibility and any missing evidence without altering source bytes, renewing capacity or permitting unsupported resume
