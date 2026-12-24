# production-retention Specification

## Purpose

Keep accepted production work recoverable independently of temporary workspaces and explain which resources can safely be reclaimed.

## Requirements

### Requirement: Register production outputs and their lifecycle
The framework SHALL classify managed outputs at creation and track their revision, project, ownership, digest, size, provenance, references and retention tier across restart. The four tiers SHALL be permanent, operational, historical and disposable.

#### Scenario: Track an active run
- **WHEN** a production run creates a candidate, checkpoint, unresolved reservation and reproducible scratch preview
- **THEN** the first three remain operational and protected while the owned preview is classified as disposable with separate eligibility checks

#### Scenario: Apply a human decision
- **WHEN** the owner accepts a specific revision and supersedes an earlier unaccepted candidate
- **THEN** the acceptance, accepted artifacts, required sources, evidence, baselines and cumulative accounting receive permanent protection and significant superseded work remains historical with provenance
- **AND** shared dependencies and unresolved obligations remain protected without losing earlier decisions

#### Scenario: Reconcile existing or uncertain outputs
- **WHEN** an existing package is inventoried twice or a file lacks trusted provenance
- **THEN** verified records remain stable without duplicate accounting and uncertainty blocks reclamation without inventing ownership, approval or expiry

### Requirement: Preserve accepted work independently
The framework SHALL preserve the complete authorized dependency set of an accepted revision outside its temporary workspace, verify contents before publishing a recovery record and distinguish human acceptance from successful preservation.

#### Scenario: Recover after workspace loss
- **WHEN** the recorded workspace is unavailable and the operator restores the accepted package into a fresh authorized destination
- **THEN** editable sources, component identities, dependencies, build, approvals and evidence resolve to the original revisions using only retained content and trusted records
- **AND** historical origin and decision scope remain intact without renewed execution or release authority

#### Scenario: Interrupt preservation
- **WHEN** copying stops or a required dependency is missing, changed, unreadable or unauthorized
- **THEN** retain the original and last verified package, report incomplete preservation and block dependent reclamation
- **AND** retry after reconciliation converges without duplicating decisions, receipts or usage

#### Scenario: Detect damaged storage
- **WHEN** a retained object or recovery record is corrupt, escapes its root or has an unsupported version
- **THEN** reject recovery before exposing a complete destination, preserve prior records and identify the affected relative item safely

### Requirement: Explain storage and proposed cleanup
The framework SHALL provide a read-only report of storage use by project, revision and tier, distinguishing logical bytes, shared data, protected bytes and eligible reclamation without counting a shared physical object twice.

#### Scenario: Preview a selection
- **WHEN** an operator requests a storage report or cleanup preview
- **THEN** show selected items, identities, sizes, reasons for inclusion or exclusion and a reproducible plan identity without changing production state, launching tools or deleting files

#### Scenario: Resolve conflicting references
- **WHEN** a disposable item is referenced by accepted evidence, an active run or an unresolved historical dependency
- **THEN** the report excludes its bytes from reclaimable totals and explains the blocking reference

### Requirement: Reclaim only authorized disposable resources
The framework SHALL restrict cleanup to explicitly authorized, unchanged, unreferenced, framework-owned disposable scratch files in the reviewed scope. Acceptance, archive and successful verification SHALL confer no cleanup authority.

#### Scenario: Execute an approved plan
- **WHEN** authority and the reviewed plan remain current at execution
- **THEN** reclaim only the eligible selection and record actual files and bytes removed, skips and failures without altering accepted packages or user work

#### Scenario: Stop a stale or unsafe action
- **WHEN** ownership, permissions, references, content or path identity change after preview, or another writer holds the affected work
- **THEN** withhold affected removal, preserve human edits and original records, and require a current decision before retrying changed scope

#### Scenario: Reconcile interrupted cleanup
- **WHEN** cleanup stops after a partial effect and restarts
- **THEN** reconcile observed effects against the original plan, hold uncertain items and prevent duplicate reclamation claims or automatic renewal of authority
