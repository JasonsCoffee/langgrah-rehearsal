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

### Requirement: Reconcile a shared call ceiling for an exclusive successor
The framework SHALL require current authenticated owner authority for the exact predecessor set, successor, contracts, accounting path, operation, prior state and before and after call bounds at every affected level. It MUST enforce cumulative role limits across the lineage, preserve all consumption, exposure and token limits, and grant no fresh allowance window or dispatch permission.

#### Scenario: Approved aggregate limits
- **WHEN** four coder and four Judge calls have settled under a shared limit of twelve and the owner authorizes eight coder and seven Judge calls in total for the same lineage
- **THEN** reconciliation shows fifteen total, eight consumed, four coder and three Judge calls remaining including the protected final Judge
- **AND** all previous charges, failed attempts, attribution, request limits and unrelated allocations remain intact

#### Scenario: Missing or stale authority
- **WHEN** approval is absent, revoked, expired, incomplete, bound to a different revision or inconsistent with a parent limit or another feature's rights
- **THEN** the operation fails without changing limits, releasing protection or issuing a request

#### Scenario: Exhaustion by role
- **WHEN** a caller attempts a ninth coder call, an eighth Judge call, an unclassified request or a nonfinal review that would consume the last protected Judge slot
- **THEN** admission fails even if another role or resource has capacity

### Requirement: Transfer unused review protection to one successor
The framework SHALL close every named superseded run to new spending and establish one sufficient successor final review reservation in the same recoverable transition. It MUST retain historical evidence, protect unrelated reviews and prevent duplicate effects or any observable gap in protection.

#### Scenario: Dormant predecessors
- **WHEN** three superseded runs each protect one unused final call of 200000 input and 50000 output tokens and the successor requires the same envelope
- **THEN** one such envelope remains protected and six of the seven remaining calls are spendable before other constraints
- **AND** the report identifies each retired reservation, successor, authorizing operation and old and new balances without recording a refund or a completed review

#### Scenario: Unresolved or ineligible source
- **WHEN** a named run has active or unknown exposure, a converted final reservation without qualifying settled rework proof, a competing worker, missing evidence or an independent outstanding review obligation
- **THEN** the handoff is refused and all charges, holds and existing protections remain unchanged

#### Scenario: Superseded resume and final conversion
- **WHEN** an old process attempts to reserve, send, retry or resume after handoff
- **THEN** no new paid work starts and historical records remain readable
- **AND** only an authorized qualifying successor final request may convert the new protection once

#### Scenario: Interrupted or competing handoff
- **WHEN** a crash, concurrent admission or competing replacement interrupts publication and two fresh processes subsequently reopen the ledger
- **THEN** only a coherent prior or committed state can spend, exact replay returns the original outcome once and conflicting reuse of the operation identity fails
- **AND** ambiguous recovery blocks dispatch while retaining all evidence

#### Scenario: Retire a fully settled reviewed predecessor
- **WHEN** a single current predecessor on an exclusive path has a valid settled final Judge receipt, matching successful verification and authenticated owner rework for that same reviewed candidate, with no completed acceptance
- **THEN** only a separately approved exact successor transition SHALL retire its spending rights, retain the converted reservation as charged history and fund a new final reservation from remaining resources
- **AND** no prior decision, approval or unused protection is credited to the successor

#### Scenario: Preserve cumulative exposure
- **WHEN** six coder and seven Judge calls have settled for 150632 input and 17184 output and an approved transition raises the Judge limit from seven to ten with eight coder calls and token ceilings of 2400000 and 600000
- **THEN** the ledger MUST report thirteen spent of eighteen, two coder and three Judge calls remaining, one Judge protected with 200000 input and 50000 output, and only four calls spendable before other limits
- **AND** all previous calls, including the settled final, retain their original identity, usage and disposition

#### Scenario: Reject invalid post-review transitions
- **WHEN** settlement, candidate, independent review, owner direction or lineage fails authentication, a prior run is accepted or cancelled, capacity is insufficient or the preview is stale
- **THEN** reconciliation SHALL refuse the exception without changing any charge, hold, grant, protection or spending right
