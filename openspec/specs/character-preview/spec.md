# character-preview Specification

## Purpose

Ensure an editable character and its motion, media and interactive presentation remain traceable and usable when assembled in a target engine.

## Requirements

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

### Requirement: Verify conversion before publication
The framework SHALL compare source, export and actual import against approved limits for dimensions, mesh bounds, UVs, normals, rig, bindings, texture and material properties and target shader compatibility before publishing the model.

#### Scenario: Inspect an imported character
- **WHEN** a supported character passes the declared conversion checks
- **THEN** the report includes comparable measurements, accepted differences and target render evidence for the exact import

#### Scenario: Reject a defective import
- **WHEN** an inspection detects a missing texture or material, incompatible shader, broken bone binding or out-of-tolerance geometry
- **THEN** publication stops with the failing revision, property and evidence, and a correction requires fresh affected checks

### Requirement: Bind motion to the verified rig
The framework SHALL check animation data and actual runtime playback against the pinned rig, including two named poses, a transition, key events, foot contact, root displacement and the loop boundary.

#### Scenario: Capture the motion sequence
- **WHEN** the character moves between the two poses and loops
- **THEN** the report links sampled poses, transition frames, event times and loop measurements to the clip, rig and runtime revision

#### Scenario: Locate motion faults
- **WHEN** a bone mismatch, planted foot penetration or unexpected displacement occurs
- **THEN** the affected clip is held with the bone or channel and failing time or interval identified

#### Scenario: Replace the rig
- **WHEN** the rig revision changes
- **THEN** dependent motion and integrated results remain ineligible until revalidated against that revision

### Requirement: Validate media providers consistently
The framework SHALL apply equivalent authority, provenance, format and runtime checks to each claimed image, 3D, motion or audio provider, including replacements. A supported claim requires a real round trip and demonstrated intended use.

#### Scenario: Change provider
- **WHEN** another provider is selected for the same role
- **THEN** its permission, destination, limits and returned content are checked independently before use

#### Scenario: Verify a synchronized cue
- **WHEN** a character event triggers audio
- **THEN** the report compares observed playback, duration and event timing against the declared limits and blocks an absent, incompatible or mistimed cue

#### Scenario: Limit format claims
- **WHEN** a format is unavailable, untested or incompatible
- **THEN** it cannot be reported as supported and a required missing result blocks the dependent preview

### Requirement: Integrate compatible revisions under exclusive ownership
The framework SHALL allow one designated writer to assemble an isolated preview from compatible published revisions. A placeholder replacement SHALL require separate reviewed presentation authority, preserved references and renewed affected checks.

#### Scenario: Reject competing or stale work
- **WHEN** a second writer attempts to acquire the same scene or a dependency becomes stale before integration
- **THEN** the conflicting operation stops before modifying the scene

#### Scenario: Enforce replacement authority
- **WHEN** replacement lacks approval, compatibility or reference integrity
- **THEN** the frozen baseline remains unchanged and no final-art claim is issued

#### Scenario: Assemble a candidate
- **WHEN** the authorized writer combines current revisions
- **THEN** applicable final checks rerun and the handoff identifies exact source, dependency and candidate hashes with their outcomes

### Requirement: Demonstrate the localized preview
The framework SHALL exercise the actual prefab, environment, camera, localized control panel and character interaction in the isolated Editor and player. Evidence SHALL identify build, session, state, resolution, camera, lighting, locale, render settings, seed and animation time.

#### Scenario: Exercise controls
- **WHEN** a reviewer uses the localized controls to preview the character
- **THEN** the intended motion and cue are observable and the candidate is presented for human review against the approved composition

#### Scenario: Diagnose integration defects
- **WHEN** a binding is missing, translated text overflows or the face is occluded
- **THEN** the affected control or region is identified and the failing and corrected revisions remain separately inspectable

#### Scenario: Reject unrelated evidence
- **WHEN** an observation belongs to a different build, session or incompatible capture state
- **THEN** it cannot establish that the requested preview passed
