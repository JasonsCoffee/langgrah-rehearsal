# production-artifacts Specification

## Purpose

Let isolated consumers use verified revisions safely and stop stale work or unresolved exchanges without losing history.

## Requirements

### Requirement: Publish verified revisions
The host SHALL publish immutable content only under current authority and trusted passing evidence for its identity, producer, content hash, interface, dependencies, checks and limitations. Isolated consumption MUST verify the requested pin and current access at use. Publication confers no task completion, acceptance or delivery authority.

#### Scenario: Consume an exact verified component
- **WHEN** the authorized producer publishes a verified component and an isolated consumer requests its exact compatible pin
- **THEN** the consumer receives the verified bytes and provenance and an identical publication retry preserves the revision without changing any approvals

#### Scenario: Reject unsupported reuse
- **WHEN** a draft, wrong hash, stale interface, missing dependency, revoked grant or conflicting predecessor is presented
- **THEN** the host refuses the affected operation before consumption or publication without replacing existing history

### Requirement: Hold affected consumers
The registry SHALL bind consumers to explicit revisions, invalidate transitive dependents on replacement, preserve unrelated checks and distinguish historical inspection from current eligibility across restart.

#### Scenario: Replace a skeleton
- **WHEN** a skeleton revision changes under an animation and downstream binding
- **THEN** affected consumers are held with a reason, independent texture checks remain usable and only explicitly reverified revisions restore eligibility

#### Scenario: Recover without stale authority
- **WHEN** the host reopens old history or encounters damaged or unsupported state
- **THEN** authorized intact history remains inspectable without restoring obsolete pins, and incompatible state stops reuse without mutation

### Requirement: Bound unresolved exchanges
The host SHALL limit discussion attempts for an authorized pinned question across sessions. At the configured bound it MUST provide a durable summary identifying the issue, participants, pins and escalation authority and prevent further discussion calls.

#### Scenario: Persistent disagreement
- **WHEN** repeated unresolved answers reach the limit and a replacement session resumes
- **THEN** the same escalation is available without another call or a change to unrelated assignments

#### Scenario: Resolution or interruption
- **WHEN** an exchange resolves early or the host loses a pending result
- **THEN** a resolved question stops discussion and an uncertain attempt cannot be replayed automatically
