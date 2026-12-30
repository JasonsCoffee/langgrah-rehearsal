# production-rehearsal Specification

## Purpose

Give owners a reproducible assessment of production readiness across matched workloads and a live feature, with explicit evidence limits.

## Requirements

### Requirement: Account for the full matrix

The assessment SHALL reconcile all 12 decisions, 69 capabilities and 41 criteria against the approved matrix and show each ID's required methods, provenance, checks, outcomes, limitations and retrievable evidence. Missing, conflicting or stale proof MUST prevent a mandatory pass.

#### Scenario: Complete inventory with missing proof
- **WHEN** a required live observation has only a simulated receipt or an inaccessible historical record
- **THEN** the affected ID and dependent claims remain open with the missing method identified

#### Scenario: Incorrect coverage
- **WHEN** an ID is duplicated to hide an omitted row or a link disagrees with its inverse
- **THEN** the assessment rejects the coverage claim even if the counts match

### Requirement: Compare matched workloads

The assessment SHALL pair clean, diagnostic repair, oversized component, interrupted request and visual revision cases under pinned equivalent conditions and disclose sample counts, variation, units and confounders. It SHALL distinguish simulations from real measurements and preserve expected holds.

#### Scenario: Comparable repair
- **WHEN** the deterministic scoped repair is compared to broad context and full regeneration
- **THEN** both input and output decrease with identical expected changes, no unrelated transmission, no contract renewal and zero model calls for routine operations

#### Scenario: Misleading improvement
- **WHEN** a cheaper result changes a pin outside the declared treatment, omits a check, hides a blocker or bypasses final review or required acceptance
- **THEN** the report rejects the improvement and names the discrepancy

### Requirement: Reconcile consumption against outcomes

The assessment SHALL reconcile usage by feature, contract, unit, role, stage, attempt and outcome, including failures, rejected results, retries and replacements. It SHALL separate outstanding reservations from settled usage and disclose unavailable values without inferring quota or currency from tokens.

#### Scenario: Failed attempts precede success
- **WHEN** two failed attempts and a replacement produce one accepted feature
- **THEN** each settled cost contributes once to its resource total per accepted feature and the denominator is one

#### Scenario: No accepted feature
- **WHEN** no feature was accepted and an interrupted request is unresolved
- **THEN** the ratio is unavailable and the report retains failed outcomes and the full unresolved reservation

### Requirement: Resume and revise a live feature

The rehearsal SHALL trace one authorized original source through synchronized intent, frozen contracts and checks, delegated execution, interruption, fresh-process recovery and a human-requested successor. It MUST preserve prior work, decisions and accounting, revalidate authority and repeat affected checks.

#### Scenario: Resume at a recorded boundary
- **WHEN** execution restarts after durable progress
- **THEN** valid work survives without duplicate dispatch or charge and uncertain effects remain held for authorized reconciliation

#### Scenario: Owner requests a visible change
- **WHEN** the owner revises the inspected feature
- **THEN** the successor links to the request and predecessor, invalidates affected evidence and cannot inherit acceptance for changed work

### Requirement: Prove identity through isolated delivery

The rehearsal SHALL bind actual provider and production-tool receipts, Editor and player behavior, media and performance checks, independent final review and separate human behavior and visual decisions to the same current feature. It SHALL verify the exact completion through authorized sync, archive and isolated feature transfer.

#### Scenario: Mismatched completion
- **WHEN** the reviewed source, build, evidence or delivery lineage cannot be reconciled
- **THEN** verification blocks transfer and identifies the broken link

#### Scenario: Reopen after transfer
- **WHEN** a fresh process inspects the authorized destination after archival
- **THEN** it resolves the original sources, revisions, checks, approvals, Verify record and one matching transfer receipt without resurrecting action rights

### Requirement: Bound the readiness decision

The rehearsal SHALL require fresh pinned setup, offline regression and graph discovery results, applicable live proof, reconciled comparisons and explicit owner acceptance of the exact assessment. A successful rehearsal MUST confer no merge, push or release authority.

#### Scenario: Offline success alone
- **WHEN** all offline checks pass but a required provider or tool is unavailable
- **THEN** the report marks the live gap blocked and withholds readiness

#### Scenario: Decision scope
- **WHEN** the owner accepts the feature but has not accepted the current assessment
- **THEN** the report stays pending and no further delivery permission is inferred
