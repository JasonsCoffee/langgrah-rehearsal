# Spec Delta

## ADDED Requirements

### Requirement: Satisfy a verified read-only dependency without dispatch
Registered delegated execution SHALL require current independent coverage review, fresh passing execution of every mapped dependency test on the exact successor baseline, frozen inputs and a valid scoped reuse decision before recording the dependency as satisfied. It SHALL retain the unit and its evidence in integrated verification and review.

#### Scenario: Both units pass but only the consumer changes
- **WHEN** both implementations pass existing baseline tests, the dependency qualifies for reuse and the consumer has a new live obligation
- **THEN** only the consumer enters normal coding and refactoring, the dependency consumes zero worker calls, workspaces, write grants or integration operations, and the execution record explains the exception without claiming a patch

#### Scenario: Refuse incomplete evidence
- **WHEN** review is missing or rejected, a mapped test fails, is skipped or inconclusive, or verification is operationally blocked
- **THEN** execution cannot record reuse or begin dependent work and reports the relevant planning, verification or recovery stop without granting writes

#### Scenario: Recover once and invalidate on drift
- **WHEN** execution restarts before or after recording reuse
- **THEN** it revalidates current authority, lineage, bytes, frozen inputs and evidence, reconciles the same decision once without replaying settled effects and blocks on missing, conflicting or altered proof

#### Scenario: Reject a changed dependency after integration
- **WHEN** consumer integration, repair or rollback changes the reused output or an input required for its proof
- **THEN** the dependency and affected consumer lose eligibility to advance, prior evidence remains available and no automatic write permission is created

#### Scenario: Final checks cover the whole candidate
- **WHEN** the authorized consumer completes its work
- **THEN** execution reaches full-suite verification without scheduling the reused dependency again, includes both units in independent final review and retains all live checks and separate human decisions before acceptance
