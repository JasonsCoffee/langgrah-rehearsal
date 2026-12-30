# production-contracts Specification

## Purpose

Turn approved design intent into reproducible production contracts with explicit specialist responsibilities, verification obligations and safe revision decisions.

## Requirements

### Requirement: Resolve eligible specialists
The framework SHALL resolve versioned specialist roles, operations, accepted input formats and verification hooks on demand within the capabilities authorized by the host.

#### Scenario: Register a synthetic discipline
- **WHEN** the host registers a compatible new discipline without editing core
- **THEN** the planner can identify its eligible planner, worker and verifier and pin their versions for the requested operation

#### Scenario: Isolate unavailable or ambiguous matches
- **WHEN** no compatible provider exists or conflicting registrations match the same request
- **THEN** the affected plan stops with a diagnostic before dispatch and an unrelated registered pipeline remains usable

### Requirement: Decompose approved playable scope
The Architect SHALL map project, module, feature, work package, contract and unit to approved source decisions and OpenSpec scope, preserving distinct playable journeys and shared deliverables.

#### Scenario: Share a foundation
- **WHEN** two approved features require the same compatible asset
- **THEN** the plan contains one producer, two consumers and a separately demonstrable journey for each feature

#### Scenario: Reject untraceable work
- **WHEN** a deliverable is orphaned or a proposal includes excluded, held, deferred or otherwise unauthorized work
- **THEN** compilation reports the affected scope and emits no executable authorization for it

### Requirement: Validate the interface graph
Each revision SHALL bind typed behavioral, spatial and asset interfaces to compatible producers and consumers, exclusive authored outputs and an acyclic integration order.

#### Scenario: Prepare parallel work
- **WHEN** engineering uses an approved placeholder while final artwork is prepared against the same bounds
- **THEN** both branches can proceed independently, the plan identifies their critical path and a single integration owner waits for both before final checks

#### Scenario: Reject unsafe integration
- **WHEN** a cycle, mismatched interface, ownership collision or concurrent scene writers are present
- **THEN** the planner identifies the conflicting nodes or outputs and blocks the affected plan before work starts

### Requirement: Size and bound assignments
The planner SHALL evaluate projected input, output, independent responsibilities, dependencies, tool capacity, verification, risk and repair history against current limits before dispatch. Changes to frozen ownership require explicit authorization. At the configured bound, the planner SHALL block identical retries after stalls, failures or truncations on one candidate regardless of labels, or after consecutive truncations across any candidates.

#### Scenario: Distinguish local and excessive demand
- **WHEN** a small cohesive change fits and a mixed unit exceeds a configured limit
- **THEN** the first can reach an authorized worker while the second identifies the limiting evidence and proposes independently testable splits or authorized reassessment before any paid call

#### Scenario: Stop repeated truncation
- **WHEN** identical truncated results or lack of progress reach the configured bound
- **THEN** another identical request is blocked, the verified candidate and charges remain intact and an actionable alternative is reported without raising ceilings

#### Scenario: Diagnostics change after approval
- **WHEN** an approved assignment reaches its bound of two stalls on the same verified candidate with different failure labels before dispatch
- **THEN** reassessment blocks the repeat before any worker call for that assignment, reports lack of progress and a concrete split, and preserves the candidate, charges and limits

#### Scenario: Mixed unsuccessful outcomes
- **WHEN** a failure, a truncation and a stall on the same candidate fill a three-attempt window for one assignment
- **THEN** changing the outcome or diagnostic within that window does not permit another identical request

#### Scenario: Respect the current window
- **WHEN** an authorized assignment fits all other limits and has fewer consecutive unsuccessful attempts on its current candidate than the bound without reaching the repeated truncation limit
- **THEN** the progress check allows dispatch and all earlier usage still counts

### Requirement: Compile deterministic production contracts
The Architect and specialist planners SHALL generate a canonical common envelope and typed instructions from approved pinned inputs. The output MUST preserve the existing runtime boundary and trace source decisions through requirements, tasks, units, outputs and evidence obligations.

#### Scenario: Reproduce and load
- **WHEN** equivalent normalized inputs are compiled twice
- **THEN** canonical bytes match for the plan and runtime contract, the existing loader accepts the contract and each unit resolves to its version, pins, owner, interfaces, dependencies, allowances and checks

