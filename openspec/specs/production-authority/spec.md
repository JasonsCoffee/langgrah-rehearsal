# production-authority Specification

## Purpose

Keep delegated production within human-approved boundaries and make each decision, refusal and intervention auditable without exposing restricted content.

## Requirements

### Requirement: Route decisions to the authorized actor
The engine SHALL identify the authenticated actor, delegated scope, revision and deciding authority for each action. It MUST deny any action outside that authority, preserve frozen boundaries and identify the decision needed to unblock affected work.

#### Scenario: Private and protected edits
- **WHEN** an implementation worker proposes an owned private edit and edits to frozen tests or another unit's outputs
- **THEN** only the eligible private edit may proceed and protected content stays unchanged

#### Scenario: Cross-boundary decision
- **WHEN** a worker requests a domain convention, a shared interface change or a product scope change
- **THEN** the requests go respectively to the authorized specialist planner, Architect and human without amending the contract through a message

#### Scenario: Refusal or absent authority
- **WHEN** the responsible authority refuses or no valid decision exists
- **THEN** the affected effect stays blocked with a reason, no direct implementation fallback occurs and independently authorized work may continue

### Requirement: Enforce standing grants at the point of effect
A standing grant SHALL identify its issuer, actor, permitted operations, affected scope and revision, resources, limits, destinations and validity conditions. The engine MUST check current authority before reservation and dispatch, persist revocations and reject stale, conflicting or unverifiable grants after restart.

#### Scenario: Reuse followed by revocation
- **WHEN** two eligible assignments use a grant and the owner revokes it before a third
- **THEN** the third consumes no new allowance and cannot dispatch, earlier receipts remain intact and a separately authorized assignment proceeds

#### Scenario: Revocation with an outstanding operation
- **WHEN** authority is withdrawn after reservation or while a request might be in flight
- **THEN** no further unauthorized effect starts, confirmed usage is charged once, unresolved usage stays held and only confirmed non-dispatch releases unused capacity

#### Scenario: Changed scope after restart
- **WHEN** a resumed request changes actor, operation, resource, destination or revision, exceeds a limit or presents an expired grant
- **THEN** dispatch and new spending are denied until independently valid authority exists

### Requirement: Authorize disclosure separately
The engine SHALL verify the actual recipient, allowed data categories and usage rights for all outbound material before transmission, independently of provider availability. It MUST withhold unauthorized content and record a reason without copying private payloads or credentials into the audit.

#### Scenario: Allowed code and restricted capture
- **WHEN** approved code is sent to an authorized endpoint and a later request includes a prohibited capture or lacks usage rights
- **THEN** the transport receives only the authorized code request and the denied request exposes no restricted bytes

#### Scenario: Provider fallback or missing evidence
- **WHEN** routing selects a different endpoint or required evidence cannot be verified for this recipient
- **THEN** the affected request stops before transmission and the audit identifies the missing permission or evidence without revealing content

### Requirement: Bind human decisions to candidate and effect
The engine SHALL bind each decision to authenticated human identity, decision type, exact candidate and relevant input revisions, evidence and explicit deferred limitations. All required decisions MUST be present for accepted completion. Transfer, merge, push and release each require separate authority.

#### Scenario: Visual approval only
- **WHEN** a human approves the visual presentation while deferring a limitation on a candidate requiring behavior approval too
- **THEN** the visual decision and limitation remain inspectable while behavior approval, accepted completion and downstream effects remain ungranted

#### Scenario: Changed candidate or evidence
- **WHEN** candidate content, requirements or relevant evidence changes after approval
- **THEN** the previous decision remains historical and cannot authorize the revised candidate

#### Scenario: Separate downstream permission
- **WHEN** an accepted candidate has explicit transfer permission for one destination
- **THEN** that permission applies only to that transfer and confers no merge, push or release authority

### Requirement: Apply human steering to affected work
The engine SHALL distinguish status questions, scoped pauses, cancellation, resumption and changed scope. It MUST reconcile outstanding effects, retain compatible work and recheck authority before further action. A scoped intervention MUST preserve independent authorized work while a run-wide cancellation stops all new dispatch.

#### Scenario: Status and pause
- **WHEN** a human requests status and then pauses one branch
- **THEN** the question changes no execution state and the pause prevents new dispatch for that branch and work dependent on its blocked outputs

