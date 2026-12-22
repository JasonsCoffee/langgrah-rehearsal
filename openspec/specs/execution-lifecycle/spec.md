# execution-lifecycle Specification

## Purpose

Expose reliable execution progress and recoverable outcomes while ensuring only
the exact human-accepted candidate can complete the delivery lifecycle.

## Requirements

### Requirement: Architect can observe execution without controlling it
The coordinator SHALL publish an atomically replaced status snapshot and ordered progress records under .agent/runs/<run_id>/. Records SHALL identify run, contract, sequence, time, per-unit stage/state, attempts, and active verification snapshot. Heartbeats SHALL distinguish activity from stale status without implying success.

#### Scenario: Parallel units occupy different stages
- **WHEN** one unit is coding, another waits for verification, and another is refactoring
- **THEN** status reports all three independently instead of presenting a misleading single TDD stage

#### Scenario: Progress stops arriving
- **WHEN** a heartbeat becomes stale
- **THEN** the Architect treats the status as unknown or interrupted rather than accepted completion

### Requirement: Recovery reconciles durable execution effects
The coordinator SHALL persist operation identity and inputs before applying patches or starting verification. Recovery SHALL reconcile filesystem state, operation records, locks, and checkpoint state before resuming. It SHALL NOT duplicate patch application, reuse mismatched evidence, or blindly clear locks held by live processes. Before resuming, trusted workers MUST verify the original run, revision, candidate, current grants and exclusive lease. Unproven effects MUST await reconciliation.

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

### Requirement: Budgets survive revisions and recovery
Model usage, failed attempts, regressions, and cycle consumption SHALL remain durable across restart, human review, and ownership migration. Exhaustion SHALL stop further paid dispatch, restore safe state, and emit abandon evidence. Unknown usage after interruption SHALL be conservatively reserved or reconciled before more model calls.

#### Scenario: Unit is split after failed attempts
- **WHEN** the Architect replaces a unit with multiple units in the next contract version
- **THEN** run-level consumed resources and relevant repair history are retained rather than reset

### Requirement: Operational abort and cancellation preserve work
Operational failure and cancellation SHALL terminate execution without manufacturing unit defects. The coordinator SHALL stop or reconcile active workers, retain inspectable candidates and evidence, release only owned locks, and preserve the starting user workspace. Verification unavailability SHALL NOT consume a unit attempt or contract cycle.

#### Scenario: User cancels while a model or Unity process is active
- **WHEN** cancellation is requested
- **THEN** execution stops new dispatch, reconciles active operations, and records cancelled outcome with retained work references

#### Scenario: Tooling fails after integration has begun
- **WHEN** a later gate cannot run
- **THEN** partial agent work remains inspectable in managed workspaces while the user's starting workspace remains untouched

### Requirement: Automated success waits for human acceptance
A fully verified candidate SHALL enter awaiting_human_review instead of accepted pass. The review package SHALL identify contract/hash, candidate revision, presentation baseline, verification evidence, launch instructions, required interactions, visual references, and placeholder limitations.

#### Scenario: EditMode suite is green
- **WHEN** all automated acceptance gates pass
- **THEN** execution prepares a reviewable candidate and waits without flushing final constraints or claiming full task completion

### Requirement: Human approval is revision-specific
Only explicit human approval of the identified review candidate SHALL permit accepted pass. Approval SHALL record reviewer identity, decision, reviewed revision, and evidence references. Any change to the candidate's relevant source, tests, assets, bindings, configuration, or requirements SHALL invalidate approval.

#### Scenario: Candidate changes after approval
- **WHEN** a newer source or presentation revision replaces the approved candidate
- **THEN** the old approval cannot complete the new candidate

### Requirement: Review feedback follows the correct repair boundary
Human findings SHALL distinguish implementation violations, contract/presentation changes, and excluded placeholder polish. Implementation-only repair SHALL remain under the frozen contract if feasible; requirement or presentation revision SHALL return to the Architect. Every repaired candidate SHALL be reverified and reviewed within the retained run budget.

#### Scenario: Button violates an existing requirement
- **WHEN** the human finds a broken interaction already specified by the contract
- **THEN** the repair routes to the responsible implementation units without automatically relabeling it a contract defect

