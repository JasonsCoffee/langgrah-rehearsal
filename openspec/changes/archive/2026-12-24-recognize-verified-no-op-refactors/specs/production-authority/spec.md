# Spec Delta

## MODIFIED Requirements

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
