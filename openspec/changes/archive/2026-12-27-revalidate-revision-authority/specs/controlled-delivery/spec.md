# Spec Delta

## MODIFIED Requirements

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
