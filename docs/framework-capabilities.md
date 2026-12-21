# Rehearsal framework capability specification

**Approved companion specification** — 69 capabilities in 14 groups, based on the [twelve approved decisions](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md) and [41 engineering criteria](engineering-requirements.md) at revision `0bf87ef`.

The architecture defines the intended product. This specification defines what a developer, specialist or verifier must be able to observe. The engineering criteria remain binding in full, including their negative cases. A linked criterion can constrain several capabilities. A passing capability scenario alone never closes that criterion.

Use the [traceability matrix](requirements-traceability.md) to look up decisions, existing criteria, prerequisites, priority and current evidence gaps by ID. For example, a source change starts at [GDM-004](#gdm-004), passes through [PLN-005](#pln-005) and invalidates affected checks before [DEL-002](#del-002) can reconcile the result.

## Scope and authority

The goal is human-directed Level 3 production with bounded autonomy. Current [decisions](decisions.md), [loop controls](loop-control.md), [verification rules](verification.md) and [adapter boundaries](adapters.md) continue to govern running systems. Changes affecting immutable presentation inputs, Judge routing, human acceptance or paid recovery require explicit superseding decisions and verification before activation. Pending allowance changes remain subject to consolidation and review. No implicit authorization, new dependency, local AI model support or project-specific data is introduced here.

Preserve adapter-defined path comparisons, existing generated-file exemptions, per-unit defect classification and blocking checks. Keep executable contracts at `specs/<NNN-feature>/contract.v<N>.json` beside their runtime specification. OpenSpec planning records remain separate. Use only `contract_version` for the execution cycle.

## Reading and verifying requirements

Each ID is permanent. The behavior and its acceptance scenario are both required. Freeze checks before implementation. Include denial paths, compare before and after state, and store the exact candidate, fixture, environment, policy, observed output, receipt hashes and decisions per the [engineering closure record](engineering-requirements.md#closure-record).

- **Offline** uses synthetic inputs, transport spies, deterministic clocks and disposable repositories. No network, installed game engine or subscription is required.
- **Live** requires offline boundary tests plus an authorized run against the actual tool or runtime. Unsupported configurations remain explicitly unavailable.
- **Review** requires repeatable checks plus a recorded decision by the applicable independent reviewer or human. Simulated approvals exercise enforcement only.

All groups inherit H1–H3 for applicable framework checks, I1–I3 when persistent data is affected and J1–J4 for efficiency claims. Establish the pre-change benchmark before optimization. Never equate a simulated receipt with provider usage or a documented scenario with a passing result.

## Capability index

| Group | Responsibility | Requirements |
|---|---|---:|
| [ARC](#arc) | Architecture and extensibility | 4 |
| [AUT](#aut) | Authority and human control | 5 |
| [GDM](#gdm) | Game Design Model and synchronization | 5 |
| [PLN](#pln) | Planning and contract generation | 5 |
| [COL](#col) | Collaboration and publication | 4 |
| [EXE](#exe) | Execution and scheduling | 5 |
| [TOL](#tol) | Tool infrastructure | 4 |
| [ART](#art) | Art, animation and integration | 5 |
| [VER](#ver) | Verification and creative baselines | 6 |
| [JDG](#jdg) | Independent judgment | 5 |
| [KNW](#knw) | Knowledge and asset management | 6 |
| [RES](#res) | Resource policy and model routing | 6 |
| [DEV](#dev) | Developer experience | 5 |
| [DEL](#del) | Integration, delivery and archive | 4 |

## ARC

**Architecture and extensibility**

Related implementation surfaces include [core/adapters.py](../src/unity_coder/core/adapters.py), [core/contracts.py](../src/unity_coder/core/contracts.py), [core/ownership.py](../src/unity_coder/core/ownership.py).

### ARC-001

**Portable core.** The core shall dispatch through stack adapters and use their path rules.

**Offline acceptance.** Register a synthetic audio adapter without editing core. Run the same ownership fixture with two case policies. Observe the declared outcomes and no engine, language or SDK import in core.

### ARC-002

**Specialist discovery.** The registry shall resolve versioned roles, operations, input formats and verification hooks on demand.

**Offline acceptance.** Add a synthetic discipline and a conflicting registration. Show the eligible planner, worker and verifier, reject ambiguous resolution and leave unrelated pipelines runnable.

### ARC-003

**Repository boundaries.** The framework shall keep target plans in the Harness, deliverables and permanent tests in the game, and private state outside both.

**Review acceptance.** Reconstruct a candidate from the source inventory in two isolated checkouts. Compare manifests and rollback references. Reject a copied private receipt or target asset in the reusable tree.

### ARC-004

**Durable formats.** Every persistent format shall publish supported read, resume and migration modes separately from production cycles.

**Offline acceptance.** Replay an old run and an interrupted migration on copies. Verify byte-preserved originals, unchanged acceptance links and ledger identity. A future schema permits no execution.

## AUT

**Authority and human control**

Related implementation surfaces include [core/architect_boundary.py](../src/unity_coder/core/architect_boundary.py), [core/review.py](../src/unity_coder/core/review.py), [delegated_apply.py](../src/unity_coder/delegated_apply.py).

### AUT-001

**Decision rights.** Each action shall identify the actor, delegated scope, revision and deciding authority.

**Offline acceptance.** Allow a worker’s private edit. Route domain conventions to the specialist planner, shared interface changes to the Architect and product scope to the human. Reject worker edits to tests and Judge edits to outputs.

### AUT-002

**Standing grants.** Standing authorization shall cover only named operations, resources, destinations and valid scope, with a revocation record.

**Offline acceptance.** Run two eligible assignments under one grant. Revoke it before the third. Deny dispatch and new spending, preserve prior receipts and continue separately authorized work.

### AUT-003

**External disclosure.** Before sending material the engine shall check recipient, allowed data categories and usage rights independently of provider availability.

**Offline acceptance.** Route code to an approved endpoint then attempt a restricted capture and a fallback to another endpoint. The transport spy sees only authorized bytes and the audit gives denial reasons without exposing content.

### AUT-004

**Candidate authority.** Approval shall bind human identity, decision type, exact candidate, evidence and any explicitly deferred limitations.

**Review acceptance.** Approve visuals only, then alter the candidate. Neither behavior nor the new visual revision inherits approval. Deny release and retain the old decision for inspection.

### AUT-005

**Human steering.** The engine shall distinguish questions, pauses, cancellation and changed scope during execution.

**Offline acceptance.** Ask for status, pause one branch and cancel a dependent unit with an outstanding request. Verify no status side effect, no new dispatch for stopped work, retained usage and continued independent work.

## GDM

**Game Design Model and synchronization**

Related implementation surfaces include [core/architect_boundary.py](../src/unity_coder/core/architect_boundary.py), [openspec_verify.py](../src/unity_coder/openspec_verify.py).

### GDM-001

**Source register.** The Harness shall preserve versioned source documents, visual references and authorized conversational decisions with stable identities and locators.

**Offline acceptance.** Import a document, image and decision twice. Resolve each record to the same source hash and location without duplicates. Preserve earlier bytes on revision.

### GDM-002

**Normalized intent.** Extraction shall distinguish explicit requirements, inferred rules, technical constraints, proposals, exclusions, deferrals and approved decisions.

**Offline acceptance.** Compare a mixed synthetic brief against a frozen expected set of entities, rules, screens, scenes, interactions, constraints and media. Every item has provenance. No inferred or deferred feature becomes approved work.

### GDM-003

**Conflict resolution.** The model shall retain contradictory evidence, identify affected scope and record an authorized resolution with supersession.

**Review acceptance.** An old design contradicts a later owner exclusion. Prevent silent restoration, allow unrelated planning, then show the resolving decision and both prior sources.

### GDM-004

**Incremental synchronization.** Reimport shall report additions, edits, removals and ambiguity by stable identity and downstream effect.

**Offline acceptance.** Change one of ten approved requirements and reorder the rest. Flag the single change, its OpenSpec tasks, contracts, outputs and stale checks. Preserve nine compatible records. A second import has no new effects.

### GDM-005

**Feature selection.** The Architect shall derive a reviewable feature inventory and proposed OpenSpec scope from approved intent, dependencies and recorded priorities.

**Offline acceptance.** An incomplete module remains deferred. Show a playable eligible feature with source links, affected assets, open decisions and exclusions. A specification edit cannot silently supersede the human decision.

## PLN

**Planning and contract generation**

Related implementation surfaces include [core/contracts.py](../src/unity_coder/core/contracts.py), [core/cycles.py](../src/unity_coder/core/cycles.py), [core/ownership.py](../src/unity_coder/core/ownership.py).

### PLN-001

**Playable decomposition.** The planner shall map project, module, feature, package, contract and unit, sharing reusable foundations across vertical slices.

**Offline acceptance.** Plan two features using the same asset. Produce one shared producer, two consumers and a separately demonstrable user journey for each. Reject an orphan deliverable.

### PLN-002

**Interface graph.** The planner shall define typed behavioral, spatial and asset interfaces, owners and an acyclic dependency graph for each revision.

**Offline acceptance.** Allow parallel placeholder engineering and final artwork against shared bounds. Reject cycles, double ownership and two concurrent scene writers. Show the integration dependency and critical path.

### PLN-003

**Adaptive sizing.** Before dispatch, size units by context, output, responsibility, tool capacity, verification and recovery costs.

**Offline acceptance.** Keep a localized change together. Split independently testable responsibilities when projected demand exceeds policy. Report the evidence and require authorization for changed ownership. No universal line threshold applies.

### PLN-004

**Contract generation.** The Architect and specialist planners shall compile approved scope into deterministic common contracts plus typed domain instructions.

**Offline acceptance.** Generate twice from identical normalized inputs. Compare canonical bytes, task links, version, input pins, owners, outputs, interfaces, allowances and required evidence. Reject missing links, unavailable tools and unreviewed tests before execution.

### PLN-005

**Successor planning.** The planner shall classify repair, recovery and revision and issue a reasoned compatibility decision per affected object.

**Offline acceptance.** Exercise the eight-unit B2 fixture including an uncertain dependency. Verify preserved hashes, invalidation closure and one consecutive authorized version transition after restart. Neither repair nor recovery advances the cycle.

## COL

**Collaboration and publication**

Related implementation surfaces include [core/workspaces.py](../src/unity_coder/core/workspaces.py), [core/effects.py](../src/unity_coder/core/effects.py), [core/integration.py](../src/unity_coder/core/integration.py).

### COL-001

**Structured exchanges.** Authorized peers shall exchange durable requests, clarifications, proposals, publications, blockers, findings and resolutions.

**Offline acceptance.** Restart after a dependency question. Retrieve its participants, revisions, authority, response and status. A peer agreement cannot change an interface pin or grant new write access.

### COL-002

**Replaceable sessions.** A specialist role shall survive session replacement via an assignment-specific package and scoped retrieval.

**Offline acceptance.** Start a new session with no transcript. It recovers the assignment, approved decisions, references, constraints and open checks. A denied lookup returns no private draft. Missing mandatory context stops dispatch.

### COL-003

**Artifact publication.** Consumers shall bind only to immutable, verified outputs with producer, hash, dependency pins, interface compatibility, checks and limitations.

**Offline acceptance.** Publish a verified component for isolated integration. Reject a draft, hash mismatch and stale interface. Publication neither closes a task nor implies human acceptance.

### COL-004

**Change propagation.** The registry shall invalidate dependent evidence selectively and bound unresolved communication.

**Offline acceptance.** Change a skeleton. Hold affected animation and binding consumers, preserve independent texture checks and escalate repeated disagreement at the configured bound with a summary and no more discussion calls.

## EXE

**Execution and scheduling**

Related implementation surfaces include [core/executor.py](../src/unity_coder/core/executor.py), [core/local_executor.py](../src/unity_coder/core/local_executor.py), [core/effects.py](../src/unity_coder/core/effects.py), [core/governor.py](../src/unity_coder/core/governor.py).

### EXE-001

**Ready work.** Scheduling shall prioritize blockers and critical dependencies under ownership, lease, memory, queue, quota and session limits.

**Offline acceptance.** With two ready units, one Editor and a dependent integrator, prove parallel work and exclusive verification. Reduce capacity mid-run. Queue new heavy jobs without disturbing active user sessions or invoking a scheduling model.

### EXE-002

**Durable execution.** Persist planning, reservation, dispatch, verification, repair, review and terminal transitions with idempotent effect identity.

**Offline acceptance.** Interrupt at each external boundary and reconnect twice without conversation history. Verify one effect per identity, rejection of competing leases, an accurate waiting state for ambiguous effects and no silent completion.

### EXE-003

**Targeted repair.** Route classified findings to responsible units under the original contract and expand diagnostic context only when justified.

**Offline acceptance.** Exercise test, code, asset, contract and infrastructure faults. Compare assignments and verification scope. Repeated identical failures stop at the configured bound with the last verified revision intact.

### EXE-004

**Recovery authority.** The engine shall distinguish a local retry from a separately authorized replacement with a fresh paid identity.

**Offline acceptance.** Replay known completion, known non-dispatch and unknown outcomes. Require current explicit reconciliation. Exercise any proposed standing replacement rule only in an isolated policy fixture until formally superseded. Protect final review capacity throughout.

### EXE-005

**Unattended progress.** An authorized background worker shall checkpoint eligible work independently of the chat and preserve rollback candidates.

**Offline acceptance.** Disconnect the interface, interrupt the worker, then resume. Confirm progress from the durable record, no duplicate dispatch and no rollback of user edits or charges. A missing host reports waiting.

## TOL

**Tool infrastructure**

Related implementation surfaces include [core/adapters.py](../src/unity_coder/core/adapters.py), [adapters/unity/cli.py](../src/unity_coder/adapters/unity/cli.py).

### TOL-001

**Capability negotiation.** Onboarding shall discover tool versions, session modes, supported commands and required permissions.

**Offline acceptance.** Remove one optional tool and downgrade another. Report specific unavailable operations and permit the independent code pipeline. An incompatible tool cannot advertise readiness.

### TOL-002

**Session ownership.** Classify framework, human, shared and unknown sessions and serialize project access.

**Offline acceptance.** Simulate contention, timeout and cancellation. Only authorized managed processes can restart or close. Preserve human changes, avoid conflicting project locks and report the exact session and revision.

### TOL-003

**Controlled scripting.** Prefer supported operations and native APIs. Enforce actual file, process, network, time and resource limits for generated scripts.

**Live acceptance.** Execute a permitted isolated transformation, then attempt out-of-scope writes, prohibited egress and timeout. Record denials and unchanged protected files. Disable custom execution when containment is unavailable. A worktree alone is insufficient.

### TOL-004

**Runtime observation.** Adapters shall expose a common request and result with pinned inputs, outputs, diagnostics, session, environment and evidence.

**Live acceptance.** Demonstrate offline inspection, batch verification, live editing and player observation. Prefer supported Unity CLI operations, use managed extensions for uncovered operations and require explicit authorization for interactive fallback. Reject a capture from the wrong session.

## ART

**Art, animation and integration**

Related implementation surfaces include [core/presentation.py](../src/unity_coder/core/presentation.py), [adapters/unity/cli.py](../src/unity_coder/adapters/unity/cli.py).

### ART-001

**Creative sourcing.** Search authorized sources, evaluate adaptation and invoke replaceable generators only within approved bounds.

**Live acceptance.** Given a reusable icon and restricted alternative, reuse the icon with zero generation calls. For a missing variant, verify dimensions, slicing, transparency and provenance after authorized generation. A replacement provider must satisfy the same constraints.

### ART-002

**Editable 3D assets.** Blender production shall retain editable sources, construction scripts, exports, textures, validation and previews linked to the imported model.

**Live acceptance.** Compare mesh bounds, UVs, normals, rig and material properties before and after import. Reject a missing texture, incompatible shader or broken binding. Record target rendering evidence.

### ART-003

**Animation production.** Author or retarget motion against a pinned rig and verify its data and runtime transitions.

**Live acceptance.** Capture two poses, transition, key events and loop. Detect an injected bone mismatch, foot penetration and unexpected displacement at identified times. Require revalidation after rig changes.

### ART-004

**Scene and UI assembly.** A designated integrator shall assemble prefab references, camera, environment, layout and interactions in an isolated scene.

**Live acceptance.** Replace a placeholder with final artwork under approved presentation authority. Exercise the control panel, missing binding, localized overflow and face occlusion. Verify final player behavior and the approved composition.

### ART-005

**Additional media.** Each advertised image, motion, 3D or audio provider shall be replaceable behind the same authorization, provenance and verification boundary.

**Live acceptance.** For each claimed format demonstrate round trip, intended runtime use and rejection of incompatible output. For audio check duration, playback and event timing. Unavailable or untested capabilities remain explicitly unverified.

## VER

**Verification and creative baselines**

Related implementation surfaces include [core/verification.py](../src/unity_coder/core/verification.py), [core/tdd.py](../src/unity_coder/core/tdd.py), [core/presentation.py](../src/unity_coder/core/presentation.py).

### VER-001

**Frozen verification plan.** Generate traceable checks, scenarios, thresholds, rubrics, capture conditions and evidence obligations before corresponding production.

**Offline acceptance.** Cover V1 inputs, V2 structure, V3 behavior, V4 perception and motion, V5 creative review, V6 integration and V7 human acceptance. Require reasons for exclusions, independent review and frozen hashes. Observe behavioral RED where applicable. Reject a worker changing a threshold.

### VER-002

**Baseline inheritance.** Resolve game, module, feature and shared asset-family constraints before expensive final production.

**Review acceptance.** Demonstrate inherited approval and a conflicting style. Permit bounded exploration and independent placeholder work, then wait for a human-reviewed representative in-engine preview. Record approver, permitted variation and revision.

### VER-003

**Reference promotion.** Preserve source references, approved creative direction and accepted rendered regression outputs as distinct records.

**Review acceptance.** Reject a worker replacing its failed comparator. Promote only an explicitly accepted revision after impact analysis. Reopen the previous comparison and show affected downstream checks as stale.

### VER-004

**Repeatable comparison.** Capture controlled states and evaluate structural, pixel, region, semantic and temporal evidence using applicable checks.

**Live acceptance.** Replay identical pinned settings, then change one critical region and one motion interval. Detect both despite an acceptable global score. Reject an incompatible capture instead of reporting a regression.

### VER-005

**Blocking verdicts.** Aggregate required results without averaging away a failure. Rerun impacted checks after repair and all applicable final checks.

**Offline acceptance.** Mix PASS, FAIL, BLOCKED, INCONCLUSIVE and an approved NOT_APPLICABLE. Only satisfied mandatory checks permit advancement. Preserve inconclusive automation separately when an authorized manual alternative supplies evidence.

### VER-006

**Product verification.** Verify integrated journeys, build compatibility, performance limits and regression coverage on the specified target.

**Live acceptance.** Exercise preview, confirmation, cancellation and restart on Editor and player. Inject a performance breach. Reject an Editor-only claim of player readiness and preserve all measured conditions for review.

## JDG

**Independent judgment**

Related implementation surfaces include [core/final_review.py](../src/unity_coder/core/final_review.py), [core/review.py](../src/unity_coder/core/review.py), [core/local_executor.py](../src/unity_coder/core/local_executor.py).

### JDG-001

**Review depth.** Select applicable design, contract, specialist and integrated review gates by policy, risk and evidence readiness.

**Offline acceptance.** Combine compatible reviews on one candidate. Verify one request where allowed and a documented second opinion for a material dispute. No separate model call repeats an already resolved deterministic check unless current rules require it.

### JDG-002

**Reviewer isolation.** Keep read-only review sessions independent and prefer model diversity for consequential work.

**Offline acceptance.** Reject worker self-review, artifact mutation and unauthorized disclosure. Provide original evidence and criteria before worker explanation. Record reviewer identity and routing reason.

### JDG-003

**Actionable findings.** Carry the applicable C-series record through every failure path to the actual repair recipient.

**Offline acceptance.** Inspect a restarted compiler repair with no failed test names, a visual region and a shared defect. Verify exact original authorized diagnostics, stable IDs, per-unit attribution, reproduction and recheck. Keep optional suggestions separate.

### JDG-004

**Convergence and dispute.** Target follow-up review to findings, changes, regressions and previously blocked checks. Escalate conflicts with evidence.

**Offline acceptance.** Submit a duplicate, a new mandatory violation and an aesthetic preference. Retain issue history, block the violation only and stop unproductive review at policy limits. Resolve technical conflicts through the Architect and creative changes through the human.

### JDG-005

**Quality evaluation.** Apply approved creative rubrics and distinguish compliance, comparative ranking and advisory feedback. Track validity and cost.

**Review acceptance.** Compare two candidates. A higher score cannot reverse a mandatory failure. Report upheld, disputed and escaped findings, actionability, duplicate count and usage with denominators. Missing observations stay unknown.

## KNW

**Knowledge and asset management**

Related implementation surfaces include [core/context_optimizer.py](../src/unity_coder/core/context_optimizer.py), [core/context_packing.py](../src/unity_coder/core/context_packing.py), [core/storage.py](../src/unity_coder/core/storage.py).

### KNW-001

**Rebuildable knowledge.** Index authorized design, architecture, asset, decision, execution and experience records incrementally in local SQLite from versioned sources.

**Offline acceptance.** Rebuild metadata, relationships and full-text search after index loss. Compare active IDs with incremental results after one change. Keep private ledgers independent. Use optional semantic retrieval only after precise queries fail and never override applicability.

### KNW-002

**Scoped source retrieval.** Expand from symbol signatures to method bodies, components and dependencies under an explicit context budget.

**Offline acceptance.** Resolve two identical names in separate modules. Send only the pinned relevant symbol. Expand on recorded need and stop if mandatory context cannot fit. No unrelated worktree content appears.

### KNW-003

**Asset registry.** Relate native identities to stable IDs, hashes, rights, technical metadata, source lineage, consumers and compatibility.

**Offline acceptance.** Rename a source without changing identity, replace a dependency and query affected prefabs, scenes and references. Mark unresolved dynamic consumers uncertain. Unrelated records remain unchanged.

### KNW-004

**Progressive previews.** Retrieve metadata, labeled contact sheets, selected detailed previews and native inspection on demand.

**Offline acceptance.** Search a fixture library twice. Unchanged preview keys produce zero repeat renders. A camera or content change invalidates the corresponding cache. Only selected authorized assets reach multimodal review.

### KNW-005

**Scoped learning.** Record approved decisions and lessons with evidence, applicability and lifecycle. Isolate worktree snapshots and require review for generalized promotion.

**Offline acceptance.** A superseded rule and a sibling draft stay out of normal retrieval. Historical lookup finds the old decision. Reject project identifiers in a proposed reusable lesson. Capture ordinary events without AI summaries.

### KNW-006

**Tiered retention.** Apply permanent, operational, historical and disposable policies after checking authority and live references.

**Offline acceptance.** Run cleanup on synthetic storage. Reclaim eligible cached previews, preserve acknowledged evidence, approvals, ledger, archived baselines, active checkpoints and human edits. Refuse an uncertain ownership case.

## RES

**Resource policy and model routing**

Related implementation surfaces include [core/budget.py](../src/unity_coder/core/budget.py), [core/governor.py](../src/unity_coder/core/governor.py), [core/model_calls.py](../src/unity_coder/core/model_calls.py), [core/antigravity.py](../src/unity_coder/core/antigravity.py).

### RES-001

**Hierarchical accounting.** Enforce applicable provider, project, milestone, feature, contract, unit and request constraints atomically.

**Offline acceptance.** Race two reservations for the last capacity. Admit only the affordable operation. Reconcile a late charge once across authorized renewal. Retry, repair and reconnect retain current debits. Preserve all prior holds and cumulative costs.

### RES-002

**Provider routing.** Prefer deterministic tools then approved subscription capabilities by complexity, evidence, reasoning effort and risk. Default credit overages off.

**Offline acceptance.** Exercise a capable standard Coder, a justified escalation and exhausted quota. Continue eligible tool work, wait or use an approved alternative. No unapproved endpoint, local AI model, paid fallback or hidden increase is selected.

### RES-003

**Request sizing.** Retain the 50,000-token Coder output ceiling with smaller targets, compact edits, staged context and supported caching.

**Offline acceptance.** Reject an oversized request before dispatch. For advisory provider limits reserve conservatively and account actual overrun. Compare compact and full-file outputs for identical resulting bytes. Do not claim unreported cache savings.

### RES-004

**Forecast and redistribution.** Show expected, conservative and maximum demand and move only eligible unused compatible allowance within authority.

**Offline acceptance.** Forecast a shortfall and move unused same-resource capacity. Protect reviews and unresolved holds. Reject cross-resource exchange, parent overflow and double allocation. Display provider quota only when reported.

### RES-005

**Workstation capacity.** Coordinate CPU, GPU, RAM, storage, time and concurrency alongside provider availability.

**Offline acceptance.** Simulate simultaneous import and rendering above the configured headroom. Queue one operation and resume when capacity returns. Keep the interactive session responsive within the declared test limit.

### RES-006

**Efficiency accounting.** Track resource-specific cost per accepted feature using matched workloads, including failed attempts and separately reported uncertain exposure.

**Offline acceptance.** Freeze settings and samples before optimization. Compare the five J1 scenarios. Verify the deterministic repair saves input and output with equivalent results. Report calls, cache, media units, runtime, interventions and unknown values separately. Reject skipped gates. With zero successes show the ratio as unavailable.

## DEV

**Developer experience**

Related implementation surfaces include [cli.py](../src/unity_coder/cli.py), [delegated_apply.py](../src/unity_coder/delegated_apply.py), [recovery_plan.py](../src/unity_coder/recovery_plan.py).

### DEV-001

**Onboarding.** Discover game and Harness roots, protected checkouts, configured providers, tool readiness and effective delegation in the selected worktree.

**Offline acceptance.** Check both supported schemas. A missing host blocks affected Apply with a remedy and zero direct coding. Missing optional tools leave unrelated operations available.

### DEV-002

**Shared operations.** Conversation and CLI shall invoke the same policy-checked operations and report the same persisted state.

**Offline acceptance.** Start via one interface, inspect and pause via the other, then resume in a fresh session. Verify matching IDs, authorization and next action. Status, usage and routine progress require no model call.

### DEV-003

**Milestone interaction.** Present inventory, exclusions, consequential questions, creative needs, plan, estimates, risks and destinations before production.

**Review acceptance.** With standing authorization, proceed through ordinary steps silently. A material scope increase prompts one specific decision, shows remaining capacity and leaves unaffected units running. Inspect the proposed contract on demand.

### DEV-004

**Visual workspace.** Provide status, resource usage, asset browsing, comparisons, animation playback, history and outstanding approvals through shared operations.

**Live acceptance.** Compare workspace state to CLI, select an asset and alternate resolutions and review two candidate revisions. Verify evidence identity, access restrictions and no model requests for passive display.

### DEV-005

**Guided acceptance.** Present a launchable pinned candidate, guided journeys, evidence, risks and separate behavior and visual choices. Route revision requests by impact.

**Review acceptance.** Request a larger character with fixed foot position. Confirm framing and motion checks refresh while unrelated logic remains intact. Show differences, record accept, defer with authority, request changes or reject direction. Reject stale acceptance.

## DEL

**Integration, delivery and archive**

Related implementation surfaces include [core/integration.py](../src/unity_coder/core/integration.py), [core/completion.py](../src/unity_coder/core/completion.py), [openspec_verify.py](../src/unity_coder/openspec_verify.py).

### DEL-001

**Controlled integration.** Assemble only compatible published revisions under exclusive ownership in an isolated candidate.

**Offline acceptance.** Attempt two scene writers and an outdated dependency. Reject both before integration. Integrate compatible revisions, rerun applicable final checks and expose exact source and candidate hashes.

### DEL-002

**Formal Verify.** Only the Architect shall reconcile tasks after the required accepted pass. Formal OpenSpec Verify shall bind tasks, contracts, reviewed revisions, final evidence and owner decisions.

**Offline acceptance.** Reopen a complete record, then substitute one revision, omit a task or provide only automated green. Verify refuses all three altered records. Earlier historical evidence remains readable.

### DEL-003

**Schema-aware archival.** Follow the active schema and authorized synchronization choice. Preserve original sources, linked decisions, approved references and limitations before cleanup.

**Review acceptance.** Rehearse sync and authorized archive on a disposable project. Compare expected deltas and resolve evidence after archive. A missing required decision holds the action. No current design rule is silently rewritten.

### DEL-004

**Controlled delivery.** Require destination-specific authority for transfer, merge, push and release. Preserve protected work and reconcile interrupted effects.

**Offline acceptance.** In disposable repositories grant only feature delivery. Interrupt after transfer, restart and confirm one matching delivered revision and receipt. Deny other destinations and every ungranted operation. Conflicts preserve user edits.
