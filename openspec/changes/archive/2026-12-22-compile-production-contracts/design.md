# Design

## Context

See proposal.md and specs/production-contracts/spec.md. The opt-in Harness owns design evidence. design_decisions.reconcile, design_scope.propose and design_sync.compare supply current intent and impact. Production authority and artifact publication already separate approved effects from historical inspection. The existing loader checks pinned references, ownership, links, lineage and run-owned limits. The technical ladder blocks. Keep these controls and require an integrated offline path from real synthetic register bytes to a checked contract and its successor.

## Goals / Non-Goals

**Goals:** Provide typed, stack-neutral Python components that compose through one Architect entry point. Prove the plan can drive synthetic workers and checks through trusted host boundaries. Make rejection reasons traceable to individual pins, nodes and criteria.

**Non-Goals:** No new engine, live tools, model calls, local model routing, target-specific data, scheduler, automatic OpenSpec edits, deployment or active allowance reset. M06 connects shared operational controls. Synthetic approvals exercise authority rules only.

## Decisions

### 1. Resolve specialists and approved work

Use a host-supplied registry of versioned descriptors and trusted callbacks. Key matching by discipline, role, operation, input schema, verification hook and supported versions. Reject ambiguous or absent matches for the requested capability. Never import code from a brief. Pin the selected identities, recheck availability before use and prove an unrelated resolution survives a conflict. Static discipline switches would require a core edit for each addition.

The Architect reopens complete GDM history and validates owner decisions, asset revisions, allowed scope and current PlanningContext. A proposal is a selection aid. Reject discrepancies, missing task references and approval drift. Use two independently playable approved features in the synthetic fixture, each with a journey, module, package, contract and unit mappings. Deduplicate a foundation only when content, interface version and scope agree. Reject dangling producers and consumers.

### 2. Establish interfaces before assignments

Define typed behavior signatures, spatial bounds and asset formats with stable producer, consumer and owner IDs. Domain validators live behind registered hooks. Validate dependency closure, typed compatibility, no cycles, exclusive integration and reference integrity. Use adapter path semantics, protected scopes and generated-file ownership exemptions. Preserve presentation ownership. Report deterministic topological frontiers and the longest weighted dependency path with stable tie breaking. This describes possible parallelism only.

Engineering and final art can proceed from agreed bounds after applicable creative baseline approval. Record placeholder and final pins separately. Only one integrator owns the shared scene and replacing a placeholder invalidates affected checks. Publication alone grants no acceptance.

### 3. Size and limit work

Estimate input, output, responsibilities, dependencies, risk, tool capacity, verification and historical repair demand per proposed unit against host policy and remaining capacity. Keep cohesive small work intact. At independently checkable boundaries return sized split proposals with causal limits, revised links and required approvals. A fallback to line counts would hide expensive verification. Never mutate frozen ownership. Check progress against failure and candidate fingerprints across attempts. At the configured bound block duplicate dispatch, preserve the last verified candidate and escalate with an actionable alternative.

Pin matched synthetic workloads and report input, output, retries, holds, final review reserve and quality gates including failures. Compare totals against the pre-change reference under J1–J4. Mark simulated counts, unavailable metrics and confounders. No provider savings claim. Maintain the 50,000-token Coder ceiling, subscription limits and existing accounting.

### 4. Compile a common plan and runtime projection

Use canonical UTF-8 JSON with unique keys, stable field order, deterministic ordering of sets, preserved ordered sequences, portable relative paths and deterministic numeric units. Exclude timestamps, machine roots and transient IDs from canonical content. Separate schema format from contract_version, the only cycle. Bind approved source/decision hashes, requirement and task IDs, journeys, typed domain instructions, units, owners, dependencies, artifacts, references, allowances and verification obligations. Require a bidirectional trace from each source criterion through task, unit and output to check and expected evidence.

