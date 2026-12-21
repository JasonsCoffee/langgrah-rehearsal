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
