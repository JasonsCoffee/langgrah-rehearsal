# playable-review Specification

## Purpose

Give developers a shared, permission-aware way to inspect playable revisions, try the exact build, request targeted changes and decide from current evidence.

## Requirements

### Requirement: Share review state across clients
The visual workspace and CLI SHALL expose the same authorized run, contract, candidate, activity, usage, history, blockers, pending decisions and permitted next actions for a given observation. Passive inspection SHALL initiate no production, launch, decision or model request.

#### Scenario: Reconnect during work
- **WHEN** the developer switches from CLI to workspace and reconnects after a host restart
- **THEN** both clients identify the same durable state or flag a changed revision and require refresh before acting

#### Scenario: Inspect capacity without inference
- **WHEN** a developer browses status while a worker holds a lease and subscription telemetry is missing
- **THEN** both clients distinguish remaining allocation from unknown provider quota without acquiring the worker lease or consuming model calls

#### Scenario: Lose the authorized route
- **WHEN** the planning worktree, delegation policy or registered host no longer matches the run
- **THEN** both clients withhold protected content and actions and show a safe remedy without falling back to direct execution

### Requirement: Inspect original evidence in context
The workspace SHALL support authorized asset browsing, side-by-side revision and reference comparison, resolution selection and time-aligned motion playback with traceable identities, checks and limitations. Authorized users SHALL be able to inspect one explicitly selected, pinned archived review through the workspace and CLI under current disclosure rights. Archived inspection SHALL be read-only. Inspection and each archived media read SHALL verify the complete pinned capture session.

#### Scenario: Compare two revisions
- **WHEN** the developer selects an asset, two candidates and a captured resolution, then changes resolution and steps through motion
- **THEN** each view identifies the applicable original, target, locale, revision, dimensions and sample time and exposes measured differences for compatible views

#### Scenario: Identify missing or incompatible evidence
- **WHEN** a requested resolution, sample or matching reference is absent, corrupt or incompatible
- **THEN** the view marks the affected comparison unavailable and does not present resized, interpolated or mismatched content as verified evidence

#### Scenario: Revoke access during inspection
- **WHEN** authority for a previously visible asset or dependency expires before a subsequent request completes
- **THEN** the host denies further disclosure including cached media and gives a diagnostic without private paths or restricted content

#### Scenario: Inspect an archived review after restart
- **WHEN** the active change has been archived and an authorized operator selects the exact archived revision with matching evidence
- **THEN** both clients identify the same historical review, original media and decision history after restart without modifying records or invoking workers or models

#### Scenario: Reject archive effects
- **WHEN** an archived session requests launch, steering, approval, deferral, rejection, reconciliation or delivery, including a replay of an active request
- **THEN** the host refuses the effect even with broader active grants and leaves process, operation and decision records unchanged

#### Scenario: Lose or substitute the archive
- **WHEN** a selected archive, its dependencies or disclosure rights become unavailable, ambiguous, unauthorized or inconsistent
- **THEN** affected reads and media are denied with a safe remedy and neither client switches to another source or exposes cached content

#### Scenario: Lose the active route with a matching archive present
- **WHEN** a live route disappears while an otherwise valid archive exists
- **THEN** the live session stops and only a separately authorized inspection can reopen the archive

#### Scenario: Change a companion after successful inspection
- **WHEN** a raw frame or measurement changes after opening the archive while the receipt and selected image remain unchanged
- **THEN** inspection and affected media requests refuse disclosure, including repeat requests for previously displayed frames, with no private paths or protected bytes in the error

#### Scenario: Request a frame without prior inspection
- **WHEN** an authorized client directly requests an original from a session whose file inventory differs from its receipt or cannot be verified
- **THEN** the request returns no original or substitute even if the selected image still matches and regardless of approval readiness

#### Scenario: Lose integrity during retrieval
- **WHEN** the capture matches at the start of retrieval but a dependency no longer matches at the final check before disclosure
- **THEN** the host withholds the response bytes and a subsequent read requires fresh validation

#### Scenario: Replay intact historical frames
- **WHEN** an authorized operator retrieves unchanged baseline and revised frames repeatedly and after restart
- **THEN** both clients retain matching review identities and the workspace displays the exact requested originals with working motion controls and no new decisions or production effects

### Requirement: Launch a verified candidate for guided review
The framework SHALL require an explicit authorized launch of the selected runnable revision and present guided steps, observed outcomes, target-specific limits, unresolved risks and reproduction instructions.

#### Scenario: Try the selected build
- **WHEN** the reviewer launches a current candidate
- **THEN** the host verifies its complete build identity and records the actual session while the guide distinguishes preview, confirmation, cancellation and restart outcomes on each required target

#### Scenario: Withhold unsafe or repeated launch
- **WHEN** a build dependency changes, launch permission is absent or an earlier launch request is replayed
- **THEN** no additional process starts and the reviewer sees a denial or the matching existing receipt

#### Scenario: Preserve uncertainty
- **WHEN** a required interaction is inconclusive or only one required host has passed
- **THEN** the unresolved step remains visible and readiness stays blocked pending authorized evidence on that host

### Requirement: Route revision requests by impact
The framework SHALL preserve the reviewed revision, explain affected work and invalidate dependent results and decisions before a successor can qualify.

#### Scenario: Enlarge the character with planted feet
- **WHEN** the owner requests a larger character with unchanged foot position
- **THEN** the successor demonstrates increased visible size and stable foot anchors within approved tolerances, renews framing, motion and dependent checks, and preserves unrelated logic by hash without redispatch

#### Scenario: Widen the impact
- **WHEN** a shared input changes or a dependency is unresolved
- **THEN** the review identifies each newly affected consumer or uncertainty, blocks unsupported reuse and leaves compatible independent work available

### Requirement: Decide separately on the current revision
The framework SHALL retain independent assessment and distinct authenticated human behavior and visual outcomes bound to the exact candidate, evidence, scope and limitations. Review SHALL confer no task reconciliation, transfer, merge, push or release authority. Both approval recording and completion SHALL require current mandatory checks and a valid favorable independent assessment even when the reviewed identity is unchanged.

#### Scenario: Record owner choices
- **WHEN** the owner accepts, explicitly defers a permitted limitation, requests changes or rejects the direction
- **THEN** each choice records its actor, scope and consequences, a requested change routes to impact review and rejection stops that direction without erasing history

#### Scenario: Prevent premature acceptance
- **WHEN** a mandatory check or independent recommendation is missing, only one approval exists or an unauthorized deferral is attempted
- **THEN** the candidate remains incomplete and neither automated success nor a preferred ranking overrides the missing gate

#### Scenario: Reopen after material change
- **WHEN** the reviewed evidence, reference, policy or candidate changes after approval
- **THEN** the earlier record remains inspectable under current rights, stale actions fail and completion requires current checks and both decisions on the reviewed revision

#### Scenario: Withdraw eligibility before recording
- **WHEN** either approval was offered but a mandatory result or independent recommendation is withdrawn or cannot be verified before the approval takes effect
- **THEN** the host refuses the approval, retains prior records unchanged and requires a fresh observation even if the scope and evidence identifiers still match

#### Scenario: Reopen history while unready
- **WHEN** both decisions exist but current eligibility is absent or unknown on refresh, replay or restart
- **THEN** authorized history remains visible, the review is incomplete and replay neither duplicates a vote nor restores readiness

#### Scenario: Record decisions with stable eligibility
- **WHEN** the owner submits separate authorized decisions while all checks and the independent recommendation remain current
- **THEN** each operation records at most one decision, the first approval leaves the other pending and only the pair satisfies the human gate