Generate a versioned companion plan in the Harness. Include its digest in the Architect's generated spec.md export before hashing that export for specs/<NNN-feature>/contract.v<N>.json. Keep the plan free of its own digest and the resulting contract digest. Bind independent approval externally to the exact bundle hashes. Keep immutable copies of each prior export for revalidation. Generate the established format 1 contract with test and impl roles, links, profile, environment, presentation and authorized migrations. Check it with contracts.load_contract and the target boundary. Domain roles stay explicit in the plan. Never discard a required specialist operation to fit the projection. Reject unsupported mappings.

Only the opt-in compiler host may admit this bundle. Check the expected plan digest, pinned contract, review, frozen tests, tools and authority again at use. A bare legacy load proves compatibility only. Keep draft bytes isolated until complete validation and review. Unknown, corrupt, truncated or mixed revisions fail closed. Preserve legacy readers and avoid changing global Apply routing.

### 5. Freeze and enforce verification

Independently author checks before corresponding implementation. Bind criterion, scenario, threshold, rubric, evidence format, environment, capture conditions and responsible reviewer. Record behavioral RED against the pinned baseline where applicable. Reviewers cannot approve their own work. Freeze checks and tests by digest, reject tampering and preserve the existing separate Judge policy. V1 covers inputs, V2 structure, V3 behavior, V4 visual and temporal evidence, V5 creative review, V6 integration and V7 human decisions.

Use blocking evaluation with explicit applicability and exclusion authority. Retain each original verdict. Missing, stale, failed, blocked or unresolved mandatory evidence stops advancement. An independently authorized manual alternative may satisfy a designated inconclusive check without hiding the original. Rerun affected dependencies after repair and all applicable final gates. Require exact candidate behavior and visual decisions where applicable. Keep defect_class per unit. No aggregate score, worker or Judge may infer acceptance.

### 6. Reconcile successors using the existing protocol

Classify wrong output as repair and interrupted execution as recovery within current scope. Frozen requirement, interface, test or ownership changes return to the Architect. Compare requirement, interface, reference, file, ownership, test, policy, environment and dependency pins. Emit prior and proposed hashes, disposition, reason and affected checks for each object. Missing proof widens the affected closure. Exercise D revised, A/B/C/E/F preserved, G reintegrated and H rechecked. Change a shared input separately. No paid work for preserved units, no old approval for a new candidate.

Validate the next bundle, previous hash, review, grants, test changes, reconciled workers and actual rework dossier. Use cycles.transition_cycle with a held RunLease and the existing ledger. Stage immutable inputs before activation. A pending transition cannot dispatch. Crash after begin_cycle, reopen and resume twice using the same binding. Compare with uninterrupted execution and prove one completed transition, intact cumulative receipts, unknown holds and lineage.

B4 uses one explicitly authorized offline window bound to that successor. Use the existing ledger_report.simulate_successor policy with a pinned grant in the synthetic host and count distinct authorized windows after replay. Verify the real ledger retains its existing limits. Simulation alone cannot prove a durable transition. Do not activate pending D-33 or reset live budgets. If authority for a window is absent, block it.

## Risks / Trade-offs

- Plan drift or unsafe legacy fallback → reject mismatched bundles and test omitted or substituted plan bytes before any invocation.
- False reuse after an uncertain design revision → include the archived GDM-004 sequence in the integrated trace and check missing edges separately.
- Large change → freeze all cycle inputs first, prove each layer with focused controls and require one composed offline rehearsal. Avoid independent mocks of compiler output at integration.
- Unreviewed compatibility changes → document readable, resumable, migratable, archival-only and unsupported states. No in-place conversion of existing records.

## Migration Plan

Enable only in a disposable Harness with pinned synthetic specialists. Exercise previous and current readers, future and corrupt formats, historical inspection and denial of stale resume. To roll back, stop new admissions, reconcile pending effects, retain immutable snapshots and ledger history, and return to the prior checkout on a separate copy. Never delete usage, revive approval or downgrade an active run.
