# Design

## Context

M07 supplies the asset index, scoped creative approvals, provider checks and independently recorded observations. Registry.use guards a single published revision. Presentation.replacement validates a separate reviewed change. Neither establishes that a rig survived conversion or that a set of components can safely share a scene. See proposal.md for the milestone boundary.

## Goals / Non-Goals

Produce one reproducible vertical slice in a disposable project. Keep product assets, editor caches, raw evidence and delivery outside framework source. Preserve offline tests without Blender, Unity, provider credentials or network. Leave general comparison algorithms, comparative Judge metrics, performance acceptance and full product journeys to verify-integrated-media.

## Decisions

### Freeze a small production contract

Use an original articulated character with a visible face, planted feet, two named poses and a looped greeting with one timed cue. Start from a reviewed placeholder and localizable controls. Before production pin allowed sources, variations, target build, languages, fonts, camera, resolution, lighting, render settings, seed, time base, budgets, event and contact intervals, measurement units and tolerances. Require a human-reviewed target preview for novel direction. A fixed scene screenshot alone cannot establish any motion or interaction claim.

### Verify a portable chain of revisions

Add stack-neutral records in src/unity_coder/core/character_preview.py for source, conversion, imported revision, measurements and dependencies. Reuse the asset index, registry and private artifact storage. Link content and native IDs through a portable manifest. Reopen editable sources in a second isolated location. Distinguish intentional coordinate conversion, triangulation and vertex splitting from defects by comparing canonical units, axes, topology mappings, material slots, UV seams, normals, rest transforms, weighted bindings and bounds. Record expected versus observed values with tolerance and evidence. Unknown mappings block publication.

Use a reviewed Blender adapter for source inspection and controlled export. Independently inspect the export and read actual Unity import settings and rendered material results. Select one supported interchange path after checking installed tool capabilities. A single exporter success code cannot prove import fidelity. Flag dependencies before adding them. Prefer supported native operations. Run only authorized reviewed tooling. Never route arbitrary generated scripts through an unrestricted interpreter. M07 WebAssembly limits do not sandbox Blender Python.

### Inspect motion and provider outputs in context

Bind clips and events to rig and model hashes. Sample both poses, transition boundaries, loop seam, ground contact and root trajectory in a shared time base. Compare joint transforms and foot height relative to the declared floor with expected contact windows. Record the faulty track and first failing interval. A rig change invalidates dependent observations through the existing artifact graph.

Use the existing authority, scheduling and usage interfaces per provider and destination. Record the narrow provider and format matrix actually exercised. Compare decoded media and target runtime results. For audio correlate event dispatch with observed output samples on the playback timeline and duration. A scheduled call or imported file alone is insufficient. Keep replacement-provider trials inside separate grants and avoid unapproved spend.

### Serialize shared scene changes

Use a single host-owned scene claim keyed by adapter-canonical project and scene identity across runs. Check every pin and permission under the integration guard before the first write and recheck before publishing. Stage privately and withhold partial candidates after interruption. Preserve existing registry locking order and avoid recursively entering single-pin guards. Reject stale dependencies and a second writer before invoking their effects. Never mutate frozen files. Use the existing separate Architect-controlled replacement process in a successor candidate, preserving references and recording approval.

Bind the prefab, environment, camera, motion controls, audio and localized text. Exercise a longer translation and face visibility in a controlled view. Preserve faulty and repaired variants separately. Capture Editor and standalone observations through the M07 trusted execution path with distinct identities and content hashes. Use Unity CLI first and authorized managed extensions only for gaps. The follow-up receives exact inputs, layout regions, motion intervals, real captures, expected failure labels and limits. It must establish comparison sensitivity independently.

### Keep ownership and evidence separate

Independent test authors own fixtures and failure expectations before implementation. Core contains no engine imports or stack-specific behavior. Apply StackAdapter path rules, generated-file exemptions and reference checks. Preserve contract_version as the sole cycle, per-unit defect classification and blocking verification. OpenSpec planning does not replace runtime specs/<NNN-feature>/contract.v<N>.json. Report Offline, Live and Review results separately. Keep private evidence local and expose only authorized summaries and hashes.

## Risks / Trade-offs

- Tool or audio capture support missing → Hold the corresponding live claim. Record unsupported formats and continue independent checks.
- Sampling hides defects → Freeze event windows and negative controls before production. Retain raw timings for later comparison.
- Replacement or interruption changes a shared reference → Preserve the previous verified candidate, keep stale consumers on hold and reconcile the writer claim before retry.

## Migration Plan

Introduce opt-in adapters and a new manifest without reinterpreting M07 receipts. Reject damaged or unknown records without mutation. Pilot in a fresh private project, compare pre-existing hashes and retain the previous candidate. On failure disable the new path, reconcile reservations and external effects, and restore only authorized isolated copies. Preserve human decisions and usage. No automatic project upgrade or deployment.
