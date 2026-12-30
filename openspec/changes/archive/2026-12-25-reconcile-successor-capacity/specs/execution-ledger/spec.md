# Spec Delta

## ADDED Requirements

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
- **WHEN** a named run has active or unknown exposure, a converted final reservation, a competing worker, missing evidence or an independent outstanding review obligation
- **THEN** the handoff is refused and all charges, holds and existing protections remain unchanged

#### Scenario: Superseded resume and final conversion
- **WHEN** an old process attempts to reserve, send, retry or resume after handoff
- **THEN** no new paid work starts and historical records remain readable
- **AND** only an authorized qualifying successor final request may convert the new protection once

#### Scenario: Interrupted or competing handoff
- **WHEN** a crash, concurrent admission or competing replacement interrupts publication and two fresh processes subsequently reopen the ledger
- **THEN** only a coherent prior or committed state can spend, exact replay returns the original outcome once and conflicting reuse of the operation identity fails
- **AND** ambiguous recovery blocks dispatch while retaining all evidence
