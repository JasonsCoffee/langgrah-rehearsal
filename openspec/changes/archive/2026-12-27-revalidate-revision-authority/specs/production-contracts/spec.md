# Spec Delta

## MODIFIED Requirements

### Requirement: Admit a bounded post-review contract version
The framework SHALL enforce a trusted owner-authorized consecutive successor ceiling consistently through planning, admission, execution, restart and Verify. The default SHALL remain three. Every fourth-cycle Verify SHALL authenticate the current owner grant for the exact run, reviewed predecessor, revision evidence and successor inputs independently of numeric limits.

#### Scenario: Approved fourth contract
- **WHEN** a current grant binds the owner, reviewed third contract and candidate, rework evidence, successor run, authorized inputs, expiry and fourth-version bound
- **THEN** the same deterministic fourth contract can be compiled, published, reopened and verified against its predecessor without resetting lineage, attempt history or resource limits
- **AND** the grant alone permits no spending, writes or acceptance

#### Scenario: Refuse unsupported version changes
- **WHEN** authority is missing, stale, revoked, supplied by a worker, for another candidate or used for a skipped version or fifth cycle
- **THEN** admission fails before effects and preserves prior evidence and budgets

#### Scenario: Revoke authority after acceptance
- **WHEN** independent review and human acceptance are complete but the fourth-cycle grant has expired, been revoked or cannot be authenticated
- **THEN** standalone Verify and verification after restart refuse the current pass even if all saved records agree
- **AND** prior decisions, evidence, reservations and usage are preserved

#### Scenario: Reject substituted authority
- **WHEN** the supplied grant belongs to another project, run, third contract, reviewed parent, owner revision, evidence set or successor bundle
- **THEN** Verify rejects it even with a matching version number and a valid grant for that other scope

#### Scenario: Reopen the authorized successor
- **WHEN** the trusted host reopens the exact published inputs with a current grant after authorized task reconciliation
- **THEN** Verify accepts the otherwise valid completion with the original reviewed parent and task coverage without replaying model calls