#### Scenario: Refuse incomplete or altered inputs
- **WHEN** required links, reviewed tests, approved baselines, capable tools, evidence bindings or scope permissions are missing, incompatible or stale
- **THEN** affected execution stops before dispatch with an actionable reason and no fallback to unreviewed work

### Requirement: Plan compatible successors
The planner SHALL distinguish repair, recovery and revision, record compatibility reasons per affected object and use the authorized consecutive transition protocol for revisions. Repair and recovery MUST preserve the contract number and allowance window. Prior usage, holds and receipts MUST survive every path.

#### Scenario: Classify the intervention
- **WHEN** a return value is wrong, a verifier terminates or frozen requirements, tests, interfaces or ownership must change
- **THEN** the respective routes are in-scope repair, operational recovery and Architect revision, with no worker edits to frozen tests

#### Scenario: Reuse selectively
- **WHEN** only layout unit D changes in the eight-unit reference plan
- **THEN** A, B, C, E and F retain compatible hashes with zero production calls, D is revised, G is reintegrated and affected H checks are renewed with reasons

#### Scenario: Widen uncertain impact
- **WHEN** a shared input changes, a reference hash differs or dependency evidence is incomplete
- **THEN** affected consumers receive wider checks, unsupported reuse is denied and prior acceptance cannot close a changed candidate

#### Scenario: Recover one authorized transition
- **WHEN** a valid transition is interrupted after ledger update and resumed twice
- **THEN** one successor and one policy-authorized allowance window are evidenced with intact lineage and receipts, without duplicate grants or implicit live renewal

#### Scenario: Deny invalid successors
- **WHEN** the version skips, predecessor is stale, a worker remains unresolved or a test or ownership change lacks authorization
- **THEN** activation is refused and prior state and evidence remain recoverable

### Requirement: Freeze traceable verification
The Architect SHALL determine V1–V7 applicability, independently review and freeze the scenarios, checks, thresholds, rubrics, capture conditions and evidence expected for the corresponding work before production. Each exclusion MUST carry an authorized reason.

#### Scenario: Inspect the frozen plan
- **WHEN** a multidisciplinary plan is prepared for execution
- **THEN** it covers inputs, structure, behavior, perception and motion, creative assessment, integration and human decisions with source links, frozen hashes and applicable behavioral RED evidence

#### Scenario: Reject altered verification
- **WHEN** a worker edits a threshold, an author self-approves, or a required check is excluded without authorization
- **THEN** the gate blocks and retains the original obligations for review

### Requirement: Block on unsatisfied checks
The framework SHALL enforce every applicable mandatory result for the exact candidate, rerun impacted checks after repair and run the complete applicable final suite before acceptance. Human decisions remain separately authoritative.

#### Scenario: Aggregate mixed verdicts
- **WHEN** results include PASS, FAIL, BLOCKED, INCONCLUSIVE and approved NOT_APPLICABLE
- **THEN** mandatory failure, blockage, missing evidence or unresolved uncertainty prevents advancement regardless of other passes

#### Scenario: Preserve an authorized alternative
- **WHEN** the frozen plan allows manual evidence for an inconclusive automated check
- **THEN** an authorized compatible manual result can satisfy that obligation while the inconclusive record remains visible and other gates still apply

#### Scenario: Recheck before acceptance
- **WHEN** a repaired candidate passes targeted checks
- **THEN** all applicable final checks and required independent and revision-specific human decisions must still succeed before acceptance, and a placeholder pass cannot establish final visual approval

### Requirement: Prove the scope of dependency reuse
The planner SHALL restrict upstream reuse to explicitly authorized dependencies with verified predecessor output, identical current bytes and unchanged obligations. It SHALL bind the decision to the exact predecessor, current run, consecutive contracts, materialized source, affected units and attributable changes. Downstream, only one proven unchanged consumer of one revised producer SHALL qualify for provisional read-only status. Eligibility SHALL NOT authorize writes or skipped verification.

#### Scenario: Attribute a consumer-only change
- **WHEN** a reviewed revision changes planning context and a display check solely for a consumer while its separately tested formatter retains identical inputs, assignment, outputs, interfaces, authority constraints and verification obligations
- **THEN** the planner records the differences and reasons, marks only the formatter eligible for fresh verification without coding, keeps the consumer assigned for revision and renews affected checks

