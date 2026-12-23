# Spec Delta

## MODIFIED Requirements

### Requirement: Bind observations to actual execution
The framework SHALL expose common requests and results for offline inspection, batch verification, live editing and player observation with pinned inputs, outputs, diagnostics, project, session, environment and evidence. Before issue or reuse for verification or creative review, the framework SHALL compare the request and retrieved evidence with trusted facts from the actual execution, including its mode, tool version, execution identity, output identity and content digest.

#### Scenario: Distinguish execution modes
- **WHEN** a request requires a particular observation mode
- **THEN** only actual evidence from that mode and matching execution identity can satisfy it

#### Scenario: Select an engine operation
- **WHEN** a Unity operation is requested
- **THEN** supported CLI operations take precedence, uncovered operations may use authorized managed extensions and interactive fallback requires explicit authorization

#### Scenario: Reject a foreign capture
- **WHEN** a capture belongs to another session, project or candidate or its evidence cannot be verified
- **THEN** it cannot satisfy verification or creative review and the framework leaves unrelated user sessions intact

#### Scenario: Match independently observed results
- **WHEN** a successful operation has trusted execution facts matching the request and the exact retrieved output
- **THEN** the framework can issue a receipt for that operation and verify it again while the same facts remain valid

#### Scenario: Relabel a player frame
- **WHEN** a player capture is presented as a live editor observation before a receipt exists
- **THEN** the framework rejects it even when the project, candidate and submitted session labels agree

#### Scenario: Substitute the output
- **WHEN** a batch report is supplied under the expected player frame name or a different output is selected from the same execution
- **THEN** a fresh digest of the submission cannot establish its eligibility and no qualifying receipt is issued

#### Scenario: Substitute the tool version
- **WHEN** the submitted version differs from the independently observed version or that version violates the pinned environment
- **THEN** the observation fails even when the same session produced the expected bytes

#### Scenario: Reopen incomplete evidence
- **WHEN** trusted execution facts are missing, stale, ambiguous or inconsistent with a stored receipt
- **THEN** the framework withholds current verification and review eligibility while preserving existing records and historical human decisions
