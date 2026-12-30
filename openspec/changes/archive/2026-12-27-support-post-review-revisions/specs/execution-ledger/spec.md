# Spec Delta

## MODIFIED Requirements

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
