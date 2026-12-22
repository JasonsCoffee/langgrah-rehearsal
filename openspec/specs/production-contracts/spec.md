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
