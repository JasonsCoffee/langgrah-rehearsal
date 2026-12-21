# repair-evidence Specification

## Purpose

Give each authorized participant the original evidence needed to resolve a finding and keep independent review within its approved limits.

## Requirements

### Requirement: Preserve actionable findings
Every blocking finding SHALL have a stable ID, requirement, affected units, candidate and contract identity, gate, per-unit defect class, severity, disposition, expected and observed behavior, original evidence, reproduction conditions, permitted repair scope and recheck. The system MUST preserve history across restart and distinguish severity from blocking status.

#### Scenario: Compiler failure without test names
- **WHEN** compilation fails before tests and execution restarts before repair
- **THEN** the actual serialized Coder request contains the exact authorized diagnostic code, message, relative file, line and column when supplied, relevant excerpt and recompile instruction, even with no failed tests

#### Scenario: Multiple observations
- **WHEN** another diagnostic occurs in the same unit or a finding recurs on a revised candidate
- **THEN** distinct issues remain separately actionable and each occurrence identifies its own candidate and evidence without overwriting history

### Requirement: Deliver only verifiable evidence
The system SHALL preserve originals independently of reviewer prose, resolve evidence to its revision and reproduction conditions and check the actual recipient's permissions before each disclosure.

#### Scenario: Mixed media
- **WHEN** a finding cites an assertion, screenshot region and motion interval
- **THEN** the eligible recipient receives the original authorized excerpts and precise references with region, time bounds and reproduction context

#### Scenario: Missing rights or corrupt input
- **WHEN** a capture is restricted or required evidence is missing, stale or corrupt
- **THEN** optional restricted material is withheld, a missing mandatory input stops the affected dispatch before spend and the audit identifies the reason without exposing private content

### Requirement: Attribute and route repairs per unit
The system SHALL retain all involved units, separate each responsibility and deliver only relevant findings within each recipient's authority. Ambiguous attribution MUST receive independent review.

#### Scenario: Shared interface failure
- **WHEN** two units share a failure with different classifications
- **THEN** both remain linked to the same evidence with separate classifications and owned scopes, contract issues return to the Architect and replay duplicates neither finding nor charge

#### Scenario: Test author and implementation
- **WHEN** a test preparation issue occurs alongside an unrelated implementation issue
- **THEN** preparation feedback reaches only the test author before freeze, a defective frozen test requires revision and unrelated implementation prompts omit test feedback

#### Scenario: Other failure sources
- **WHEN** final review or human review requests repair, or verification is interrupted
- **THEN** authorized repair findings retain their original source and recheck, while interruption enters operational recovery without consuming a defect attempt

### Requirement: Select independent reviews by need
Review selection SHALL account for mandatory gates, risk, candidate, evidence readiness and compatible access. It MUST preserve independent read-only review and reserve sufficient calls and tokens for mandatory final review before competing dispatch.

#### Scenario: Compatible questions
- **WHEN** compatible questions about one candidate are ready at the same gate
- **THEN** one authorized request covers them with separate results and no redundant paid check repeats resolved deterministic evidence unless mandated

#### Scenario: Last affordable review
- **WHEN** a proposed request would leave insufficient calls, input or output for required final review
- **THEN** the competing request stops before dispatch, including after restart or concurrent admission, and mandatory review cannot be skipped or counted twice

#### Scenario: Independent final decision
- **WHEN** a contributor attempts review or an independent Judge recommends readiness
- **THEN** self-review and mutation are refused, and readiness still requires current verification and separate human acceptance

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