#### Scenario: Human requests another layout
- **WHEN** feedback requires changing a frozen layout or binding
- **THEN** execution returns the finding for Architect revision and a new contract version

#### Scenario: Candidate is not runnable
- **WHEN** automated execution ends with failed compilation or unresolved contract defects
- **THEN** it emits its normal failure result rather than requiring an impossible visual review

### Requirement: Accepted completion preserves provenance
After human approval the Architect SHALL perform planning-level reconciliation before archive. Only accepted completion SHALL flush provenance-backed learned constraints into the managed AGENTS.md block, preserving unrelated content and the existing deduplication/archive policy. Execution SHALL never push or merge into mainline automatically.

#### Scenario: Rejected candidate learned a possible constraint
- **WHEN** a candidate lacks human acceptance
- **THEN** its learned statements remain evidence or hypotheses rather than final managed constraints

### Requirement: Framework verification remains offline
Framework acceptance tests SHALL exercise lifecycle, presentation protection, scheduling, and repair with fake agents/adapters/transports and no network or Unity installation. Real Unity validation SHALL be a separately identified integration milestone, not a prerequisite for the framework test suite.

#### Scenario: Developer runs the framework suite without Unity
- **WHEN** offline acceptance checks execute
- **THEN** no provider key, network service, Unity installation, or game project is required

### Requirement: Verification requests are independent of editor-control transport
Each request SHALL identify run, contract/hash, candidate, presentation baseline, coding profile, host profile, test selection, and request ID. The worker SHALL correlate all completion evidence to those inputs. Editor-control polling SHALL remain internal to a blocking verification call and SHALL NOT replace it with event-driven graph execution.

#### Scenario: Worker receives an unrelated result file
- **WHEN** a prior test report has a different request ID or candidate identity
- **THEN** the worker rejects it rather than returning a pass for the current request

### Requirement: Editor identity and reload recovery are verified
Before editor operations the worker SHALL validate health and exact target project identity using bounded endpoint discovery. After refresh or Domain Reload it SHALL rediscover identity and reconcile request state. Unreachable or mismatched editor instances SHALL produce operational failure rather than unit blame or unapproved editor/package installation.

#### Scenario: Another editor answers at the expected port
- **WHEN** the endpoint is healthy but reports another project
- **THEN** the worker refuses to operate on that editor

#### Scenario: Domain Reload loses in-memory task state
- **WHEN** the editor restarts its Bridge and the previous task ID disappears
- **THEN** the worker checks durable request evidence and editor state before deciding whether a safe retry is possible

### Requirement: Editor commands cannot imply test success
The worker SHALL distinguish command submission, nested command outcome, compilation readiness, test completion, and test pass. Durable completion evidence SHALL include discovery/execution results and request provenance. A successful menu invocation or Bridge task SHALL NOT alone satisfy any acceptance gate.

#### Scenario: Menu command returns before test callbacks finish
- **WHEN** the editor reports that a test menu command executed successfully
- **THEN** the worker continues waiting for the matching test completion evidence within a bounded timeout

#### Scenario: Bridge task succeeds with an inner error
- **WHEN** the transport reports task success but its command result reports an error
- **THEN** the worker handles that error and does not mark the test stage passed

### Requirement: Editor control remains worker-scoped
Only authorized preparation tooling or the verification worker SHALL access editor mutation commands for its assigned workspace. Coding units SHALL NOT receive broad Bridge/menu access. Missing test capabilities SHALL be added through owned game-local editor/test integration rather than modifying shared Bridge/package source.

#### Scenario: Unit attempts arbitrary editor actions
- **WHEN** a coding unit requests scene modification or a host-wide generation menu through the Bridge
- **THEN** the execution boundary rejects the action instead of forwarding unrestricted editor control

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

### Requirement: Leaving a stopped checkpoint requires a matching decision
Every execution entry point SHALL verify the prior stop, its authorized successor and consistent active or archived result evidence before resuming. Existing archives, operational proof and retry authority MUST be checked before ledger recovery. A saved stage or general execution grant alone MUST NOT authorize a transition. Missing or contradictory proof MUST preserve the checkpoint, results, approvals, workspaces and accounting, prevent service entry and identify the reconciliation needed.

