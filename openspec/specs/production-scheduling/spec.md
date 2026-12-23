# production-scheduling Specification

## Purpose

Run approved work as capacity permits while protecting user sessions, verified inputs and reserved resources.

## Requirements

### Requirement: Discover operation readiness
The host SHALL determine availability per operation from current adapter evidence of tool identity, compatible version, supported commands, session mode and permission. It SHALL identify affected work and the missing prerequisite without disabling independent operations.

#### Scenario: Optional and incompatible tools
- **WHEN** one optional tool is missing and another is downgraded below its required version
- **THEN** the affected operations are unavailable with distinct reasons and independent authorized code work proceeds

#### Scenario: Capability changes while waiting
- **WHEN** a required command, permission or session mode is lost after initial discovery
- **THEN** the host rechecks before use and withholds the affected operation without a substitute invocation

### Requirement: Schedule eligible work deterministically
The scheduler SHALL select eligible work under current authorization, dependency, ownership, isolation and lease constraints. It SHALL prioritize eligible blockers and critical dependencies with a stable tie break, use no model for routine decisions and identify the reason and next authorized action for deferred work.

#### Scenario: Independent branches and integration
- **WHEN** two independent authorized workers have two slots, one exclusive verifier and a dependent integrator
- **THEN** workers overlap in separate short worktrees, verification is serialized and integration waits for passing evidence from both exact inputs

#### Scenario: Failed or stale input
- **WHEN** an input fails or a passing result belongs to an older candidate
- **THEN** integration remains blocked and an unrelated ready unit can proceed

#### Scenario: Limited slots and ambiguity
- **WHEN** one branch awaits an owner decision and eligible work competes for fewer slots
- **THEN** the decision is reported, eligible critical work takes precedence over ordinary work and replay with equal inputs gives the same selection

### Requirement: Reserve shared capacity before dispatch
The host SHALL account for CPU, GPU, memory, storage, time, queue and concurrency limits, interactive headroom, provider availability, quota and protected allowances across active reservations. It SHALL recheck before dispatch and defer work that cannot fit without consuming a defect attempt or silently changing budgets.

#### Scenario: Simultaneous heavy operations
- **WHEN** import and rendering fit separately but together exceed reserved interactive headroom
- **THEN** only one starts, the interactive probe stays within its declared limit and the other can resume after capacity returns

#### Scenario: Capacity drops mid-run
- **WHEN** memory falls or provider quota becomes insufficient after selection
- **THEN** new affected work waits without a paid call, unrelated eligible work continues and restored capacity triggers fresh assessment

#### Scenario: Competing hosts and interruption
- **WHEN** two runs request the last slot and the winner stops before confirming its effect
- **THEN** at most one claim succeeds, replay reconciles the original operation before reuse and uncertain effects are held without duplicate requests or charges

### Requirement: Protect project sessions
The host SHALL classify framework, human, shared and unknown sessions and serialize conflicting project access. Only a proven framework-owned process with current authorization for the requested action MAY be restarted or closed. Evidence SHALL identify the session, project, operation and revision or report which identity is unresolved.

#### Scenario: Occupied project
- **WHEN** a human, shared or unidentified session conflicts with verification
- **THEN** the conflicting operation waits and leaves the session, project locks and uncommitted files intact

#### Scenario: Cancellation and timeout
- **WHEN** a managed verification times out or is cancelled
- **THEN** only confirmed owned resources are released, a changed process identity prevents lifecycle actions and uncertain work waits for reconciliation

### Requirement: Enforce delegated scheduling boundaries
Configured Apply SHALL preserve planning, host, route, pinned input and authority checks before execution and resume in both supported schemas. Failure SHALL stop affected work before model dispatch or target mutation, without direct implementation fallback.

#### Scenario: Invalid delegated entry
- **WHEN** a spec-driven or superpowers target loses its host, changes route or presents stale planning or execution inputs
- **THEN** the host reports the failed prerequisite and performs no model call or target write

#### Scenario: Authorized reconnect
- **WHEN** an authorized run reconnects while waiting for resources
- **THEN** the same pending operation and reason are visible, read-only inspection has no side effects and continuation requires current authority and fresh capacity
