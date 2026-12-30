# Spec Delta

## ADDED Requirements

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
