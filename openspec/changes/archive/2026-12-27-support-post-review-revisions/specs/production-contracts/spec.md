# Spec Delta

## MODIFIED Requirements

### Requirement: Prove the scope of dependency reuse
The planner SHALL limit upstream reuse to specifically authorized dependencies with verified predecessor output, identical current bytes and unchanged obligations. It SHALL bind the decision to the exact predecessor, current run, consecutive contracts, materialized source, affected units and attributable changes. A distinct downstream path SHALL permit only provisional read-only status for one proven unchanged consumer of one revised producer. Eligibility SHALL confer no authority to write or skip verification.

#### Scenario: Attribute a consumer-only change
- **WHEN** a reviewed revision changes planning context and a display check solely for a consumer while its separately tested formatter retains identical inputs, assignment, outputs, interfaces, authority constraints and verification obligations
- **THEN** the planner records the differences and reasons, marks only the formatter eligible for fresh verification without coding, keeps the consumer assigned for revision and renews affected checks

#### Scenario: Require complete attribution within a shared feature
- **WHEN** the two units share a feature and the host cannot prove which unit a changed check or source affects, or a shared input, linked test, dependency, ownership or interface changed for the formatter
- **THEN** reuse is denied, affected verification widens and a scope that forbids the necessary coding returns for planning before unauthorized work

#### Scenario: Reject unsupported claims
- **WHEN** a caller supplies only a unit list, a passing test, an unverified digest, an unrelated predecessor or stale permission
- **THEN** the planner refuses the claimed reuse and leaves historical authority, usage, holds and evidence intact

#### Scenario: Preserve ordinary planning
- **WHEN** no scoped reuse is requested
- **THEN** existing successor classification, transition and verification rules remain in force

#### Scenario: Attribute an upstream revision
- **WHEN** authenticated rework identifies the exact reviewed parent, changed producer, unchanged consumer and a stable interface
- **THEN** the planner permits a pending consumer only with identical consumer bytes, ownership, dependency edge and behavioral obligations, verified prior evidence and attributable changes to inputs, localized expectations and checks
- **AND** it binds old and new hashes and requires fresh verification after producer integration

#### Scenario: Reject unproven preservation
- **WHEN** the consumer changes, tests weaken, the dependency graph differs or changed inputs have ambiguous effects
- **THEN** planning blocks before dispatch without creating consumer write authority

## ADDED Requirements

### Requirement: Admit a bounded post-review contract version
The framework SHALL enforce a trusted owner-authorized consecutive successor ceiling consistently through planning, admission, execution, restart and Verify. The default SHALL remain three.

#### Scenario: Approved fourth contract
- **WHEN** a current grant binds the owner, reviewed third contract and candidate, rework evidence, successor run, authorized inputs, expiry and fourth-version bound
- **THEN** the same deterministic fourth contract can be compiled, published, reopened and verified against its predecessor without resetting lineage, attempt history or resource limits
- **AND** the grant alone permits no spending, writes or acceptance

#### Scenario: Refuse unsupported version changes
- **WHEN** authority is missing, stale, revoked, supplied by a worker, for another candidate or used for a skipped version or fifth cycle
- **THEN** admission fails before effects and preserves prior evidence and budgets