#### Scenario: Cancellation during a request
- **WHEN** a dependent unit is cancelled with an outstanding request
- **THEN** new work on the cancelled unit stops, usage and receipts survive restart, late output cannot silently enter the candidate and independent authorized work continues

#### Scenario: Scope change or resume
- **WHEN** the human changes scope or requests resumption
- **THEN** affected actions wait for reconciliation and current contract and grant checks without automatically renewing spending or approval

### Requirement: Isolate independent review
The engine SHALL select a separate read-only review session with a different Judge model from the Coder. It MUST expose only authorized original evidence, criteria, specification and candidate material without coder notes or authorship cues. Record reviewer identity, routing reason, evidence references and access outcomes separately from the reviewer's input.

#### Scenario: Self-review or mutation
- **WHEN** a contributor attempts to review its own work, the same model is routed under another alias or a Judge tries to edit tests or outputs
- **THEN** the prohibited action is denied, the candidate and tests remain unchanged and no invalid sign-off is accepted

#### Scenario: Reviewer-access audit
- **WHEN** an independent Judge is assigned a review containing a restricted evidence reference
- **THEN** the authorized packet excludes restricted content and author cues, missing mandatory evidence blocks review and the audit explains the route and denial without disclosing the payload

#### Scenario: Recommendation has limited authority
- **WHEN** an independent Judge recommends readiness
- **THEN** the recommendation cannot grant human acceptance, change scope or authorize further spending or delivery

### Requirement: Authorize writes on verified successors

The framework SHALL permit a new write base only under explicit independent successor authority tied to an active original grant. It MUST prove the exact repository, integration lineage, run, contract, actor, unit, stage, owned path, expected dependency revisions, verified outputs and frozen inputs. It MUST preserve the original scope, expiry, revocation and cumulative limits.

#### Scenario: Verified dependent writer
- **WHEN** an authorized producer advances the integration base and its exact output passes the required checks for the dependent unit
- **THEN** a matching successor authorization permits only the named dependent write at that verified commit and records both the original grant and the proof used

#### Scenario: Refactor after passing work
- **WHEN** the same unit has a verified Green snapshot and explicit authority for a nonempty refactor at that exact successor
- **THEN** the scoped edit consumes the same allowance and requires fresh verification before completion

#### Scenario: Absent authorization or invalid lineage
- **WHEN** only an ordinary exact-base grant exists or a successor has an unverified parent, unrelated change, stale dependency, missing result, different destination or changed frozen input
- **THEN** the affected request stops before new reservation or dispatch with a reason and no write occurs

#### Scenario: Parallel integration
- **WHEN** an independent sibling integrates after two workers start from one approved snapshot
- **THEN** the coordinator permits only proven compatible disjoint work under existing integration checks and blocks stale or overlapping results

#### Scenario: Authority changes during execution
- **WHEN** authority expires, is revoked or loses its evidence after reservation, during dispatch or before integration
- **THEN** the next unauthorized effect stops, confirmed non-dispatch releases only that reservation, actual usage remains charged once and uncertain usage remains held

#### Scenario: Restart with unchanged or conflicting evidence
- **WHEN** a process reopens a successor operation after interruption
- **THEN** identical evidence resumes without duplicate spending, writing or integration, while changed proof, missing state, conflicting replay or exhausted limits prevent further effects

#### Scenario: Preserve historical policy
- **WHEN** an older run without successor authority reopens
- **THEN** its exact-base permissions and history remain readable under the original policy and it acquires no new write, spending, approval or delivery rights

#### Scenario: Verified producer finishes without a change
- **WHEN** the producer records a reasoned no-change refactor after Green and passes final verification at the unchanged commit
- **THEN** an otherwise eligible and authorized dependent proceeds on that commit with the completed refactor retained in its history, without a fabricated commit or another producer write

#### Scenario: Same revision without valid completion
- **WHEN** an earlier operation shares the base but its refactor evidence is missing, inconsistent, pending or lacks matching final verification
- **THEN** the dependent stops before reservation, dispatch or writing with a reason and the earlier accounting intact

#### Scenario: Reopen a verified no-change handoff
- **WHEN** an authorized run reopens with the identical completed no-change evidence and current dependent permission
- **THEN** the same history supports the handoff without repeating the producer call, integration or charge and without relaxing concurrent sibling checks
