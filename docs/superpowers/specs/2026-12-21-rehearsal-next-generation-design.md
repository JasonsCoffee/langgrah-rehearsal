# Rehearsal next-generation framework design

**Architecture decision record · 2026-12-21 · Q1–Q12 agreed · Document submitted for review**

Rehearsal's goal is **Level 3 autonomous multidisciplinary game production under human direction**. A developer should be able to describe a feature, approve its scope and creative direction, and receive a playable candidate with enough evidence to decide whether to accept it. The framework coordinates production, verification and bounded repair across disciplines. The human retains final authority.

## Standing and scope

This document records the target architecture. It grants no execution, spending, delivery or release authority. It makes no claim that the proposed capabilities are installed. The [current design index](../../README.md), [Architect boundary](../../boundary-contract.md), [verification rules](../../verification.md), [loop control](../../loop-control.md), [adapters](../../adapters.md) and [decision log](../../decisions.md) continue to govern current runs. Any change to a settled rule needs an explicit superseding decision and corresponding verification before use.

Evolve the existing delegated coding pipeline incrementally. Preserve working behavior and the portable core. The seven issues in Section 4 of the earlier framework review are a separate follow-up. This record deliberately leaves their diagnosis, implementation sequence and migration work open. Local AI model support is outside scope.

## Decision index

