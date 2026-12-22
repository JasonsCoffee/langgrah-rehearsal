# Spec Delta

## Purpose

Give each specialist the authorized evidence needed for a bounded assignment and verify local repairs against the exact source revision.

## ADDED Requirements

### Requirement: Rebuild scoped knowledge
The host SHALL incrementally index authorized design, architecture, asset, decision, execution and experience sources in local SQLite with stable identities, revisions, relationships and full-text lookup. Derived state MUST be replaceable without altering authoritative records or private accounting.

#### Scenario: Changed content and index loss
- **WHEN** a source is changed, another is withdrawn and the local index is subsequently rebuilt from the same pins
- **THEN** incremental and rebuilt queries return the same active IDs, revisions, relationships and search matches without stale rows or changes to private records

#### Scenario: Ambiguous or inapplicable matches
- **WHEN** two modules have the same symbol or a sibling draft ranks above the assigned revision
- **THEN** only authorized applicable matches from the pinned snapshot qualify and unresolved ambiguity blocks selection

### Requirement: Preserve decision scope and retention
The host SHALL record facts deterministically and distinguish proposals, approved guidance, superseded records and invalidated evidence by provenance, scope and lifecycle. Reusable lessons MUST have supporting evidence and explicit review. Retention MUST follow authority, ownership and live references.

#### Scenario: Scoped learning
- **WHEN** a rule is superseded and a project-specific lesson is proposed for general use
- **THEN** normal retrieval excludes stale guidance, authorized history retains it and promotion waits for removal of project identifiers and review

#### Scenario: Reclaim disposable data
- **WHEN** retention runs over permanent, operational, historical and disposable records
- **THEN** only authorized, unreferenced disposable items are reclaimed and uncertain ownership, active checkpoints, approvals, evidence, ledgers, baselines and human edits remain protected

### Requirement: Restore a specialist assignment
The host SHALL retain authorized questions, responses, proposals, publication references, blockers, findings and resolutions with participants, authority, affected revisions and status. A replacement session MUST recover its scoped assignment from durable records without needing earlier conversations.

#### Scenario: Replace a session during clarification
- **WHEN** a session restarts after a dependency question and later receives a response
- **THEN** it can recover the participants, status, approved decisions, references, constraints, checks and response without a duplicate request, changed interface pin or new write permission

#### Scenario: Withheld assignment material
- **WHEN** a lookup requests another role's private draft or authority expires before dispatch
- **THEN** the host discloses no restricted material, preserves Judge independence and stops dispatch if mandatory information is unavailable

### Requirement: Bound retrieval by assignment
The host SHALL construct a revision-bound context for each recipient with mandatory constraints, assignment, requirements, relevant symbols, direct interfaces, checks and exact applicable diagnostics. It MUST account for the serialized request and allow expansion only for recorded need under the same authority and budget.

#### Scenario: Local repair
- **WHEN** a diagnostic identifies one method in a large component beside an unrelated active file
- **THEN** the initial repair includes that method, the necessary declaration and exact diagnostic, excludes the full component and unrelated marker, and reports the provenance of supplied material

#### Scenario: Progressive expansion
- **WHEN** an approved signature or method is insufficient
- **THEN** the host records the reason and cost before supplying the smallest eligible wider scope, progressing through body, component and dependencies as needed and refusing unrelated or over-budget material

#### Scenario: Missing mandatory input
- **WHEN** a required pin is absent, changed, unauthorized or too large for the available request budget
- **THEN** the host identifies the blocker before paid dispatch without dropping constraints, widening access or renewing the contract

### Requirement: Validate compact edits before writing
The host SHALL accept compact repairs only for an authorized stage, unit and exact source bytes. It MUST reconstruct and validate the entire batch before any write, enforce ownership and test freeze, and keep the same compilation, affected tests and final gates as full-file work.

#### Scenario: Exact repair
- **WHEN** a valid compact response modifies a pinned method
- **THEN** reconstructed bytes equal the expected full-file result including unchanged encoding and line endings, and compilation and affected tests run before acceptance

#### Scenario: Reject the entire batch
- **WHEN** even one edit is stale, ambiguous, overlapping, out of range, unowned, out of stage, targets frozen tests or conflicts with another path under adapter rules
- **THEN** no file in the batch changes and no automatic full-file retry occurs

### Requirement: Size requests and demonstrate savings
The host SHALL enforce the 50,000-token Coder output ceiling, use smaller approved targets, reserve conservatively under advisory limits and account actual usage including overruns. It MUST use only supported authorized caching and distinguish measured usage from estimates and unavailable telemetry.

#### Scenario: Provider limits and cache reporting
- **WHEN** a request exceeds a ceiling or a provider cannot enforce its target
- **THEN** oversized requests stop before dispatch, advisory requests require sufficient authorized reservation, actual overruns remain charged and unknown cache benefits remain unclaimed

#### Scenario: Matched offline comparison
- **WHEN** the same deterministic repair is measured with broad input and full-file output and with scoped input and compact output
- **THEN** the scoped route uses fewer input and output tokens independently with identical expected bytes and quality gates, zero unrelated transmissions and zero contract renewals
- **AND** the report gives paired measurements, sample counts, variation and confounders, and routine indexing, retrieval and handoff require zero AI calls
