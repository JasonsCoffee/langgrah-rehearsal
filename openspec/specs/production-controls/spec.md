# production-controls Specification

## Purpose

Let developers change interfaces without losing the identity, limits or decisions of an authorized production run.

## Requirements

### Requirement: Report readiness in the selected worktree
The framework SHALL discover the selected Harness and game roots, protected checkouts, effective schema and delegation, registered host, provider and tool readiness and pinned inputs. It SHALL explain unavailable operations and their remedies before execution.

#### Scenario: Check either configured schema
- **WHEN** the developer inspects a spec-driven or superpowers target with a missing optional tool
- **THEN** both interfaces identify the selected worktree, protected destinations and affected capabilities and keep independent authorized work available

#### Scenario: Reject invalid delegation
- **WHEN** the host is absent, a route differs, a protected checkout is selected for output or a pinned input changes before start or resume
- **THEN** the affected operation stops with a specific remedy before model dispatch or target writes and direct coding remains unavailable

### Requirement: Share the production operation boundary
The CLI and conversational Architect SHALL use the same durable run identities, host validation and authorization decisions for equivalent requests. Switching interfaces SHALL preserve the run, contract revision, candidate where applicable, unit scope and pending operation.

#### Scenario: Change clients during work
- **WHEN** one interface starts production, the other inspects and pauses it and a fresh session requests authorized continuation
- **THEN** each client reports the same identities and next authorized action for the same snapshot and only reconciled work continues without relying on conversation history

#### Scenario: Deny stale or repeated effects
- **WHEN** a client retries an already recorded command or submits a command for stale or mismatched scope
- **THEN** proven effects are not repeated, conflicting requests are refused and uncertain effects await reconciliation without a second charge

### Requirement: Observe production without side effects
The framework SHALL provide a coherent, disclosure-safe status and usage view including activity, evidence references, blocked units, remaining capacity, required actor and next authorized action. Routine setup, scheduling, observation, accounting, evidence collection and recovery classification SHALL require zero model calls.

#### Scenario: Observe while the worker owns the lease
- **WHEN** either client requests progress, usage or contract details twice while work is active
- **THEN** observation acquires no execution ownership, sends no worker request and leaves execution records, grants, charges, files and sessions unchanged

#### Scenario: Explain waiting and unavailable evidence
- **WHEN** resources are insufficient, a human decision is pending or required records are stale, missing or inconsistent
- **THEN** the report distinguishes the reason and recovery action from active work or completion and identifies unavailable figures without inventing remaining quota

#### Scenario: Reconnect after authorized production
- **WHEN** a synthetic run reaches independent review and a fresh client reads the run
- **THEN** both interfaces reconcile the same allowed worker and review calls, reservations and evidence, with zero manual shell intervention during the run and no routine model calls

### Requirement: Present milestone decisions
Before production the framework SHALL summarize inventory, exclusions, consequential questions, creative needs, dependencies, estimates, risks and destinations. It SHALL expose the proposed contract on demand, proceed silently within standing authority and request one scoped decision when the approved envelope is exceeded.

#### Scenario: Inspect ordinary work
- **WHEN** the developer inspects a proposed milestone and standing authorization covers the selected work
- **THEN** both interfaces can show its contract and remaining capacity and ordinary steps proceed without repeated approval prompts

#### Scenario: Surface one material scope increase
- **WHEN** a proposed expansion affects one branch and the developer reconnects before resolving it
- **THEN** both interfaces expose the same single decision, affected outputs, options, cost and remaining allowances while independent authorized work can finish

### Requirement: Respect intervention and acceptance boundaries
The framework SHALL apply authenticated steering to the affected work and its dependents, preserve compatible outputs and require current authority after reconciliation. It SHALL keep candidate acceptance separate from each delivery or publication grant.

#### Scenario: Pause and resume
- **WHEN** a developer pauses a unit with an outstanding request and later requests continuation from another interface
- **THEN** new dependent dispatch stops, the original request is accounted for and continuation requires reconciliation, current grants and available resources

#### Scenario: Change scope or cancel
- **WHEN** the owner changes scope or cancels work
- **THEN** ordinary resume cannot lift the hold, changed work requires revised authority, and run-wide cancellation prevents new dispatch while preserving existing evidence

#### Scenario: Keep acceptance specific
- **WHEN** a human accepts one candidate and a client requests a different candidate or a transfer, merge, push or release
- **THEN** the original acceptance grants none of those actions and each effect requires its own matching authorization
