# Spec Delta

## ADDED Requirements

### Requirement: Prove the scope of dependency reuse
The planner SHALL limit read-only reuse eligibility to specifically authorized upstream implementation units with verified predecessor output, identical current bytes and unchanged obligations. It SHALL bind the decision to the exact predecessor, current run, consecutive contracts, materialized source, affected units and attributable changes. Eligibility SHALL confer no authority to write or skip verification.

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
