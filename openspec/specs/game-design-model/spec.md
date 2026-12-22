# game-design-model Specification

## Purpose

Keep proposed feature scope traceable to original design evidence and authorized decisions as source material changes.

## Requirements

### Requirement: Preserve original design evidence
The Harness SHALL retain immutable, addressable revisions of documents, visual references and authorized conversational decisions with stable source identities, content hashes and locators.

#### Scenario: Replay and revise
- **WHEN** a document, image and decision are each imported twice and the document is subsequently revised
- **THEN** repeated inputs create no duplicates and both document revisions resolve to their original bytes, hashes and locations after reopening

#### Scenario: Reject unsupported evidence
- **WHEN** supplied bytes disagree with a claimed hash or a locator escapes the authorized source boundary
- **THEN** import fails without changing the current view or history

### Requirement: Classify intent with provenance
The model SHALL distinguish explicit requirements, inferred rules, technical constraints, proposals, exclusions, deferrals and approved decisions while preserving each item's identity, applicability, status, evidence and relationships.

#### Scenario: Normalize a mixed brief
- **WHEN** a synthetic brief describes modules, features, entities, rules, screens, scenes, interactions, constraints, assets, animations and audio
- **THEN** the resulting items and links match the expected inventory with resolvable evidence and no unapproved item enters eligible scope

### Requirement: Reconcile conflicting authority
The model SHALL retain contradictory evidence, hold affected scope and its dependents, and require an authorized decision with explicit supersession to resolve a conflict.

#### Scenario: Reintroduce an excluded feature
- **WHEN** an older brief contradicts a later owner exclusion and an unauthorized party attempts to resolve it
- **THEN** the exclusion remains effective, the conflict names both sources and affected features, and independent planning remains available

#### Scenario: Review resolution history
- **WHEN** the authorized owner resolves the conflict and the prior brief is replayed
- **THEN** the resolving decision, superseded records and both original sources remain traceable and the replay cannot undo the decision

### Requirement: Report incremental effects
Synchronization SHALL distinguish additions, material edits, removals and ambiguous matches by stable identity and report their downstream effects without renewing execution authority or carrying approval to changed intent. It SHALL retain the last reliable observation of each identity across inconclusive revisions until evidence settles its status, reporting each confirmed change and its effects once.

#### Scenario: Reorder ten requirements
- **WHEN** one of ten approved requirements changes and the others move
- **THEN** nine retain their compatible identities and approvals, one requires reconciliation, linked OpenSpec requirements, tasks, contracts, units, outputs and stale checks are identified, and repeating the import adds no effects

#### Scenario: Reconcile incomplete evidence
- **WHEN** a revision adds and removes items and leaves a match or dependency uncertain
- **THEN** the report distinguishes those changes, retains removed history and widens review across uncertain dependents without silently matching or claiming reuse

#### Scenario: Confirm removal after duplicate anchors
- **WHEN** a known requirement has duplicate anchors in the next revision and a later complete, unambiguous revision omits it
- **THEN** the duplicate match widens review without confirming removal, and the first conclusive absence reports the removal and its linked tasks, outputs and stale checks

#### Scenario: Confirm removal after a partial import
- **WHEN** a known requirement is omitted from a partial import and the next complete revision confirms its absence after the register reopens
- **THEN** the partial omission leaves removal unresolved, the complete revision reports the removal and affected dependents, and replay adds no effects

#### Scenario: Resolve repeated uncertainty independently
- **WHEN** an identity remains unresolved across multiple partial or ambiguous revisions while another identity is conclusively removed
- **THEN** the independent removal is reported once, the unresolved identity remains under review and its eventual confirmed removal reports only its own new effects

#### Scenario: Recover a visible identity
- **WHEN** a previously known identity becomes unambiguous again after an uncertain gap
- **THEN** it is compared with its last reliable observation, a material edit is reported without classifying the return as a new addition, and prior approval cannot be restored by comparison alone

### Requirement: Propose eligible feature scope
The Architect SHALL derive a deterministic, reviewable inventory and proposed OpenSpec scope from approved intent, dependencies and recorded priorities while preserving owner authority.

#### Scenario: Select a playable slice
- **WHEN** a playable feature and an incomplete higher-priority module are considered together
- **THEN** the proposal includes the eligible feature with source links, affected assets, dependencies, open decisions and exclusions, and explains the module's deferral

#### Scenario: Reject scope expansion
- **WHEN** a specification edit attempts to restore excluded work
- **THEN** the discrepancy is reported for review without changing the owner decision, granting approval or dispatching work