| Decision | Adopted direction |
|---|---|
| [Q1 Organization](#q1-organization) | Hybrid central architecture and on-demand specialists |
| [Q2 Authority](#q2-authority) | Human-directed autonomous production |
| [Q3 Design conversion](#q3-design-conversion) | Hierarchical contracts with controlled synchronization |
| [Q4 Decomposition](#q4-decomposition) | Playable slices, shared capabilities and parallel production |
| [Q5 Collaboration](#q5-collaboration) | Structured exchanges, scoped context and replaceable sessions |
| [Q6 Tools](#q6-tools) | Unified capabilities and specialized adapters |
| [Q7 Verification](#q7-verification) | Layered checks and progressive creative baselines |
| [Q8 Judges](#q8-judges) | Independent, risk-based review with limited token use |
| [Q9 Execution](#q9-execution) | Policy-governed scheduling, repair and recovery |
| [Q10 Knowledge](#q10-knowledge) | Versioned sources, deterministic indexes and tiered retention |
| [Q11 Resources](#q11-resources) | Subscription-first production under hard ceilings |
| [Q12 Developer experience](#q12-developer-experience) | Shared operations, milestone decisions and durable workers |

## Q1 Organization

One Architect maintains a coherent product architecture and production plan. Specialist planners and workers participate as the feature requires. LangGraph coordinates deterministic operations and invokes models for reasoning, generation and judgment. A single generalist would carry too much context. Fully independent teams could make incompatible decisions about shared interfaces.

| Boundary | Owns |
|---|---|
| Rehearsal | Reusable orchestration, contracts, policies, adapters, skills and synthetic tests |
| Project Harness | Target design sources, approved decisions, requirements, OpenSpec changes, contracts, project tooling and evidence references |
| Game repository | Runtime code, production assets, scenes, prefabs and permanent game tests |
| Private external storage | Isolated worktrees, checkpoints, request ledger, captures, logs and rebuildable indexes |

Keep project data out of the framework. Core has no Unity, C# or dotnet assumptions. Adapters define stack behavior, including path comparison. Keep framework tests independent of installed engines and networks. Production verification can require the actual target environment.

## Q2 Authority

The human chooses outcomes and limits. Delegation covers decisions inside those limits. A successful technical check confers no additional authority.

| Actor | May decide or do | Must refer onward |
|---|---|---|
| Human | Product vision, scope, consequential behavior, creative baselines, resource ceilings, acceptance and release | Record the decision and its scope |
| Architect | Interpret approved requirements, define interfaces, allocate authorized resources, decompose work and revise contracts | Product changes, new creative direction or increased exposure go to the human |
| Specialist planner | Choose domain techniques and specify compatible deliverables | Shared interface or ownership changes go to the Architect |
| Specialist worker | Produce and inspect assigned outputs within frozen boundaries | Report missing prerequisites, contradictions or work outside ownership |
| Execution engine | Schedule, reserve, enforce, verify, recover and stop under policy | Route decisions beyond policy to the responsible authority |
| Independent Judge | Inspect evidence, classify findings and recommend readiness | Refer disputes and missing requirements without editing the candidate |

This avoids human approval for routine operations and prevents autonomous scope expansion. For configured targets, OpenSpec Apply and the Superpowers schema must delegate production through the registered pipeline. Verify effective target policy and host before dispatch. Missing delegation blocks affected work. The Architect cannot quietly implement it directly.

## Q3 Design conversion

Preserve versioned original documents, images and approved conversational decisions in the Harness. The **Game Design Model (GDM)** is the operational view of approved intent. Each entry has a stable identity, provenance, applicability, status and relationships. Distinguish explicit requirements, inferences, technical constraints, proposals and human decisions. Represent deferred and excluded features explicitly.

1. Ingest sources and identify revisions. Extract modules, features, entities, rules, interactions, screens, scenes, assets, animations, audio and constraints.
2. Normalize relationships and link each requirement to source evidence. Surface conflicts and material unknowns for the proper authority. Inferences remain proposals until resolved.
3. Record approved decisions and supersession. Detect later source changes, reconcile affected GDM entries and OpenSpec requirements, and hold only dependent work during unresolved conflicts.
4. The Architect maps approved scope to an OpenSpec change, shared interfaces and a production plan. Specialist planners derive domain deliverables and checks.
5. Serialize contracts deterministically. Validate dependencies, ownership, tool readiness, testability, cost and traceability. Independently review and freeze the applicable plan before authorized dispatch.

Each contract carries a common envelope covering identity and `contract_version`, pinned inputs, requirement and task links, units, ownership, dependencies, outputs, verification, evidence and allowances. Domain details describe the relevant code, layout, motion or asset constraints. Preserve the chain from source decision through requirement, OpenSpec task, contract, unit, artifact revision and evidence to acceptance.

Direct generation from raw documents would repeat interpretation on every run. An unsynchronized model could drift from the approved sources. Controlled reconciliation preserves both historical intent and current decisions.

## Q4 Decomposition

Plan **project → module → feature → work package → production contract → execution unit**. Organize delivery around playable vertical slices. Share foundations and specialist pipelines across slices to avoid duplicating assets or infrastructure.

Build a dependency graph for each revision. Size units by ownership, context, tool capacity, risk, independent testability and repair cost. Split large components at stable interfaces. Group small operations when separation adds handoffs without independent verification value. A fixed file count or one contract per feature would ignore these trade-offs.

Agree on behavioral, spatial and technical interfaces first. Engineering and tests can proceed with approved placeholders while artists prepare final assets. Use small exploration contracts for new creative baselines. Gate costly final production on applicable approval. Publish independently verified components and give one integrator ownership of a shared scene at a time. Replace placeholders deliberately and rerun affected checks before full integration verification.

Enforce exclusive ownership of authored outputs and explicit coordination for shared references. Preserve current ownership exemptions for generated files such as `.meta`, `obj/` and `*.g.cs`. Verify reference integrity even for exempt outputs. A placeholder pass cannot establish final visual acceptance.

In the target workflow, verified intermediate outputs may feed isolated integration within the approved plan. Human acceptance normally applies to the integrated playable slice and designated creative milestones. Preserve any stricter contract gates. Publication alone cannot close OpenSpec tasks. Only the Architect reconciles tasks after the applicable accepted pass, using the exact contributing revisions.

## Q5 Collaboration

Specialists can ask each other technical questions directly. Record dependencies, proposals, clarifications, published artifacts, blockers, findings and decisions with participants, affected revisions, authority and resolution. A message cannot amend a contract. Resolve local details locally, domain conventions through the authorized planner, cross-domain changes through the Architect and product decisions through the human.

A role persists across replaceable model sessions. Assemble a small, version-pinned context package with the assignment, constraints, necessary interfaces, excerpts, references and checks. Allow scoped, read-only retrieval of additional approved context. Report missing mandatory information. Avoid replaying conversations or sending the entire project to every agent.

Publish immutable outputs with identity, content hash, producer, dependencies, compatibility, verification and limitations. Consumers bind to published revisions. Draft worktrees remain private. A skeleton change, for example, can invalidate dependent clips, prefab bindings and visual evidence. Track stale results, suspend affected consumers and preserve unrelated verified work. Escalate unresolved exchanges instead of sustaining model-to-model discussion loops.

## Q6 Tools

Use a shared capability registry and specialized adapters. The engine checks permission, tool version, session ownership, available resources and required evidence before invoking an operation. Report the affected outputs, diagnostics, environment and result. A monolithic server would couple unrelated tools. Unrestricted agent access would make changes difficult to reproduce or contain.

- Prefer supported Unity CLI operations. Use managed Editor integrations for additional authoring and inspection. Distinguish offline project operations, isolated batch Editors, live Editors and standalone players. Record which session, project and candidate each observation came from.
- Use Blender as the first programmable 3D tool. Preserve editable sources, scripts, exports, dependencies, validation and previews. Verify imported assets in the target runtime.
- Keep approved image, 3D, motion and audio providers replaceable. Validate dimensions, formats, provenance and runtime suitability before integration.
- Prefer standard operations and native scripting APIs. Isolate custom scripts with constrained access, timeouts, resource limits and recorded outputs. Git worktrees alone cannot contain arbitrary execution. Use computer interaction only for authorized operations lacking a suitable programmatic interface.

Discover capabilities during onboarding. Block only work requiring an unavailable capability. A session manager tracks human-owned, shared, framework-owned and unknown processes. Protect unsaved work, respect project locks and close only authorized sessions. Inspect structure, rendered output and behavior together. Introduce supervised tool operation incrementally on the way to Level 3.

Before external dispatch, check the target's authorized data scope against the destination and material being sent, including source excerpts, licensed assets and private captures. Standing policy can cover repeated use. A subscription or spending allowance alone grants no permission to share material. Omit unnecessary data and pause an affected request if required permission is unclear, including on fallback.

## Q7 Verification

Freeze an independently reviewed verification plan before corresponding production begins. Include requirements, tests, capture conditions, references, thresholds, scenarios, rubrics and evidence obligations. Workers cannot edit their own gates. Preserve behavioral RED before implementation where applicable. Required verification blocks advancement.

| Layer | Required evidence when applicable |
|---|---|
| V1 Contract and inputs | Valid scope, dependencies, ownership, tools, references and resources |
| V2 Structural and technical | Compilation, API compatibility, serialized references, mesh integrity, UVs, rig, shader and import checks |
| V3 Functional | Automated rules, interaction, persistence, negative cases, lifecycle and regression scenarios |
| V4 Visual and temporal | Bounds, overlaps, text fit, region comparisons, motion measurements, sequences and transitions |
| V5 Creative and semantic | Independent assessment of readability, composition, expression and consistency against approved criteria |
| V6 Integrated product | Actual user journeys, target builds, performance and regression evidence under specified conditions |
| V7 Human acceptance | Separate behavior and visual decisions where applicable, bound to the reviewed revision |

### Progressive creative baselines

Establish each baseline after the applicable requirements are approved and before costly production that relies on it. Inherit **game-wide → module → feature → asset family** constraints where relevant. Shared families can serve several features. Reuse compatible approvals. New directions need bounded exploration, alternatives, representative assets and a target-engine preview for human approval. Capture permitted variation, constraints, revision and approver.

Distinguish an original design reference, a human-approved creative baseline and an accepted rendered regression baseline. Preserve earlier versions. A worker cannot promote its own latest output to erase a difference. Explicit changes require impact analysis and appropriate approval.

Pin relevant state, resolution, camera, lighting, locale, animation time, seed and rendering settings. Compare critical regions separately so an overall score cannot hide missing controls. Check animation data, motion across time, visual sequences and runtime blending. Use scores for diagnosis. Mandatory failures remain blocking regardless of averages or model opinion.

Record **PASS**, **FAIL**, **INCONCLUSIVE**, **BLOCKED** or **NOT_APPLICABLE** per criterion. Only the approved plan can exclude a check. Missing or inconclusive mandatory evidence blocks automatic acceptance. Preserve inconclusive automation separately when an authorized manual check supplies acceptable evidence. Recheck affected dependencies after repairs, widen coverage when uncertain and complete all applicable final verification before acceptance.

## Q8 Judges

Use independent specialist roles with integration oversight. Check design, contract and test readiness, domain outputs and the integrated candidate at the corresponding gates. One capable Judge can cover compatible responsibilities in one request when evidence and timing permit. Reserve final review capacity. Avoid separate model calls for deterministic checks, unchanged evidence or each minor fix.

Use isolated review sessions, original evidence and read-only access. Evaluate against approved criteria before reading a worker's rationale. Prefer different models for consequential or uncertain work. Seek a second opinion only for justified risk, credible disputes or conflict. A universal reviewer can miss domain interactions. A standing panel would multiply token consumption.

Each blocking finding needs a stable ID, affected unit and revision, requirement, defect class, severity, disposition, expected and observed behavior, exact evidence, reproduction, repair scope and reverification. Attach original diagnostics, image regions or motion intervals automatically. Optional guidance leaves implementation to the worker. Keep `defect_class` per unit. Track severity separately from whether a finding blocks progress.

Review comprehensively first, then target open findings, changes and regressions. Deduplicate findings and retain history. Newly discovered mandatory violations still count. Route preferences to an advisory backlog. Escalate conflicts to the Architect with independent adjudication only when needed. Human authority covers creative or scope changes. Track escaped defects, upheld findings, actionability and cost. The final Judge recommends readiness for human review.

## Q9 Execution

LangGraph schedules eligible units by dependency, ownership, priority, available tools, memory, storage and remaining allowances. Use short external worktrees, preserve user checkouts and reserve resources before dispatch. Keep deterministic scheduling, accounting and recovery out of model prompts.

| Event | Authorized response |
|---|---|
| Implementation defect | Repair under the same contract. Start with the exact failing evidence and relevant excerpts, expand only as needed and prefer compact edits. |
| Operational interruption | Reconcile effects, recover managed sessions or workspaces from pinned inputs and resume within policy. |
| Contract or verification deficiency | Architect revises affected scope or tests under independent review. Preserve compatible outputs. Use `contract_version` as the cycle number. |
| Repeated failure or regression | Detect lack of progress, preserve prior candidates, restore a verified isolated checkpoint where safe and escalate when bounded attempts run out. |
| Product decision or exhausted authority | Pause affected work, present the specific decision and continue independent authorized work. |

Persist checkpoints across planning, reservation, dispatch, verification, repair, integration and acceptance. Before resume, verify contract authority, artifact integrity, request state, outstanding reservations and actual tool effects. Never assume an interrupted operation had no effect. Rollback preserves usage and user edits.

Release a reservation only for confirmed non-dispatch or settle against confirmed usage. Charge unusable results with known usage. Retain the full unresolved reservation for unknown usage and attempt reconciliation. **Current explicit owner reconciliation rules remain binding.** Under the target policy a fresh paid replacement requires express standing authorization covering that failure, bounded unit and contract replacement limits, sufficient remaining allowance and protected final review capacity. Otherwise pause for the owner. A replacement is a separately accounted request. Resume alone grants no additional spending authority.

## Q10 Knowledge

Maintain design, architecture, asset, decision, execution and experience records separately. Use Git-managed authoritative sources, rebuildable local SQLite metadata, relationship and full-text indexes, and optional semantic retrieval only when justified. Exact IDs, status, applicability and pinned revisions take precedence over similarity. Update changed content incrementally and isolate worktree changes from accepted knowledge.

Track stable asset IDs, native identities, content hashes, source and export lineage, provenance, authorized use, dependencies, technical metadata and approval state. Mark uncertain dynamic references. Search existing resources, evaluate reuse or adaptation, then authorize generation if necessary. Retrieve metadata, cached contact sheets, detailed previews and native inspection progressively. For code, retrieve signatures, method bodies, components and broader dependencies in that order as needed.

Extract facts deterministically and capture decisions at the time of approval. Mark proposals, active decisions, superseded guidance and invalidated evidence distinctly. Preserve lessons selectively with supporting evidence. Generalize across projects only after review and removal of project-specific content.

| Retention tier | Rule |
|---|---|
| Permanent | Preserve approved designs, decisions, accepted artifacts, required evidence, baselines and cumulative accounting. |
| Operational | Retain active contracts, candidates, checkpoints, unresolved findings and reservations while relevant to recovery or audit. |
| Historical | Archive significant superseded work, old baselines and lessons with provenance. |
| Disposable | Regenerate indexes, duplicate previews and temporary outputs. Reclaim only eligible framework-owned resources after checking dependencies and user edits. |

## Q11 Resources

Default to balanced, subscription-first production. Optimize total resources per accepted feature. Use deterministic operations first, then route by capability, complexity, risk and measured success. Retain the initial two Gemini 4 Neon Medium Coders where parallelism helps and independent Codex review through provider configuration. Escalate within approved providers only. Continue eligible local tool work or wait for capacity when subscriptions run out. Credit overages default off. New financial exposure requires human authorization.

Track provider limits and project, milestone, feature, contract, unit and request allocations. Distinguish hard ceilings, current allowances, active reservations, unresolved reservations, actual consumption and forecasts. For each resource at each applicable level, compute remaining capacity as allowance less confirmed usage and outstanding reservations, counting each charge once. Protect mandatory downstream work before reallocating unused compatible capacity.

- A newly authorized contract renews its current allowance under retained ceilings and parent limits. Repair, retry, reconnect and resume never renew it. Preserve cumulative consumption and unresolved reservations across revisions.
- Retain the **50,000-token Coder output ceiling per call**. Target smaller outputs, split oversized work and distinguish requested limits from enforceable caps. Reserve conservatively and apply governing overrun rules.
- Budget context, use targeted excerpts, compact edits, supported caching and consolidated review. Escalate missing mandatory context rather than dropping constraints.
- Report expected, conservative and maximum usage. Separate calls, input, output, cache and reasoning metrics where available, multimedia units, charges, compute and elapsed time. Show remaining internal percentages separately from provider-reported quota and reset times. Label unavailable telemetry explicitly.
- Coordinate CPU, GPU, RAM, disk, tool locks and concurrency while keeping the workstation responsive. Forecast exhaustion and request the smallest necessary decision. A single shared pool could starve final review. Fixed identical allowances would ignore workload differences.

## Q12 Developer experience

Expose one set of durable operations through the conversational Architect, a deterministic CLI and an incremental local visual workspace. Start with conversation and CLI. Prioritize status, usage, asset previews, comparisons and acceptance in the workspace. All interfaces read the same state and enforce the same policies. Use on-demand background workers where the host and provider permit. Report whether work is running, paused or waiting. Restart from checkpoints when the host stops.

Default to milestone-driven interaction. Support closer supervision or extended unattended work inside an approved envelope. Routine operations remain silent, significant progress is summarized, and blockers identify the affected scope, remaining options and required authority. A status question leaves production intact. A scope change suspends affected work, reconciles outstanding operations and preserves compatible outputs.

| Stage | Developer experience and completion condition |
|---|---|
| 1. Onboard | Discover repositories, effective delegation, tools, provider readiness and protected workspaces. Report unavailable capabilities. |
| 2. Understand | Explore the design inventory, existing implementation, assets, exclusions and unresolved questions. |
| 3. Propose | Review OpenSpec scope, expected outcomes and consequential decisions. |
| 4. Establish creative direction | Inherit compatible baselines or review alternatives and representative previews. |
| 5. Plan and authorize | Inspect a concise plan, dependencies, estimates and delivery boundaries. Standing authorization covers compliant contracts. |
| 6. Apply | Delegate production to the configured pipeline in isolated worktrees. Show progress without replaying execution logs. |
| 7. Verify during production | Collect evidence, repair defects and report unresolved blockers under policy. |
| 8. Review | Independent review consolidates remaining findings and recommends readiness. |
| 9. Accept or revise | Present the exact playable candidate, guided scenarios, before-and-after images, motion previews, limitations and evidence. Record human decisions against that revision. |
| 10. Complete and deliver | Follow the applicable OpenSpec schema for finalization, Verify, approved specification synchronization and archive. Deliver only to authorized destinations. Preserve knowledge and required evidence before cleanup. |

Superpowers guides engineering practice. OpenSpec owns the change lifecycle. Rehearsal coordinates execution and LangGraph persists transitions. Distinguish production checks from formal OpenSpec Verify, which must reconcile task coverage, accepted artifacts and evidence. Acceptance, delivery, merge, push and release each require applicable authority. Never infer all of them from a single acceptance.

### Example of a targeted revision

A developer asks to enlarge a preview character while keeping its feet fixed. Retrieve the approved composition and relevant camera, layout and motion dependencies. Reuse existing selection and persistence work if unaffected. Obtain any required baseline decision, authorize the targeted change, capture comparable views and verify framing across the animation. Present the revised candidate with the differences highlighted. Record fresh acceptance against its exact revision before authorized delivery.

## Review boundary

These decisions define outcomes and authority. Builders may choose internal APIs, schema encodings, index layouts, UI composition and worker process details within those constraints. Concrete thresholds, provider capabilities, retention periods and replacement counts require measured evidence or approved configuration. Examples grant no default retry count or additional quota. Implementation planning and the Section 4 problem review remain separate from approval of this document.
