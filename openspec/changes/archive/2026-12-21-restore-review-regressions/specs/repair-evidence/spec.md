# Spec Delta

## MODIFIED Requirements

### Requirement: Bound follow-up and disputes
The system SHALL retain finding identity and disposition, target follow-up to unresolved findings, changes, regressions and previously blocked checks, and enforce deterministic escalation limits. When final Judge or authenticated human review requires rollback, the system MUST verify authorized restoration of the affected units' pre-repair state before retry or contract escalation.

#### Scenario: Duplicate, violation and preference
- **WHEN** a follow-up repeats a resolved finding without new evidence, identifies a new mandatory violation and offers an aesthetic preference
- **THEN** only the mandatory violation blocks, the duplicate links to history and the preference remains advisory without widening repair scope

#### Scenario: Material dispute
- **WHEN** credible conflicting evidence justifies a second opinion
- **THEN** record the reason and evidence, obtain independent adjudication only within authority and budget, and route technical conflicts to the Architect and creative or scope changes to the human

#### Scenario: No progress
- **WHEN** a repair stalls, regresses or exhausts its applicable limit
- **THEN** the existing restore and escalation rules apply without resetting history, renewing spend or allowing an unbounded review loop

#### Scenario: Final Judge identifies a first regression
- **WHEN** a revised candidate passes mechanical checks but the final Judge identifies a first regression eligible for retry
- **THEN** each affected unit has its exact pre-repair files and absences restored before the single permitted retry, even after a later refactor

#### Scenario: Human identifies a first regression
- **WHEN** authenticated feedback on a revised candidate triggers the first eligible regression after a human-requested repair
- **THEN** the next repair starts from the restored owned files, dependent and shared evidence is invalidated, and fresh verification and human review remain required

#### Scenario: Regression requires escalation
- **WHEN** either review orders restoration with escalation on a second regression, attempt exhaustion or a contract decision
- **THEN** all required restorations finish before contract referral, with per-unit findings retained, no further coding and no changes to frozen tests or unaffected units

#### Scenario: Interrupted restoration
- **WHEN** execution resumes after interruption before or during restoration or after restoration but before stage completion
- **THEN** it reconciles each proven effect and completes only outstanding authorized work without repeating a review, charge, attempt, grant consumption or completed restoration

#### Scenario: Unproven or unauthorized restoration
- **WHEN** a required snapshot, ownership, authorization or candidate history cannot be verified
- **THEN** the executor stops for reconciliation without an unverified write, retry, contract handoff or further paid call and preserves any completed restoration evidence
