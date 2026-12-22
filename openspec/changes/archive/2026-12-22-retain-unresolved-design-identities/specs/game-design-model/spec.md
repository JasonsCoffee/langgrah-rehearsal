# Spec Delta

## MODIFIED Requirements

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
