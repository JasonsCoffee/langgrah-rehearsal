# Spec Delta

## MODIFIED Requirements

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
