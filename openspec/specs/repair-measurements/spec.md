# repair-measurements Specification

## Purpose

Ensure reported savings for deterministic repairs can be reproduced from the approved workload and remain valid throughout owner review.

## Requirements

### Requirement: Verify the exact repair experiment

The assessment SHALL verify every broad and scoped sample against an independently pinned experiment, including original and expected result identities, prompt and response digests, contract version and transmission markers. Agreement between submitted samples alone MUST NOT establish validity.

#### Scenario: Both sides are substituted

- **WHEN** both sides of every pair agree on an altered original or result digest
- **THEN** the assessment rejects the comparison and identifies the differing field before requesting approval

#### Scenario: Receipt evidence is incomplete

- **WHEN** any required prompt or response digest is absent, changed or assigned to the wrong side
- **THEN** the assessment withholds the saving and identifies the affected sample without disclosing private content

### Requirement: Reconcile counts and variation

The assessment SHALL require three complete ordered pairs under the approved lexical counting rules, exact nonnegative integer measurements matching the reviewed workload, correct variation and both required reductions. It MUST distinguish lexical counts from provider usage and compatibility simulations.

#### Scenario: Cheaper but unsubstantiated measurement

- **WHEN** a submitted scoped sample reduces input or output beyond the reproducible count or uses an invalid type
- **THEN** the assessment rejects the claimed improvement even if the submitted reduction is consistent across pairs

#### Scenario: Misleading summary

- **WHEN** the unit label, pair count, side order or reported variation differs from the approved experiment
- **THEN** the assessment refuses the report with the reason for the mismatch

### Requirement: Preserve measurement identity through review

The assessment SHALL bind the verified measurements to the exact report presented to the owner and recheck that identity after a positive decision. A change MUST withhold readiness without repeating the vote, generation, spending or delivery.

#### Scenario: Stable report

- **WHEN** the original three pairs and five compatibility cases are reproduced and all independent gates remain satisfied
- **THEN** the assessment preserves the measured values and allows one decision on the unchanged report

#### Scenario: Measurement drift

- **WHEN** the measured evidence changes during matrix resolution or owner review
- **THEN** the assessment rejects the stale result at the next decision boundary, preserving previous decisions and accounting
