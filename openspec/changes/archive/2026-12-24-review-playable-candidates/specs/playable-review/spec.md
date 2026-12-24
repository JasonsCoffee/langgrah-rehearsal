# Spec Delta

## Purpose

Give developers a shared, permission-aware way to inspect playable revisions, try the exact build, request targeted changes and decide from current evidence.

## ADDED Requirements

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
The workspace SHALL support authorized asset browsing, side-by-side revision and reference comparison, resolution selection and time-aligned motion playback with traceable identities, checks and limitations.

#### Scenario: Compare two revisions
- **WHEN** the developer selects an asset, two candidates and a captured resolution, then changes resolution and steps through motion
- **THEN** each view identifies the applicable original, target, locale, revision, dimensions and sample time and exposes measured differences for compatible views

#### Scenario: Identify missing or incompatible evidence
- **WHEN** a requested resolution, sample or matching reference is absent, corrupt or incompatible
- **THEN** the view marks the affected comparison unavailable and does not present resized, interpolated or mismatched content as verified evidence

#### Scenario: Revoke access during inspection
- **WHEN** authority for a previously visible asset or dependency expires before a subsequent request completes
- **THEN** the host denies further disclosure including cached media and gives a diagnostic without private paths or restricted content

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
The framework SHALL retain independent assessment and distinct authenticated human behavior and visual outcomes bound to the exact candidate, evidence, scope and limitations. Review SHALL confer no task reconciliation, transfer, merge, push or release authority.

#### Scenario: Record owner choices
- **WHEN** the owner accepts, explicitly defers a permitted limitation, requests changes or rejects the direction
- **THEN** each choice records its actor, scope and consequences, a requested change routes to impact review and rejection stops that direction without erasing history

#### Scenario: Prevent premature acceptance
- **WHEN** a mandatory check or independent recommendation is missing, only one approval exists or an unauthorized deferral is attempted
- **THEN** the candidate remains incomplete and neither automated success nor a preferred ranking overrides the missing gate

#### Scenario: Reopen after material change
- **WHEN** the reviewed evidence, reference, policy or candidate changes after approval
- **THEN** the earlier record remains inspectable under current rights, stale actions fail and completion requires current checks and both decisions on the reviewed revision