#### Scenario: Require complete attribution within a shared feature
- **WHEN** the two units share a feature and the host cannot prove which unit a changed check or source affects, or a shared input, linked test, dependency, ownership or interface changed for the formatter
- **THEN** reuse is denied, affected verification widens and a scope that forbids the necessary coding returns for planning before unauthorized work

#### Scenario: Reject unsupported claims
- **WHEN** a caller supplies only a unit list, a passing test, an unverified digest, an unrelated predecessor or stale permission
- **THEN** the planner refuses the claimed reuse and leaves historical authority, usage, holds and evidence intact

#### Scenario: Preserve ordinary planning
- **WHEN** no scoped reuse is requested
- **THEN** existing successor classification, transition and verification rules remain in force

#### Scenario: Attribute an upstream revision
- **WHEN** authenticated rework identifies the exact reviewed parent, changed producer, unchanged consumer and a stable interface
- **THEN** the planner permits a pending consumer only with identical consumer bytes, ownership, dependency edge and behavioral obligations, verified prior evidence and attributable changes to inputs, localized expectations and checks
- **AND** it binds old and new hashes and requires fresh verification after producer integration

#### Scenario: Reject unproven preservation
- **WHEN** the consumer changes, tests weaken, the dependency graph differs or changed inputs have ambiguous effects
- **THEN** planning blocks before dispatch without creating consumer write authority

### Requirement: Admit a bounded post-review contract version
The framework SHALL enforce a trusted owner-authorized consecutive successor ceiling consistently through planning, admission, execution, restart and Verify. The default SHALL remain three. Every fourth-cycle Verify SHALL authenticate the current owner grant for the exact run, reviewed predecessor, revision evidence and successor inputs independently of numeric limits.

#### Scenario: Approved fourth contract
- **WHEN** a current grant binds the owner, reviewed third contract and candidate, rework evidence, successor run, authorized inputs, expiry and fourth-version bound
- **THEN** the same deterministic fourth contract can be compiled, published, reopened and verified against its predecessor without resetting lineage, attempt history or resource limits
- **AND** the grant alone permits no spending, writes or acceptance

#### Scenario: Refuse unsupported version changes
- **WHEN** authority is missing, stale, revoked, supplied by a worker, for another candidate or used for a skipped version or fifth cycle
- **THEN** admission fails before effects and preserves prior evidence and budgets

#### Scenario: Revoke authority after acceptance
- **WHEN** independent review and human acceptance are complete but the fourth-cycle grant has expired, been revoked or cannot be authenticated
- **THEN** standalone Verify and verification after restart refuse the current pass even if all saved records agree
- **AND** prior decisions, evidence, reservations and usage are preserved

#### Scenario: Reject substituted authority
- **WHEN** the supplied grant belongs to another project, run, third contract, reviewed parent, owner revision, evidence set or successor bundle
- **THEN** Verify rejects it even with a matching version number and a valid grant for that other scope

#### Scenario: Reopen the authorized successor
- **WHEN** the trusted host reopens the exact published inputs with a current grant after authorized task reconciliation
- **THEN** Verify accepts the otherwise valid completion with the original reviewed parent and task coverage without replaying model calls

### Requirement: Validate compiler references for downstream reuse

When assessing a changed producer with a preserved consumer, the planner SHALL permit only authorized digest changes to the compiler's presentation_ref and coding_profile_ref at their original canonical paths. It SHALL require valid predecessor and successor pins bound to the exact reviewed inputs, unchanged environment_ref and independent attribution of each difference to the approved producer revision. All other reuse conditions SHALL remain in force.

#### Scenario: Approved reference updates
- **WHEN** an otherwise eligible revision changes only the presentation digest, only the coding profile digest, or both with current authorization for the exact pair of plans
- **THEN** the consumer remains read-only and pending fresh verification in each case
- **AND** no write, verification pass or acceptance follows from eligibility

#### Scenario: Reject malformed or unrelated references
- **WHEN** a reference is missing, added, aliased, redirected, malformed or inconsistent with its bound content, or the environment changes
- **THEN** the planner refuses downstream reuse before dispatch even if a host asserts attribution

#### Scenario: Require exact authorization
- **WHEN** a valid reference change lacks current attribution, uses authorization for different inputs or changes consumer obligations
- **THEN** planning rejects preservation without granting consumer writes

#### Scenario: Preserve existing boundaries
- **WHEN** references stay identical, the preserved unit is upstream, or no reuse is requested
- **THEN** existing eligibility and verification rules continue to apply without a new exception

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
