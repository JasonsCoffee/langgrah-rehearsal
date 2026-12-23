# creative-tools Specification

## Purpose

Control when creative tools may act on production assets and which results can support human decisions or future comparisons.

## Requirements

### Requirement: Inherit approved direction
The framework SHALL resolve applicable game, module, feature and shared asset-family constraints before expensive production and reuse approval only within its current permitted variation.

#### Scenario: Compatible style
- **WHEN** the proposed style fits all applicable approved constraints
- **THEN** the request cites the inherited revisions without requiring redundant creative approval

#### Scenario: Novel or conflicting direction
- **WHEN** a direction lacks approval or a narrower choice conflicts with an inherited constraint
- **THEN** affected final production waits while authorized bounded exploration of alternatives and independent placeholder work remain eligible

#### Scenario: Review a representative preview
- **WHEN** a human approves a representative target-engine preview resolving the outstanding direction
- **THEN** the framework records the approver, exact preview, scope, constraints, variation and revision and releases only the matching creative hold
- **AND** a changed preview or incompatible parent revision requires renewed review

### Requirement: Protect comparison history
The framework SHALL preserve original design references, approved creative direction and accepted rendered regression outputs as distinct revision histories. Promotion SHALL require impact analysis and explicit human approval of the exact proposed revision and impact.

#### Scenario: Attempt to erase a failed comparison
- **WHEN** a worker proposes its failed output as the new comparator or supplies only a style approval
- **THEN** the active comparator and failed evidence remain unchanged

#### Scenario: Promote after review
- **WHEN** the human accepts a specific replacement after reviewing its current impact
- **THEN** the prior comparison remains accessible after restart, affected downstream checks become stale and demonstrably independent checks remain current
- **AND** the decision grants no delivery or release authority

#### Scenario: Uncertain or outdated impact
- **WHEN** affected consumers cannot be bounded or the inputs change during review
- **THEN** the framework widens uncertain impact and rejects promotion based on outdated analysis

### Requirement: Select eligible sources first
The framework SHALL search permitted sources and evaluate compatible reuse and adaptation before generation, preserving source, dependency and destination restrictions throughout the operation.

#### Scenario: Reuse a compatible icon
- **WHEN** an eligible icon matches alongside a restricted alternative
- **THEN** the eligible icon is reused with zero generator calls and unchanged valid preview keys cause no repeat rendering

#### Scenario: Adapt an eligible source
- **WHEN** direct reuse fails but an authorized adaptation meets the requested constraints
- **THEN** the framework records the adaptation and its lineage without invoking a generator

### Requirement: Enforce equivalent generator limits
The framework SHALL bind generation to the approved provider, destination, inputs, operation and budget and validate every provider's output against the same contract before use.

#### Scenario: Produce a missing variant
- **WHEN** reuse and adaptation cannot satisfy the request and generation is authorized
- **THEN** the result must pass format, dimensions, slicing, transparency, provenance, permitted use and target import checks before use

#### Scenario: Substitute a provider
- **WHEN** an alternative provider is selected
- **THEN** it must independently satisfy the same authority and validation checks, with no automatic disclosure, spend or acceptance of an invalid result

#### Scenario: Authority changes during execution
- **WHEN** authority becomes unverifiable or changes even if subsequently restored during a request
- **THEN** remaining effects and result disclosure stop, incurred usage stays recorded and uncertain charges cannot trigger automatic replay

### Requirement: Contain custom execution
The framework SHALL prefer supported operations and native APIs and permit generated scripts only with enforced file, process, network, time and resource limits.

#### Scenario: Supported operation or missing isolation
- **WHEN** a supported operation covers the request or required containment cannot be established
- **THEN** no custom script runs and an uncovered operation without isolation is reported as blocked

#### Scenario: Permitted transformation
- **WHEN** an authorized script transforms declared inputs within an isolated host
- **THEN** only validated declared outputs are eligible for use and protected files remain unchanged

#### Scenario: Violate limits
- **WHEN** a script attempts an out-of-scope write, prohibited process or network access, or exceeds its time or resource allowance
- **THEN** the host enforces the limit, records the denial or termination and withholds partial output while preserving protected files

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
