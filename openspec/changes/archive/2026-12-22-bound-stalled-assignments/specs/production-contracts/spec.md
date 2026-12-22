# Spec Delta

## Purpose

Prevent changed diagnostics from authorizing repeated work on a stalled assignment.

## MODIFIED Requirements

### Requirement: Size and bound assignments
The planner SHALL evaluate projected input, output, independent responsibilities, dependencies, tool capacity, verification, risk and repair history against current limits before dispatch. Changes to frozen ownership require explicit authorization. At the configured bound, the planner SHALL block identical retries after stalls, failures or truncations on one candidate regardless of labels, or after consecutive truncations across any candidates.

#### Scenario: Distinguish local and excessive demand
- **WHEN** a small cohesive change fits and a mixed unit exceeds a configured limit
- **THEN** the first can reach an authorized worker while the second identifies the limiting evidence and proposes independently testable splits or authorized reassessment before any paid call

#### Scenario: Stop repeated truncation
- **WHEN** identical truncated results or lack of progress reach the configured bound
- **THEN** another identical request is blocked, the verified candidate and charges remain intact and an actionable alternative is reported without raising ceilings

#### Scenario: Diagnostics change after approval
- **WHEN** an approved assignment reaches its bound of two stalls on the same verified candidate with different failure labels before dispatch
- **THEN** reassessment blocks the repeat before any worker call for that assignment, reports lack of progress and a concrete split, and preserves the candidate, charges and limits

#### Scenario: Mixed unsuccessful outcomes
- **WHEN** a failure, a truncation and a stall on the same candidate fill a three-attempt window for one assignment
- **THEN** changing the outcome or diagnostic within that window does not permit another identical request

#### Scenario: Respect the current window
- **WHEN** an authorized assignment fits all other limits and has fewer consecutive unsuccessful attempts on its current candidate than the bound without reaching the repeated truncation limit
- **THEN** the progress check allows dispatch and all earlier usage still counts
