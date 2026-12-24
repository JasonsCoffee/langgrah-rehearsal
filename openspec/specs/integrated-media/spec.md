# integrated-media Specification

## Purpose

Establish whether an integrated interactive scene meets its approved visual, motion, behavior and performance requirements on each target, with evidence that independent reviewers and the owner can inspect.

## Requirements

### Requirement: Establish comparable observations
The framework SHALL verify each observation against its authorized candidate, build, session, state and frozen capture settings before comparing it with an approved reference.

#### Scenario: Reproduce a controlled state
- **WHEN** a second authorized session repeats the same target, scene, view, lighting, render settings, resolution, locale, seed, state and sample schedule
- **THEN** the report identifies both executions, compares their actual outputs against frozen tolerances and retains the originals and measured differences

#### Scenario: Reject incompatible inputs
- **WHEN** a capture belongs to a foreign build or session, uses incompatible conditions or lacks required intact evidence
- **THEN** the affected comparison is ineligible, identifies the mismatch and cannot count as a pass or a product regression

### Requirement: Detect localized and temporal failures
The framework SHALL evaluate applicable structural, pixel, regional, semantic and temporal checks independently and preserve mandatory local failures regardless of the overall score.

#### Scenario: Locate a visual defect
- **WHEN** a controlled face obstruction or overflowing translation passes the overall similarity limit
- **THEN** each individual trial still fails its mandatory local check and reports the affected region, metric, threshold and source frames

#### Scenario: Locate a motion defect
- **WHEN** a short foot penetration occurs between otherwise acceptable poses with an acceptable global score
- **THEN** the result identifies the affected foot, measured excursion and failing interval with aligned transition evidence

#### Scenario: Distinguish broken behavior from appearance
- **WHEN** a visible action loses its binding
- **THEN** the report identifies the control and failed state transition even if its rendered appearance remains unchanged

#### Scenario: Verify a correction
- **WHEN** a corrected candidate repeats the affected checks and required regressions
- **THEN** the report records fresh outcomes for the corrected revision and retains the earlier faults and unaffected history

### Requirement: Exercise journeys on each required target
The framework SHALL require observable preview, confirmation, cancellation and restart outcomes on every required host before reporting journey readiness.

#### Scenario: Verify committed and discarded changes
- **WHEN** a user previews and confirms a choice, previews another choice, cancels and restarts the application
- **THEN** both Editor and player evidence show the confirmed choice survives, the cancelled choice is discarded and input and state transitions are traceable

#### Scenario: Prevent incomplete target claims
- **WHEN** player evidence is missing, or a required interaction is inconclusive
- **THEN** readiness remains blocked and the unresolved step stays visible until verified on that target through an authorized method

### Requirement: Enforce measured performance limits
The framework SHALL evaluate target-specific measurements against a frozen workload, sampling protocol and mandatory limits before declaring readiness.

#### Scenario: Detect a measured breach
- **WHEN** a controlled workload exceeds a required limit
- **THEN** the report blocks that target and identifies the device, build, workload, sampling window, measured value, unit and limit

#### Scenario: Recheck without the fault
- **WHEN** the corrected run repeats the same workload and conditions without the injected breach
- **THEN** it must independently pass the required limits with enough valid samples and retain the failing run for comparison

### Requirement: Separate quality ranking from compliance
The framework SHALL bind an independent assessment to an approved rubric, original evidence and exact candidate revisions, keeping compliance, comparative ranking and advisory feedback distinct.

#### Scenario: Rank two candidates
- **WHEN** the candidate with the higher creative score has a mandatory violation
- **THEN** the report shows the ranking but keeps that candidate ineligible, preserves the blocking evidence and treats optional preferences as advice

#### Scenario: Reject unsupported assessment
- **WHEN** the reviewer lacks independence or a required reference is stale, unavailable or outside the disclosure grant
- **THEN** the affected review is withheld with a safe diagnostic and no assumed verdict or disclosure

#### Scenario: Measure review quality and usage
- **WHEN** the owner examines the review summary
- **THEN** it separates upheld, disputed, escaped, actionable and duplicate findings, identifies observation windows, counts and denominators, accounts for attempts and usage, and displays unavailable measures as unknown

### Requirement: Bind human decisions to the reviewed candidate
The framework SHALL present the exact runnable candidate, comparisons, motion, outcomes and limitations for distinct authorized behavior and visual decisions.

#### Scenario: Inspect and decide
- **WHEN** independent review and all mandatory checks qualify the corrected revision for human review
- **THEN** the owner can reproduce it, inspect original and corrected evidence side by side and record behavior and visual decisions separately

#### Scenario: Keep approval scoped
- **WHEN** one decision is missing or a material input, candidate or evidence revision changes
- **THEN** completion remains blocked until affected checks and decisions are current, while prior history is preserved and no delivery permission is inferred
