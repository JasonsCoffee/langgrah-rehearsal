# framework-source-preservation Specification

## Purpose

Make consolidated framework sources reproducible while protecting unpublished work and keeping private recovery material outside the repository.

## Requirements

### Requirement: Inventory before consolidation
The workflow SHALL record a fresh private inventory of branch tips, ancestry, worktree bases and pending files by relative path, layer, digest, owner and disposition before consolidation. It MUST preserve original checkouts and distinguish deletions from empty content.

#### Scenario: Mixed pending work
- **WHEN** a file has different staged and unstaged bytes alongside untracked files
- **THEN** both versions and every untracked file are accounted for separately with retrievable recovery material

#### Scenario: Incomplete inventory
- **WHEN** an input is inaccessible, unsafe, changed since capture or lacks an identified owner
- **THEN** affected integration stops with a diagnostic and no source mutation

### Requirement: Reconcile every source delta
The workflow SHALL classify each committed delta and pending path as already included, integrated, retained separately or deferred with evidence and rationale. Pending policy changes MUST remain distinct from accepted decisions.

#### Scenario: Overlapping histories
- **WHEN** equivalent changes occur on multiple branches alongside a unique pending fix
- **THEN** the mapping identifies the shared change once and records the separate disposition of the fix

#### Scenario: Contamination
- **WHEN** a candidate includes private runtime evidence, a target asset or an unreviewed delta
- **THEN** the candidate fails review before handoff and the original material remains in place

### Requirement: Reversible reconstruction
The workflow SHALL prove recovery of pending framework layers on disposable copies and reproduce the selected source tree twice from preserved inputs. Handoff MUST include matching manifests, original integrity checks and rollback references without conferring promotion authority.

#### Scenario: Successful reconstruction
- **WHEN** two independent clean checkouts reproduce the selected sources and original inventories still match
- **THEN** a redacted report identifies the reference, source mapping and rollback points without publishing private contents

#### Scenario: Missing bytes or drift
- **WHEN** restored content, staging state, source identity or either reconstructed tree differs unexpectedly
- **THEN** handoff is blocked and originals remain untouched for investigation

#### Scenario: Passing checks
- **WHEN** all preservation checks pass
- **THEN** no cleanup, branch retirement, canonical selection, mainline update or push occurs
