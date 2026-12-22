# Spec Delta

## MODIFIED Requirements

### Requirement: Recovery reconciles durable execution effects
The coordinator SHALL persist operation identity and inputs before applying patches or starting verification. Recovery SHALL reconcile filesystem state, operation records, locks, and checkpoint state before resuming. It SHALL NOT duplicate patch application, reuse mismatched evidence, or blindly clear locks held by live processes. A trusted worker MUST validate the original run, revision, candidate, current grants and exclusive lease before continuing. Unproven effects MUST remain waiting for reconciliation.

#### Scenario: Crash after patch application
- **WHEN** execution restarts after a patch was applied but before its completion record was written
- **THEN** recovery recognizes or restores that application before proceeding instead of applying it again

#### Scenario: Crash while Unity is still running
- **WHEN** a coordinator restarts while its prior verifier process may remain active
- **THEN** it reconciles process ownership and waits or performs controlled cleanup before another verification starts

#### Scenario: Two reconnects at an effect boundary
- **WHEN** a worker exits before dispatch, after a Git effect or before publication of verification evidence and two fresh processes reconnect in sequence
- **THEN** proven effects appear once, results match the uninterrupted candidate and accounting after reconciliation, and ambiguous operations remain visible without assumed success

#### Scenario: Rival or stale worker
- **WHEN** a live lease, changed contract, mismatched evidence or revoked authority prevents re-entry
- **THEN** the requester cannot advance work, spend, overwrite a candidate or displace the live owner

#### Scenario: Review or terminal interruption
- **WHEN** a worker reconnects while awaiting review or after cancellation or completion
- **THEN** the recorded decision boundary survives, changed candidates need new review and no terminal effect repeats

## ADDED Requirements

### Requirement: Continue authorized work independently of the interface
A trusted worker SHALL checkpoint eligible work across interface loss and stop at a decision, resource or authority boundary. Observation MUST leave execution records, resources and sessions unchanged.

#### Scenario: Disconnect and inspect
- **WHEN** the interface closes during eligible work and an observer queries progress twice
- **THEN** the worker can advance without chat history and neither query publishes progress, acquires execution ownership nor triggers work

#### Scenario: Missing host or incomplete evidence
- **WHEN** a trusted host is unavailable or required evidence is absent, corrupt or unsupported
- **THEN** the observer sees the reason and required next action without a substitute host, dispatch or implied completion

### Requirement: Recover only owned execution resources
The worker SHALL preserve the last verified candidate and user sessions. It MUST restore only proven isolated state and defer work when required resources are unavailable.

#### Scenario: Missing managed checkout
- **WHEN** an owned worktree disappears and the exact authorized revision and required inputs remain recoverable
- **THEN** the worker restores a verified isolated copy on a short path without altering user files or unrelated worktrees

#### Scenario: Conflicting checkout
- **WHEN** checkout ownership, uncommitted data or candidate identity is uncertain
- **THEN** restoration stops for review with the conflicting files and references intact

#### Scenario: Verifier unavailable
- **WHEN** a verifier crashes or memory is insufficient
- **THEN** the worker reconciles the owned session, queues eligible heavy work until safe and consumes no defect attempt or contract cycle for the outage

### Requirement: Separate local retry from paid replacement
Recovery SHALL distinguish proven completion, proven non-dispatch and unresolved usage. Every fresh paid replacement MUST have current explicit authority, a distinct identity and affordable capacity including final review. Settlement alone MUST NOT resume work.

#### Scenario: Known local effect
- **WHEN** evidence proves a completed operation or an authorized repeatable local step that never started
- **THEN** the worker reuses the result or performs the eligible step within its bound without a duplicate charge

#### Scenario: Unknown paid result
- **WHEN** a provider result is lost or an old reservation lacks a usable binding
- **THEN** the full hold persists and affected dispatch waits for owner reconciliation without automatic replay, fallback or renewal

#### Scenario: Distinct replacement
- **WHEN** a reconciled unusable result receives separate replacement authorization
- **THEN** one new request may use the unchanged approved inputs only within all limits, retaining previous consumption and review protection
- **AND** a duplicate authorization, changed inputs or insufficient capacity cannot trigger another send

### Requirement: Resume targeted repair
The worker SHALL retain the original evidence and route each finding to its authorized owner with bounded diagnostic expansion, attempt history and blocking rechecks.

#### Scenario: Mixed findings
- **WHEN** a restart exposes test, implementation, asset, contract and infrastructure findings
- **THEN** eligible repairs reach only responsible units, frozen changes return to the Architect and infrastructure issues enter operational recovery without unit blame

#### Scenario: Repeated identical failure
- **WHEN** the same finding recurs across a restart
- **THEN** repair preserves its configured escalation bound and last verified revision, and successful repairs still require affected verification, final gates and human acceptance

### Requirement: Select an eligible route before dispatch
The host SHALL prefer sufficient deterministic tools, then approved subscription capabilities matching the task, evidence, risk and reasoning effort. It MUST recheck quota, authority, destination and protected capacity before dispatch and default credit overages off.

#### Scenario: Standard work and escalation
- **WHEN** a tool suffices, a standard Coder qualifies or a higher effort is justified and authorized
- **THEN** the least costly eligible route is recorded with its reason and estimate while independent Judge constraints remain enforced

#### Scenario: Unavailable subscription
- **WHEN** quota is exhausted or eligibility cannot be established
- **THEN** independent authorized tool work can continue and affected work waits or uses a separately approved eligible subscription without local AI, hidden escalation, unapproved endpoints or paid fallback
