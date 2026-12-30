# Spec Delta

## ADDED Requirements

### Requirement: Validate compiler references for downstream reuse

When assessing a changed producer with a preserved consumer, the planner SHALL permit only authorized digest changes to the compiler's presentation_ref and coding_profile_ref at their original canonical paths. It SHALL require valid predecessor and successor pins bound to the exact reviewed inputs, unchanged environment_ref and independent attribution of each difference to the approved producer revision. All other reuse conditions SHALL remain in force.

#### Scenario: Approved reference updates
- **WHEN** an otherwise eligible revision changes only the presentation digest, only the coding profile digest, or both with current authorization for the exact pair of plans
- **THEN** the consumer remains read-only and pending fresh verification in each case
- **AND** no write, verification pass or acceptance follows from eligibility

#### Scenario: Reject malformed or unrelated references
- **WHEN** a reference is missing, added, aliased, redirected, malformed or inconsistent with its bound content, or the environment changes
- **THEN** the planner refuses downstream reuse before dispatch even if a host asserts attribution

#### Scenario: Require exact authorization
- **WHEN** a valid reference change lacks current attribution, uses authorization for different inputs or changes consumer obligations
- **THEN** planning rejects preservation without granting consumer writes

#### Scenario: Preserve existing boundaries
- **WHEN** references stay identical, the preserved unit is upstream, or no reuse is requested
- **THEN** existing eligibility and verification rules continue to apply without a new exception
