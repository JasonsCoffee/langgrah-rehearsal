# Spec Delta

## ADDED Requirements

### Requirement: Leaving a stopped checkpoint requires a matching decision
Every execution entry point SHALL verify the prior stop, its authorized successor and consistent active or archived result evidence before resuming. A saved stage or general execution grant alone MUST NOT authorize a transition. Missing or contradictory proof MUST preserve the checkpoint, results, approvals, workspaces and accounting, prevent service entry and identify the reconciliation needed.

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
