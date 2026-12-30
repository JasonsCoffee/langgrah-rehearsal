# production-successor-lineage Specification

## Purpose

Allow a production assessment to trace a verified interruption through authorized revisions to the delivered feature while preserving the original attribution of work.

## Requirements

### Requirement: Preserve restart identity

The assessment SHALL retain the original run and require matching pre-interruption and independently reopened observations of its durable checkpoint, unique nonempty settled operations and absence of outstanding holds at that boundary. A different completion run SHALL require verified succession.

#### Scenario: Existing single run

- **WHEN** restart and delivery share a run and all existing checks pass without successor records
- **THEN** the assessment yields the same completion without requiring a handoff

#### Scenario: Invalid restart

- **WHEN** a resumed observation changes run, checkpoint or settled work, contains duplicate operations or conceals a hold
- **THEN** the assessment rejects the restart even with a valid subsequent revision

### Requirement: Prove each authorized successor

For a later completion the assessment SHALL resolve a unique ordered path from the restart to the exact verified run under current read authority. Each transition MUST agree on project, feature, selected predecessor, reviewed source, consecutive contract versions and immutable dependency identities, authorized owner revision, invalidated evidence and approved accounting handoff. A shared allowance alone SHALL confer no ancestry.

#### Scenario: Two revisions and several retired runs

- **WHEN** the first handoff retires multiple runs and two approved consecutive revisions identify the interrupted run and its successor as their respective parents
- **THEN** the assessment accepts only the corroborated path ending at the verified contract while retaining other attempts in accounting

#### Scenario: Unproven history

- **WHEN** any required record is inaccessible, altered, ambiguous, cyclic, duplicated, skipped, unrelated or inconsistent with the final proof
- **THEN** assessment blocks and identifies the failed link or missing evidence without reassigning work

### Requirement: Bind evidence without renewing authority

Assessment SHALL bind the validated history to its digest, reconcile all attempts exactly once against the same feature ledger, preserve outstanding reservations and require the final candidate's own Judge, human decisions, Verify proof, archive, transfer receipt and witness. Inspection SHALL grant no execution or delivery rights.

#### Scenario: Changed evidence after reopening

- **WHEN** a previously checked handoff or receipt changes before assessment or owner decision
- **THEN** stale evidence cannot support readiness or reuse of the earlier decision

#### Scenario: Prior approvals or incomplete accounting

- **WHEN** an earlier vote replaces final acceptance, a charge disappears or a reservation remains unresolved
- **THEN** readiness is withheld without modifying the ledger or triggering another action
