# Spec Delta

## MODIFIED Requirements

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
