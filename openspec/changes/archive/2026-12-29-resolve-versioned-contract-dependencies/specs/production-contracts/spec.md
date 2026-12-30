# Spec Delta

## ADDED Requirements

### Requirement: Preserve immutable contract dependencies per version

For snapshot-enabled publication the framework SHALL bind the exact contract bytes, predecessor, project and feature identity, contract version and each referenced specification, environment, presentation and coding profile to an immutable private record before reporting success. Each reference SHALL retain its role, portable relative path and verified digest. Repeated publication MUST preserve historical bytes and reject conflicting bindings.

#### Scenario: Reused filenames across revisions
- **WHEN** the specification changes at the same path and the environment stays identical
- **THEN** each version resolves its own specification and both preserve independent environment references even if the bytes are shared

#### Scenario: Interrupted or competing publication
- **WHEN** publication stops before completion or two publishers claim the same enrolled version
- **THEN** partial records remain ineligible, identical retries converge and conflicting bytes cannot replace committed history

### Requirement: Recover existing revisions from authenticated originals

The framework SHALL admit missing historical snapshots only through a trusted, authorized import that validates each original against the enrolled contract chain and its exact dependency digests. Import MUST preserve existing records, reviews, usage and runtime files.

#### Scenario: Restore an existing four-cycle history
- **WHEN** an authorized operator supplies all four authentic originals with different specifications and changed fourth-cycle profiles
- **THEN** recovery produces independently readable version records without model dispatch or renewed acceptance

#### Scenario: Reject untrusted recovery
- **WHEN** any source is missing, foreign, aliased, outside its approved root, changed or inconsistent with a predecessor
- **THEN** recovery blocks with the affected version and dependency identified and grants no permission to proceed
