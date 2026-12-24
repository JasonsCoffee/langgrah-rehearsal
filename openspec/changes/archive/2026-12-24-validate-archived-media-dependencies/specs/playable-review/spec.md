# Spec Delta

## MODIFIED Requirements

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
