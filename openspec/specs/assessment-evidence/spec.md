# assessment-evidence Specification

## Purpose

Ensure the evidence supporting a readiness decision still matches the report presented to the owner when the decision takes effect.

## Requirements

### Requirement: Check eligibility before requesting acceptance

Before requesting owner acceptance, the assessment SHALL revalidate all matrix records, referenced evidence and claimed exclusions under current authority against the exact proposed report. Any missing, changed or inaccessible evidence or unauthorized exclusion MUST prevent the request and identify affected rows and dependent claims without exposing private data.

#### Scenario: Early evidence disappears during the initial pass

- **WHEN** evidence for ART-002 becomes inaccessible after its first check while another row is being assessed
- **THEN** the owner receives no acceptance request and the assessment identifies ART-002 and dependent Q6 as blocked

#### Scenario: Exclusion expires

- **WHEN** an initially authorized exclusion is no longer valid at the pre-decision check
- **THEN** the affected row cannot count as exempt and the assessment withholds the request

### Requirement: Revalidate a positive decision

After a positive owner decision and before reporting readiness, the assessment SHALL repeat the evidence and exclusion checks and verify the exact digest offered to the owner. Detected drift MUST invalidate readiness for that assessment, retain the historical decision and require fresh review without automatically requesting another vote.

#### Scenario: Evidence changes during review

- **WHEN** the owner approves and referenced bytes change, read permission is withdrawn or a claimed exclusion is revoked during review
- **THEN** the assessment withholds readiness and identifies the affected claims without assigning the vote to another report

#### Scenario: Same result with a different record

- **WHEN** a record and its locator are replaced by another valid record with the same passing outcome during review
- **THEN** the changed evidence identity invalidates the prior decision even though the visible status is unchanged

### Requirement: Preserve existing decision boundaries

The assessment SHALL retain single-run and successor validation, accounting and human authority. Stable evidence MUST allow one decision on an otherwise eligible report. Negative or unavailable decisions and unresolved mandatory conditions MUST withhold readiness. Revalidation SHALL grant no production or delivery rights.

#### Scenario: Stable eligible report

- **WHEN** all evidence and approved exclusions remain current and an authorized owner accepts an eligible report on either execution path
- **THEN** the assessment returns the exact approved digest with one decision and unchanged usage and delivery records

#### Scenario: Outstanding reservation or declined report

- **WHEN** a reservation remains unresolved or the owner declines an eligible report
- **THEN** readiness remains withheld without replaying work, discarding reservations or repeating the decision request
