# controlled-delivery Specification

## Purpose

Let the Architect prove exactly which accepted work was verified, archived and transferred while protecting user edits and preserving the evidence needed after restart.

## Requirements

### Requirement: Reconcile only accepted tasks
Only an authorized Architect SHALL reconcile mapped OpenSpec tasks after the required accepted pass for the exact contract and reviewed revision. Reconciliation SHALL preserve unrelated planning content and report discrepancies without overwriting edits.

#### Scenario: Reconcile an accepted pass
- **WHEN** the Architect reconciles current accepted work against the original task sources
- **THEN** only mapped outstanding markers change and repeating the request leaves the same result

#### Scenario: Hold an unsafe edit
- **WHEN** the caller lacks authority, acceptance is incomplete or any mapped source or task identity has drifted
- **THEN** reconciliation refuses the operation before editing and identifies the unmet condition

### Requirement: Verify the complete record
Formal Verify SHALL bind the current planning identity and complete task coverage to the applicable contracts, reviewed revisions, completion, final checks, independent assessment, required human decisions and limitations. Reopening valid proof SHALL require no new model request. Fourth-cycle verification SHALL require current revision authority even when reopening a stored pass.

#### Scenario: Reopen complete proof
- **WHEN** a reconciled run is verified again from durable evidence after restart
- **THEN** the report identifies the same task coverage, approved revision, completion and supporting decisions

#### Scenario: Reject a false completion
- **WHEN** a task is omitted or duplicated, a revision or dependency is substituted, a mandatory check or decision is missing, or only automated success is supplied
- **THEN** Verify refuses completion and preserves readable historical evidence under current access rights

#### Scenario: Refuse stale proof before reconciliation
- **WHEN** a fourth-cycle session supplies a raised limit or a cached success without current authorization
- **THEN** preview, reconciliation and formal Verify refuse to certify the run before editing task markers or publishing new proof
- **AND** valid authorization never excuses missing tests, independent review or human decisions

#### Scenario: Inspect an archive after revocation
- **WHEN** an authorized reader opens intact historical evidence after the revision grant lapses
- **THEN** the recorded result remains inspectable under existing access checks
- **AND** the receipt alone cannot authorize current Verify, a new archive mutation or a transfer

#### Scenario: Preserve ordinary verification
- **WHEN** otherwise valid contracts from cycles one through three have no fourth-cycle grant
- **THEN** verification and delivery retain their existing checks and results

### Requirement: Honor the authorized archive plan
The Architect SHALL use the active schema and current verified record to preview and execute only the approved synchronization choice and archive operation. Missing authority, unexpected changes and incompatible destinations SHALL hold the affected operation.

#### Scenario: Synchronize and archive
- **WHEN** the operator authorizes the exact validated delta and archive destination
- **THEN** the resulting specifications match the preview, unrelated text survives and the complete change moves once to the selected archive

#### Scenario: Archive with no sync
- **WHEN** the schema allows archival without synchronization and the operator explicitly authorizes that choice
- **THEN** main specifications remain unchanged and the archive records the choice

#### Scenario: Withhold or change a decision
- **WHEN** a required choice is absent, a grant expires, the schema or delta changes, or the archive destination conflicts
- **THEN** no unapproved effect occurs and the report distinguishes completed effects from work awaiting review

### Requirement: Resolve historical evidence
The framework SHALL preserve original sources, tasks, contracts, approved references, checks, Judge and owner records, limitations and verified identities across archival. Historical inspection SHALL remain subject to disclosure rights and confer no execution or cleanup authority.

#### Scenario: Resolve after the active route disappears
- **WHEN** an authorized reader reopens the exact archive from a fresh process without the original active path
- **THEN** the reader can trace each task to the same accepted evidence and decisions without recreating historical approvals

#### Scenario: Encounter incompatible history
- **WHEN** a required object is altered or unavailable, a record is unsupported or a required capability is lost
- **THEN** the framework identifies the limitation, exposes only authorized verifiable history and blocks unsupported resume or transfer

### Requirement: Restrict feature transfer
The framework SHALL require current authority for the exact verified completion, destination repository, feature ref and expected base. Transfer SHALL preserve protected work and confer no authority for other destinations, merge, push, release or cleanup.

#### Scenario: Transfer the verified revision
- **WHEN** only the specified local feature transfer is authorized and the destination is clean at the expected base
- **THEN** the exact verified completion reaches that destination with one matching receipt and unrelated refs remain unchanged

#### Scenario: Refuse wider effects
- **WHEN** acceptance alone is offered or a caller requests a different target, merge, push, release or cleanup without a corresponding grant
- **THEN** the framework denies that operation before dispatch and records the reason

#### Scenario: Protect concurrent work
- **WHEN** protected files, local edits, a conflicting checkout or an unexpected destination revision would be affected
- **THEN** transfer stops with a conflict report and preserves the user's files, index and refs

### Requirement: Reconcile interrupted operations
The framework SHALL persist operation identity before effects, serialize conflicting writers and compare actual state to authorized inputs after interruption. It SHALL reuse proven results, prevent duplicate effects and hold ambiguous outcomes for reconciliation.

#### Scenario: Restart after transfer
- **WHEN** the process stops after transfer but before recording the receipt and restarts twice
- **THEN** recovery proves the original operation, reports one delivered revision and one durable receipt, and performs no second transfer

#### Scenario: Resume before an effect
- **WHEN** the original operation is proven unapplied and the operator retries
- **THEN** only one writer may proceed after rechecking current authority and all original preconditions

#### Scenario: Hold an ambiguous outcome
- **WHEN** competing work, changed evidence or a conflicting receipt prevents attribution of the observed state
- **THEN** recovery preserves existing evidence and user work and neither retries nor claims success

### Requirement: Resolve each verified dependency in its original contract version

The framework SHALL validate the entire enrolled chain against its trusted version records during preview, reconciliation, Verify and subsequent evidence checks. Proofs and retained inventories MUST distinguish versions, roles, paths and digests. Invalid or missing enrolled snapshots SHALL block the affected operation without fallback to current files or weaker authority checks.

#### Scenario: Verify four versions after restart
- **WHEN** distinct specifications share one path across four versions and both profiles change in the fourth
- **THEN** a fresh process verifies all originals, the exact accepted completion, both owner decisions, independent Judge evidence and current fourth-cycle authority under one reproducible proof

#### Scenario: Evidence changes after preview
- **WHEN** a manifest or blob is removed, swapped or altered after preview, or authority expires
- **THEN** the affected operation stops before its next effect even if current files match the latest contract

#### Scenario: Retain every revision after archive
- **WHEN** an authorized reader reopens an archive after the active change disappears
- **THEN** the reader can validate every version and its dependencies under current disclosure rights, and transfer still requires current evidence and separate authority

#### Scenario: Preserve compatible legacy proofs
- **WHEN** a legacy record predates snapshot enrollment
- **THEN** its existing proof format remains valid only under its original checks, and conflicting same-path dependencies require verified import before a new proof can be issued
