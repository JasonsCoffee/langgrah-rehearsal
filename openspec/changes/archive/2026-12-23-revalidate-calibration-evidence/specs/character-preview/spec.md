# Spec Delta

## MODIFIED Requirements

### Requirement: Preserve the editable character revision
The framework SHALL retain authorized editable sources, construction scripts, exports, textures, dependency revisions, validation and previews linked by identity and content hashes to the imported character. Before relying on a candidate or handoff, the framework SHALL verify the approved conversion report and every retained calibration file it identifies against the recorded content hashes.

#### Scenario: Reopen a character
- **WHEN** the operator reopens a published preview in a separate workspace
- **THEN** each imported component resolves to its verified source, conversion settings, dependencies and evidence without relying on the original machine layout

#### Scenario: Change a retained input
- **WHEN** a necessary source, script, export or texture is missing or no longer matches its recorded revision
- **THEN** the affected component cannot be published or integrated using prior evidence

#### Scenario: Replay complete evidence
- **WHEN** an existing approved handoff and all required calibration inputs match their recorded revisions
- **THEN** replay verifies the same candidate and observations without launching tools, writing receipts or changing historical decisions

#### Scenario: Reject nested calibration drift
- **WHEN** a calibration file is missing, unreadable or changed while the enclosing records still match
- **THEN** candidate validation, exercise and audit reject the affected evidence before a tool launch, new receipt or successful replay and identify the failing relative path

#### Scenario: Reject an invalid calibration record
- **WHEN** required calibration references are absent, empty, malformed, outside the calibration directory or bound to a different approved revision
- **THEN** verification stops with a diagnostic before using untrusted references and leaves the retained package unchanged

#### Scenario: Detect drift between operations
- **WHEN** calibration evidence changes after an initial check but before a later launch or handoff publication
- **THEN** the next affected action stops, completed work remains recorded and no replacement evidence or approval is inferred
