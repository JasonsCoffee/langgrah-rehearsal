# Spec Delta

## Purpose

Give maintainers a reproducible account of the framework source, local work and historical evidence before they qualify a release.

## ADDED Requirements

### Requirement: Pin the handoff and observed branches

The baseline SHALL identify the repository, exact handoff commit and tree, remote default target, main, M10 and audit branch tips, observation time, ancestry, unique changes and rollback references. A positive result MUST require current, complete observations consistent with the approved handoff.

#### Scenario: Related tips

- **WHEN** the selected handoff matches the approved audit tip and all required predecessors are accounted for
- **THEN** the report distinguishes the default branch from main, names the exact commits and identifies the intervening changes without updating refs

#### Scenario: Remote uncertainty or divergence

- **WHEN** a required observation is missing, stale, inconsistent or includes an unreviewed divergent commit
- **THEN** the check blocks and identifies the affected ref without relying on cached tracking state as current proof

### Requirement: Account for every checkout

The baseline SHALL privately record every registered checkout, its branch or detached state, HEAD, index, working and untracked changes, owner and explicit disposition. It MUST preserve these layers and exclude local modifications from the committed baseline.

#### Scenario: Separate work in progress

- **WHEN** a checkout contains staged and unstaged versions of one file alongside an untracked file
- **THEN** all three layers remain distinguishable and untouched and the committed inventory contains only the selected revision

#### Scenario: Unresolved checkout

- **WHEN** a checkout is inaccessible, omitted, lacks an owner or disposition, or changes during inspection
- **THEN** the report identifies the unresolved checkout and withholds a positive result without changing or removing it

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
