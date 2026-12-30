# Spec Delta

## ADDED Requirements

### Requirement: Review the assigned coverage of pinned tests
For an admitted production plan the independent test Judge SHALL receive the authorized coverage obligations for the reviewed tests, bound to the current contract, test bytes and verification plan. The Judge MUST distinguish automated assertions from pending live checks and human decisions.

#### Scenario: One requirement spans automated and live checks
- **WHEN** a test covers a state transition and the plan assigns interaction, persistence and layout checks to live verification
- **THEN** the reviewer sees the applicable scenarios, expected outcomes, capture conditions, thresholds and assignment of responsibility without unrelated tasks or authorship cues
- **AND** a positive test review leaves all live and human obligations pending

#### Scenario: A required assertion has no coverage
- **WHEN** an automated assertion is missing or a requirement has no explicit assignment to another check
- **THEN** the reviewer can reject coverage and no generic live check or plan approval excuses the omission

#### Scenario: Missing or stale review authority
- **WHEN** the production binding, mapping, authorized evidence, test content or disclosure permission is missing, ambiguous or stale
- **THEN** review stops before a new send, reports the missing prerequisite and preserves earlier charges, holds and frozen bytes

#### Scenario: Restore a settled review
- **WHEN** a process reopens a settled review with matching evidence and authority
- **THEN** the same verdict and charge are reused without a new send
- **AND** changed coverage cannot reuse that verdict or trigger automatic replacement

### Requirement: Return rejected immutable tests to the Architect
The coordinator SHALL treat a valid rejection of an Architect-pinned test as a per-unit contract defect even before the runtime freeze. It MUST preserve the explanation, evidence and accounting and stop before authoring or implementation.

#### Scenario: Independent Judge rejects a pinned test
- **WHEN** a negative validity or coverage verdict is settled for a pinned test
- **THEN** the Architect receives the affected unit, criteria, original verdict and evidence through contract rework without a test edit, authoring attempt, worker claim or implementation dispatch

#### Scenario: No contract cycle remains
- **WHEN** a pinned rejection occurs at the cycle ceiling
- **THEN** the existing exhausted-cycle outcome retains the contract defect for planning without allocating a cycle or renewing any allowance

#### Scenario: Editable preparation and operational failures
- **WHEN** a valid rejection concerns an explicitly editable test in an authorized preparation workflow
- **THEN** bounded preparation remains available under its existing limits
- **AND** malformed replies or uncertain sends remain operational holds under existing reconciliation rules for either workflow
