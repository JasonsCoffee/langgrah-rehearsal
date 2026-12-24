# Spec Delta

## MODIFIED Requirements

### Requirement: Inspect original evidence in context
The workspace SHALL support authorized asset browsing, side-by-side revision and reference comparison, resolution selection and time-aligned motion playback with traceable identities, checks and limitations. Authorized users SHALL be able to inspect one explicitly selected, pinned archived review through the workspace and CLI under current disclosure rights. Archived inspection SHALL be read-only.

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
