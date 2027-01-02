# release-baseline Specification

## Purpose

Give maintainers a reproducible account of the framework source, local work and historical evidence before they qualify a release.

## Requirements

### Requirement: Pin the handoff and observed branches

The baseline SHALL identify the repository, exact handoff commit and tree, remote default target, main, M10 and audit branch tips, observation time, ancestry, unique changes and rollback references. A positive result MUST require current, complete observations consistent with the approved handoff. Capture and check SHALL name one affected role deterministically (symbolic HEAD or branch), or the stage if unclear. Keep raw remote output private.

#### Scenario: Related tips

- **WHEN** the selected handoff matches the approved audit tip and all required predecessors are accounted for
- **THEN** the report distinguishes the default branch from main, names the exact commits and identifies the intervening changes without updating refs

#### Scenario: Remote uncertainty or divergence

- **WHEN** a required observation is missing, stale, inconsistent or includes an unreviewed divergent commit
- **THEN** the check blocks and identifies the affected ref without relying on cached tracking state as current proof

#### Scenario: Independent ref failures

- **WHEN** separate observations disagree only on main, only on a distinct default branch tip, or only on the symbolic HEAD target
- **THEN** each command exits 2 with a distinct safe reason naming the affected role and publishes no new manifest

#### Scenario: Multiple or untrusted remote observations

- **WHEN** the same conflicting observations arrive in different orders or no trustworthy ref can be isolated
- **THEN** the same attributable role is reported regardless of ordering, or a stage reason is returned when attribution is impossible, without echoing remote names, URLs, credentials or stderr

### Requirement: Account for every checkout

The baseline SHALL privately record every registered checkout, its branch or detached state, HEAD, index, working and untracked changes, owner and explicit disposition. It MUST preserve these layers and exclude local modifications from the committed baseline. Capture and check SHALL report one affected 16-character ID deterministically, or the stage if unclear. Keep paths, owners, contents and raw errors private.

#### Scenario: Separate work in progress

- **WHEN** a checkout contains staged and unstaged versions of one file alongside an untracked file
- **THEN** all three layers remain distinguishable and untouched and the committed inventory contains only the selected revision

#### Scenario: Unresolved checkout

- **WHEN** a checkout is inaccessible, omitted, lacks an owner or disposition, or changes during inspection
- **THEN** the report identifies the unresolved checkout and withholds a positive result without changing or removing it

#### Scenario: Distinct unresolved checkouts

- **WHEN** two different registered checkouts independently become unavailable, lose ownership information or change during inspection
- **THEN** each command exits 2 with the corresponding distinct safe identifier, discloses no private details and leaves the checkout layers intact

#### Scenario: Changed checkout on independent readback

- **WHEN** a valid independently pinned manifest is checked after an identifiable checkout changes
- **THEN** the command exits 2 with that checkout's safe identifier, leaves the earlier record untouched and does not attribute an invalid manifest pin to a checkout

### Requirement: Prove complete and portable source coverage

The baseline SHALL bind every tracked path, file mode and content identity to the selected tree, record tool versions and checkout settings, identify required locks and state each exclusion and its reason. Private material MUST stay outside the portable report and release inputs.

#### Scenario: Complete handoff

- **WHEN** an independent reader checks the same revision against the recorded inventory
- **THEN** every tracked entry is accounted for exactly once and the source and lock identities reproduce independently of checkout location

#### Scenario: Invalid inventory

- **WHEN** a tracked entry is changed, duplicated or omitted, a lock differs, or private material is included even under an exclusion
- **THEN** verification blocks with a safe reason and discloses no private contents

### Requirement: Preserve historical evidence identity

The baseline SHALL distinguish the measured working bytes and original parent from later committed and audit revisions. It MUST verify the original measurement binding and evidence references without altering old records or extending acceptance.

#### Scenario: Identical inputs under different commits

- **WHEN** the original input set reproduces the historical measurement and later commits retain the same measured bytes
- **THEN** the report explains the distinct revision identities and keeps the study decision bound exclusively to its original assessment

#### Scenario: Substitution

- **WHEN** the parent is wrong, measured bytes differ, the input set is incomplete or an evidence reference cannot be verified
- **THEN** the historical comparison remains blocked even if the submitted report is internally consistent

### Requirement: Bound baseline verification

The system SHALL support fresh-process verification against an independently pinned baseline and produce a redacted outcome with actionable reasons. Neither success nor failure SHALL perform promotion, migration, cleanup, spending or delivery.

#### Scenario: Readback after restart

- **WHEN** the pinned manifest, original evidence and current observations still agree
- **THEN** the reader confirms baseline eligibility only and preserves the rollback references and all existing authority boundaries

#### Scenario: Changed records or interrupted collection

- **WHEN** a record is incomplete, its version is unsupported, its identity differs from the independent pin or current observations have drifted
- **THEN** verification fails closed and leaves earlier complete records available for inspection

### Requirement: Attribute blocked baseline operations

Capture and check SHALL preserve specific blockers and otherwise report a safe stage, known tool and failure category. Distinguish timeout, launch or access error, nonzero exit and invalid output. On failure return exit 2, empty stderr and only state and reason in JSON. Never retry, extend deadlines or infer timeout from duration alone.

#### Scenario: A version probe times out

- **WHEN** the pnpm version command raises a timeout after a child delays closing its output
- **THEN** the command reports a pnpm version timeout once, even if observed duration exceeds 15 seconds, and capture publishes no manifest

#### Scenario: Other failures remain distinguishable

- **WHEN** separate invocations encounter a denied tool launch, a nonzero version exit, undecodable version output, an unclassified Git command failure or an unreadable policy
- **THEN** each identifies the affected tool or stage and failure category without attributing any of them to a timeout

#### Scenario: Existing diagnostics and successful behavior survive

- **WHEN** the operator repeats a valid capture and check, a missing optional tool observation, a known ref or custody failure or a tampered manifest check
- **THEN** the existing success fields, optional absence semantics, specific reasons and read-only verification behavior remain intact

### Requirement: Retain private probe evidence separately

The command SHALL offer exclusive, opt-in recording outside all checkouts. Record operation starts, outcomes, monotonic elapsed time, applicable deadlines and available safe numeric status. Allowlist error classes. Exclude arguments, paths, credentials, environment values, streams, tracebacks and exception text from both journal and public response. Keep observations outside manifest identity and qualification authority.

#### Scenario: Real fixture subprocess blocks

- **WHEN** a synthetic Study invocation requests diagnostics and its first capture blocks
- **THEN** the caller can associate the invocation with its private record, identify the last operation and failure, and preserve the record without changing the fixture assertions or prior evidence

#### Scenario: Unsafe or incomplete diagnostic output

- **WHEN** a requested destination collides with input, output, existing evidence or a checkout, or a required write fails
- **THEN** the command blocks safely, never truncates prior evidence and never presents incomplete diagnostics as successful proof

#### Scenario: Observation does not change verification

- **WHEN** fresh processes check a pinned valid manifest with different diagnostic timings and with recording disabled
- **THEN** verification returns the same identity, leaves the manifest intact and creates no journal when disabled
