# framework-compatibility Specification

## Purpose

Provide a repeatable offline reference for evaluating framework changes and determining which historical records can safely be used.

## Requirements

### Requirement: Freeze the unoptimized reference
The workflow SHALL require verified source preservation and pin the reference revision, synthetic feature, input files, tests, model and tool settings, tokenizer, cache policy, budgets and acceptance criteria before optimization. It MUST distinguish simulations, actual receipts and missing evidence.

#### Scenario: Reference measurement
- **WHEN** the frozen inputs are replayed before any optimization
- **THEN** the report records separate outcomes and usage for a clean run, local diagnostic repair, oversized component, interrupted request and visual revision

#### Scenario: Unsupported or changed inputs
- **WHEN** a reference path is unavailable or a pin differs
- **THEN** the comparison marks the gap and cannot claim a pass or savings for that path

### Requirement: Offline portability and failure isolation
The regression gate SHALL run without external calls, provider credentials or installed engines, enforce adapter-defined path semantics and detect unauthorized writes.

#### Scenario: Synthetic audio stack
- **WHEN** a synthetic audio adapter runs the same case-only ownership collision under sensitive and insensitive rules
- **THEN** the paths remain distinct under sensitive rules and conflict under insensitive rules with no stack-specific core changes or imports

#### Scenario: Fault injection
- **WHEN** malformed or interrupted responses, depleted budgets, corrupt artifacts, stale revisions, forged approvals or overlapping ownership are injected
- **THEN** each case produces its frozen stop or recovery outcome with zero external requests and no unauthorized writes

### Requirement: Explicit storage compatibility
The framework SHALL publish per-artifact and per-schema read, resume and migration support, including archival-only and unsupported states, independent of the production contract cycle.

#### Scenario: Supported revisions
- **WHEN** supported old and current fixtures are inspected
- **THEN** observed permissions match the published matrix without changing the cycle

#### Scenario: Unknown or damaged record
- **WHEN** a future or truncated fixture is opened
- **THEN** an explicit diagnostic blocks execution, mutation, approval inference and budget renewal

### Requirement: Reversible migration evidence
Migration checks SHALL use hashed copies with reversible mappings and verified completion. They MUST preserve ledger identity, cycle, grants, confirmed usage, unresolved holds, receipts and acceptance links.

#### Scenario: Interrupted conversion
- **WHEN** conversion is interrupted before completion
- **THEN** the partial result cannot authorize execution and rollback restores the exact source bytes

#### Scenario: Repeated conversion
- **WHEN** migration runs twice after recovery
- **THEN** normalized outputs match, old and new evidence references resolve, no receipt or charge is duplicated and the source remains byte-identical

### Requirement: History and authority remain separate
The workflow SHALL preserve valid historical inspection without deriving current execution or delivery permission from prior acceptance.

#### Scenario: Reopen accepted history
- **WHEN** an archived change is inspected
- **THEN** the task, contract, accepted candidate, Judge review and human evidence resolve to their original identities

#### Scenario: Incompatible current state
- **WHEN** the candidate hash changes or a required provider capability disappears
- **THEN** valid history remains inspectable while resume and delivery are blocked

### Requirement: Reproducible candidate
M01 acceptance SHALL require two independent clean checkouts at the same exact candidate commit, matching normalized results, reconciled accounting, unchanged original manifests and verified rollback references.

#### Scenario: Independent reproduction
- **WHEN** each checkout installs from pins without using the original worktrees
- **THEN** both reproduce offline tests, graph discovery, documentation and policy checks, fixture outcomes and accounting comparisons

#### Scenario: Missing evidence
- **WHEN** either checkout fails, an accounting difference is unexplained or source integrity cannot be proven
- **THEN** acceptance is withheld and the report identifies the unmet gate without modifying the originals