#### Scenario: Operational stage changed without reconciliation
- **WHEN** only the saved stage changes from ended to the interrupted preparation stage under a valid lease and ordinary stage grant
- **THEN** the worker waits for operational proof without invoking preparation, recovering the ledger or altering evidence

#### Scenario: Pending review changed to a work stage
- **WHEN** a checkpoint awaiting human review is changed to repair, rework or finalization without a matching authenticated decision
- **THEN** no service starts, no approval is inferred and the original result remains available for review

#### Scenario: Evidence belongs to a different transition
- **WHEN** a decision or result conflicts with the run, contract revision, candidate, stopped operation, evidence or proposed successor, or the current grant has been revoked
- **THEN** the worker refuses the transition without consuming a grant, overwriting evidence or dispatching work

#### Scenario: Authorized operational recovery
- **WHEN** current authority and verified reconciliation cover the exact interrupted operation and candidate
- **THEN** only that operation's authorized continuation can proceed, preserving earlier charges and completed effects

#### Scenario: Authenticated review selects the successor
- **WHEN** an authorized reviewer issues a valid decision for the exact reviewed evidence and candidate
- **THEN** implementation feedback permits repair, contract feedback permits rework and acceptance permits finalization, each subject to existing gates and excluding the other successors

#### Scenario: Crash during authorized result retirement
- **WHEN** two fresh workers reconnect in sequence after interruption before or after archival, active result removal, retirement marker clearance or pending operation publication
- **THEN** consistent decision and result evidence permits continuation with the same effects, history and accounting as an uninterrupted control, without a repeated decision or duplicate service effect

#### Scenario: Incomplete history or final outcome
- **WHEN** historical records lack sufficient transition proof or a checkpoint attempts to restart a cancelled, abandoned, reworked or completed invocation through ordinary resume
- **THEN** history stays readable and the worker refuses further execution through that path without fabricating proof or changing the outcome

#### Scenario: Missing or invalid proof with an open reservation
- **WHEN** an operationally stopped run has an active reservation and the recovery request is absent or the supplied evidence differs from its approved digest
- **THEN** the worker identifies the missing or invalid proof, leaves both the run budget and shared ledger byte-identical, and publishes no decision or service work

#### Scenario: Retry permission denied with valid evidence
- **WHEN** inspection of the stop is allowed and the proof matches but permission for the interrupted stage is denied
- **THEN** the worker reports the authority boundary before any ledger recovery, keeps the active reservation unchanged and neither consumes a grant nor dispatches work

#### Scenario: Authorized reconciliation finds uncertain usage
- **WHEN** retry authority and evidence are valid but recovery cannot establish whether a reserved request was sent
- **THEN** the full hold remains, uncertainty is recorded once and repeated reconnects wait for owner reconciliation without a transition decision, replacement request or service entry

#### Scenario: Authority or evidence changes after reconciliation
- **WHEN** authorized accounting recovery completes but permission or evidence becomes invalid before the successor starts
- **THEN** the worker retains verified accounting, refuses successor entry and requires fresh authorization and matching proof before continuing

#### Scenario: Conflicting archive before accounting
- **WHEN** an operational stop has an active reservation and the archive for that step is unreadable, malformed or differs from the stopped result
- **THEN** recovery identifies the archive conflict before any ledger recovery or owner consent, leaving both ledgers, pending writes and stop records byte-identical

#### Scenario: Conflicting archive with clear accounting
- **WHEN** accounting permits work and an operational retry or authenticated review encounters a conflicting archive for the current stop
- **THEN** the original stop and review remain intact without new proof, transition, successor checkpoint or service entry

#### Scenario: First retirement and exact reuse
- **WHEN** no archive exists yet or an existing archive matches the complete stopped result for this run, contract version and step
- **THEN** ordinary authority and accounting checks still apply, unresolved usage remains fully held and an eligible continuation retires the result once without overwriting an exact archive or using a different version's record

#### Scenario: Archive changes during recovery
- **WHEN** a conflict appears during a callback or after authorized accounting but before the decision is published
- **THEN** the worker stops before the next recovery write, retains any verified charges and conflicting evidence, and requires reconciliation before a successor can enter
