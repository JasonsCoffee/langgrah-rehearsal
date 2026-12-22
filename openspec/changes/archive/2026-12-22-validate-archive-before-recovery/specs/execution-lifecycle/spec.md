# Spec Delta

## MODIFIED Requirements

### Requirement: Leaving a stopped checkpoint requires a matching decision
Every execution entry point SHALL verify the prior stop, its authorized successor and consistent active or archived result evidence before resuming. Existing archives, operational proof and retry authority MUST be checked before ledger recovery. A saved stage or general execution grant alone MUST NOT authorize a transition. Missing or contradictory proof MUST preserve the checkpoint, results, approvals, workspaces and accounting, prevent service entry and identify the reconciliation needed.

#### Scenario: Operational stage changed without reconciliation
- **WHEN** only the saved stage changes from ended to the interrupted preparation stage under a valid lease and ordinary stage grant
- **THEN** the worker waits for operational proof without invoking preparation, recovering the ledger or altering evidence

#### Scenario: Pending review changed to a work stage
- **WHEN** a checkpoint awaiting human review is changed to repair, rework or finalization without a matching authenticated decision
- **THEN** no service starts, no approval is inferred and the original result remains available for review

#### Scenario: Evidence belongs to a different transition
- **WHEN** a decision or result conflicts with the run, contract revision, candidate, stopped operation, evidence or proposed successor, or the current grant has been revoked
- **THEN** the worker refuses the transition without consuming a grant, overwriting evidence or dispatching work

#### Scenario: Authorized operational recovery
- **WHEN** current authority and verified reconciliation cover the exact interrupted operation and candidate
- **THEN** only that operation's authorized continuation can proceed, preserving earlier charges and completed effects

#### Scenario: Authenticated review selects the successor
- **WHEN** an authorized reviewer issues a valid decision for the exact reviewed evidence and candidate
- **THEN** implementation feedback permits repair, contract feedback permits rework and acceptance permits finalization, each subject to existing gates and excluding the other successors

#### Scenario: Crash during authorized result retirement
- **WHEN** two fresh workers reconnect in sequence after interruption before or after archival, active result removal, retirement marker clearance or pending operation publication
- **THEN** consistent decision and result evidence permits continuation with the same effects, history and accounting as an uninterrupted control, without a repeated decision or duplicate service effect

#### Scenario: Incomplete history or final outcome
- **WHEN** historical records lack sufficient transition proof or a checkpoint attempts to restart a cancelled, abandoned, reworked or completed invocation through ordinary resume
- **THEN** history stays readable and the worker refuses further execution through that path without fabricating proof or changing the outcome

#### Scenario: Missing or invalid proof with an open reservation
- **WHEN** an operationally stopped run has an active reservation and the recovery request is absent or the supplied evidence differs from its approved digest
- **THEN** the worker identifies the missing or invalid proof, leaves both the run budget and shared ledger byte-identical, and publishes no decision or service work

#### Scenario: Retry permission denied with valid evidence
- **WHEN** inspection of the stop is allowed and the proof matches but permission for the interrupted stage is denied
- **THEN** the worker reports the authority boundary before any ledger recovery, keeps the active reservation unchanged and neither consumes a grant nor dispatches work

#### Scenario: Authorized reconciliation finds uncertain usage
- **WHEN** retry authority and evidence are valid but recovery cannot establish whether a reserved request was sent
- **THEN** the full hold remains, uncertainty is recorded once and repeated reconnects wait for owner reconciliation without a transition decision, replacement request or service entry

#### Scenario: Authority or evidence changes after reconciliation
- **WHEN** authorized accounting recovery completes but permission or evidence becomes invalid before the successor starts
- **THEN** the worker retains verified accounting, refuses successor entry and requires fresh authorization and matching proof before continuing

#### Scenario: Conflicting archive before accounting
- **WHEN** an operational stop has an active reservation and the archive for that step is unreadable, malformed or differs from the stopped result
- **THEN** recovery identifies the archive conflict before any ledger recovery or owner consent, leaving both ledgers, pending writes and stop records byte-identical

#### Scenario: Conflicting archive with clear accounting
- **WHEN** accounting permits work and an operational retry or authenticated review encounters a conflicting archive for the current stop
- **THEN** the original stop and review remain intact without new proof, transition, successor checkpoint or service entry

#### Scenario: First retirement and exact reuse
- **WHEN** no archive exists yet or an existing archive matches the complete stopped result for this run, contract version and step
- **THEN** ordinary authority and accounting checks still apply, unresolved usage remains fully held and an eligible continuation retires the result once without overwriting an exact archive or using a different version's record

#### Scenario: Archive changes during recovery
- **WHEN** a conflict appears during a callback or after authorized accounting but before the decision is published
- **THEN** the worker stops before the next recovery write, retains any verified charges and conflicting evidence, and requires reconciliation before a successor can enter
