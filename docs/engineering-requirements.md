# Rehearsal engineering requirements and acceptance criteria

**Section 4 follow-up · 21 December 2026 · Approved engineering requirements**

The [approved next-generation design](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md) defines the architecture. This document defines observable outcomes for the seven reported problems and three cross-cutting gaps. It is a specification for future changes. No row below claims a passing implementation or authorizes changes to a project, paid calls, delivery or release.

## Coverage and evidence

| Problem | Design decisions | Decisive observation |
|---|---|---|
| [A. Manual operations](#a-manual-operations) | Q1, Q2, Q6, Q9, Q12 | Routine execution proceeds without an Architect operating the tools. |
| [B. Contract maintenance](#b-contract-maintenance) | Q3, Q4, Q5, Q7, Q9 | A local revision preserves valid work and invalidates stale evidence. |
| [C. Judge feedback](#c-judge-feedback) | Q7, Q8, Q9 | The actual repair request contains the original actionable evidence. |
| [D. Oversized units](#d-oversized-units) | Q4, Q5, Q10, Q11 | A local edit avoids unrelated files and an oversized request stops before dispatch. |
| [E. Multidisciplinary production](#e-multidisciplinary-production) | Q4–Q8, Q10, Q12 | A playable asset and UI change survives independent and human review. |
| [F. Recovery and budgets](#f-recovery-and-budgets) | Q2, Q9, Q11, Q12 | Resume accounts for each effect once and never silently replays uncertain requests. |
| [G. Source consolidation](#g-source-consolidation) | Q1, Q10, Q12 | Every source delta has a documented disposition on a reproducible baseline. |
| [H. Framework verification](#h-framework-verification) | Q1, Q7–Q9 | Offline failure injection and separate live checks demonstrate the safeguards. |
| [I. Compatibility](#i-compatibility) | Q3, Q9–Q12 | Historical evidence and accounting remain interpretable across upgrades. |
| [J. Efficiency measurement](#j-efficiency-measurement) | Q8, Q10–Q12 | Matched runs show savings with equivalent acceptance coverage. |

**Baseline.** Source observations refer to framework revision `3dc7c91`, the documentation branch through `fcd4b85` and separately identified pending changes in `codex/coder-allowance`. Test names identify starting points for future coverage. Inspection alone cannot establish a pass.

**Authority.** The current [boundary](boundary-contract.md), [verification](verification.md), [loop controls](loop-control.md), [runtime safeguards](runtime-resilience.md) and [decisions](decisions.md) continue to govern execution. A change that relaxes a settled rule requires a superseding decision, scoped authorization and tests before activation. In particular, retain human acceptance at the applicable boundary, current presentation ownership, required Judge routing and explicit reconciliation for unknown paid outcomes until replaced. Pending D-33 is outside the committed baseline.

**How to assess a change.** Each numbered row pairs a requirement with its acceptance test. Link the relevant IDs to OpenSpec tasks, freeze the scenarios and expected results before implementation, and retain the original failing evidence for defect fixes. A test must exercise the affected boundary, including the rejected path. Use synthetic inputs by default. Keep project-specific fixtures, assets and private evidence outside the reusable framework.

Record the requirement ID, exact revisions and input hashes, environment, policy, scenario, expected and observed results, evidence location and hash, resource deltas and reviewer or owner decisions. Store private artifacts externally and use portable references. Report PASS, FAIL, BLOCKED, INCONCLUSIVE or NOT_APPLICABLE per row. Only an approved plan can exclude a row from a particular change. A mandatory missing, stale or inconclusive check blocks the claim. A passing subset cannot close the whole problem.

## A. Manual operations

**Baseline.** Delegated Apply, the Architect boundary, Unity CLI transport, recovery planning and OpenSpec Verify expose separate operations. An operator still coordinates setup, dispatch, evidence and handoff across them.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| A1 | Expose the same persisted state and authorization rules to conversation, CLI and the eventual visual workspace. Validate the selected planning worktree, target route, registered host, tools and pinned inputs. | Exercise configured Apply in both supported schemas. Remove the host or alter the route. The affected run stops before model dispatch or target writes, with a specific reason. No direct coding fallback occurs. |
| A2 | Schedule only eligible units under ownership, dependency, memory, session and quota limits. Use short isolated worktrees and protect human sessions. | Submit two independent units and a dependent integrator with capacity for two workers and one Editor. Observe parallel readiness, serialized Editor access and integration only after both inputs pass. Under memory pressure queue work. Preserve a user-owned Editor and uncommitted files. |
| A3 | Perform setup, scheduling, status, accounting, evidence collection and recovery classification deterministically. | Drive an authorized synthetic feature from dispatch to review. Compare the event trace to the allowed production and review calls. Require zero model calls for routine operations, zero manual shell interventions and consistent status after reconnect. |
| A4 | Stop at the correct authority boundary and keep unrelated authorized work moving. | Inject a product ambiguity. Show the blocked unit and specific decision while another unit finishes. After review, verify that acceptance of one candidate cannot authorize a different candidate, transfer, merge, push or release. Record a separate grant for each authorized effect. |

## B. Contract maintenance

**Baseline.** `core/cycles.py` checks consecutive versions, a held lease and reconciled workers. A transition alone cannot prove which earlier artifacts and checks remain valid.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| B1 | Classify a correction under existing scope as repair, a disrupted operation as recovery, and a change to frozen requirements, tests, interfaces or ownership as revision. | Feed a wrong return value, a terminated verifier and a contradictory frozen test. Only the last requests an Architect revision. No worker changes its own tests. Repair and recovery retain the contract number and spending window. |
| B2 | Compare pinned requirements, interfaces, files, ownership, tests, policies, environment and dependency revisions. Emit a reason for every preserved, revised, reintegrated or invalidated result. | In an eight-unit fixture change layout unit D. Preserve compatible A, B, C, E and F by hash, reintegrate G and renew affected H checks. Dispatch zero new production calls for preserved units. Change a shared input next and widen invalidation to every affected consumer. |
| B3 | Reuse evidence only with demonstrably compatible inputs and scope. Unknown dependencies widen checking. A preserved unit never implies final approval of a changed candidate. | Remove a dependency record or alter a reference hash. Reject unsupported reuse, run affected checks and complete the applicable final suite. Verify cannot close tasks using the old acceptance record. |
| B4 | Authorize and freeze a successor atomically under the existing transition protocol. Use only `contract_version` for the cycle. | Reject a skipped version, unresolved worker or unauthorized test change. Interrupt a valid transition after ledger update and resume twice. Observe one transition, one authorized allowance window, intact prior receipts and traceability back to the original requirement. |

## C. Judge feedback

**Baseline.** In `core/local_executor.py`, the ordinary failure path builds feedback from the gate and failed tests. A compiler failure can have no failed test names. The final-review path separately forwards findings. Both paths need a common evidence guarantee.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| C1 | Bind each finding to a stable ID, requirement, unit or related units, candidate, gate, classification, severity, disposition, expected and observed behavior, original evidence, reproduction, permitted scope and recheck. | Inject a compiler error with no failing test names. Inspect the serialized Coder request after a restart. Require the exact diagnostic code, message, relative file, line, column when present, relevant excerpt and recompile instruction. Compare against the authorized fixture verbatim. |
| C2 | Preserve original evidence independently of Judge prose. Route only authorized excerpts to the proper recipient. | Supply a failing assertion, a screenshot region and a motion interval. Resolve each reference to the correct revision and reproduction conditions. Withhold an unauthorized capture or corrupt a required reference. Block the affected request and report the missing evidence without leaking private data. |
| C3 | Keep classification per unit, preserve shared attribution and distinguish test-author feedback from implementation feedback. | Trigger a two-unit interface failure and a separate test-author defect. Preserve both related units, route ambiguity to independent review and keep test feedback out of unrelated Coder prompts. Replay retains IDs and does not duplicate findings. |
| C4 | Consolidate compatible review, retain mandatory independence and prevent preferences from expanding repair scope. | Present a duplicate issue, a newly discovered mandatory violation and an optional style suggestion. Reopen only applicable blocking work. Reject self-review and any Judge attempt to edit tests. Verify a mandatory final review remains funded. |

For a deterministic failure with unambiguous attribution, the target policy permits direct repair routing only after the applicable Judge rule is explicitly superseded. Test both the existing route and the newly authorized route separately. The latter spends zero Judge calls rediscovering the diagnostic and preserves required independent review.

## D. Oversized units

**Baseline.** Context assembly in `core/local_executor.py` collects files owned by every active unit alongside the specification and profile rules. Pending compact edits reduce output for selected stages. They do not by themselves bound input.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| D1 | Assess expected input, output, independent responsibilities, dependencies, verification scope and repair history against configured limits before dispatch. | Use a small local change and a mixed-responsibility unit projected over its cap. Dispatch the first. For the second, report the limiting factor and request decomposition or authorized reassessment before a paid call. No universal source-line limit decides eligibility. |
| D2 | Supply mandatory constraints, assignment, relevant requirements, exact diagnostics, symbols and direct interfaces. Expand by recorded need under the same authorization. | Put a unique marker in an unrelated active file beside a large component. The initial local repair contains the enclosing method and needed declaration, excludes the marker and whole component, and uses fewer input tokens than broad context. If mandatory constraints cannot fit, stop before dispatch. |
| D3 | Apply compact edits only against the pinned source and permitted stage and ownership. Validate the entire result before writing. | Apply a targeted edit and compare the reconstructed file byte-for-byte with expected output. Reject stale, ambiguous, overlapping, out-of-range, unowned or frozen-test edits without partial writes. Rerun compilation and affected tests. |
| D4 | Detect repeated truncation or lack of progress. Change the approach within authority or escalate. | Repeat a fixture failure to its configured bound. Observe no further identical paid request, no silent ceiling increase, an intact last verified candidate and an actionable split proposal. Compare total repair usage under J. |

## E. Multidisciplinary production

**Baseline.** The [Unity CLI transport](unity-cli.md) supports refresh, compilation and tests. Those results alone cannot demonstrate authored geometry, scene composition, animation, UI behavior or visual fidelity. Current D-24 presentation restrictions remain in force pending an approved extension.

Use a portable character-preview exercise with an approved style, two poses, a control panel and a visible face constraint. Controlled synthetic fixtures test routing. Live evidence is required to claim production capability.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| E1 | Discover assets by stable identity, provenance, permitted use, compatibility and dependencies. Prefer reuse and adaptation. | Supply one compatible model, a missing texture and a restricted alternative. Reuse the compatible model, identify the missing dependency and exclude the restricted source. No paid generation or external transfer occurs without scope and destination authorization. |
| E2 | Inherit applicable game, module, feature and asset-family baselines. Gate expensive production on approved new direction. | An unchanged style reuses approval. A novel style permits bounded exploration and an in-engine preview, then waits for the human. A worker attempting to replace the approved comparison image is rejected. Placeholder engineering can continue. |
| E3 | Author and publish revision-bound assets through authorized adapters. Verify source, export and imported result. | In isolated tools exercise Blender mesh, UV, skeleton and animation inspection, texture and material preparation, shader compatibility, prefab references, camera placement and UI binding. Preserve editable sources and hashes. A broken bone binding or missing material fails before publication. |
| E4 | Capture structural, behavioral, visual and temporal evidence in the correct session. | Pin candidate, scene, resolution, camera, lighting, locale, render settings, seed and animation time. Capture both poses and the transition. Inject a face occlusion, text overflow and foot penetration. Identify each region or interval despite a high global similarity score. Reject evidence from the wrong build. |
| E5 | Verify the integrated user journey and obtain candidate-specific review. | Exercise preview, confirm, cancel and restart in the Editor and target player. Compare applicable performance limits. Show launch instructions, side-by-side references, motion and limitations. An inconclusive input simulation stays visible. Only an authorized alternative can satisfy the check. Record independent review and separate human behavior and visual decisions. |

The exercise establishes only the paths actually demonstrated. Extend the same source, authorization, output and evidence checks to each additional capability before advertising support. Keep engine details behind adapters.

## F. Recovery and budgets

**Baseline.** The governor, recovery grants, operation journal and usage ledger already protect important effects. Pending changes include successive extensions, compact output handling and D-33 renewal. Treat them as candidate work until G and H establish their status.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| F1 | Resume from durable identity, leases, checkpoints, hashes, effects and receipts. Never depend on chat history. | Interrupt before dispatch, after a Git effect and before a verification receipt. Restart twice from a fresh process. Reuse proven effects, reconcile ambiguous ones and show one recorded effect per identity. A second live worker cannot acquire the same work. |
| F2 | Account separately for non-dispatch, known usage and uncertainty. Never infer zero consumption from a missing patch. | Prove non-dispatch and release its hold. Charge confirmed unusable output and actual overruns. Retain full unknown reservations across restart and revision. Settle a late receipt once, including duplicate delivery. Conflicting receipts block reconciliation. |
| F3 | Require authority for every fresh paid replacement. Preserve protected final review capacity and reject unauthorized fallback or overages. | Under current rules unknown results stop for explicit reconciliation. Under a separately approved future policy, try one eligible replacement with a distinct ID and retained earlier hold. Deny requests outside unit, contract or parent limits and when final review would become unaffordable. |
| F4 | Distinguish ceilings, allowances, actual usage, holds and forecasts. Only an authorized successor renews current capacity under parent limits. | Apply two separately authorized extensions and replay each grant. Count each once. Resume and repair do not renew. A valid successor opens one fresh window with no carryover, preserving cumulative debits, reservations, lineage and the 50,000-token Coder output ceiling. Reject a revision solely intended to bypass exhaustion. |
| F5 | Report each resource independently and deterministically. Reserve conservatively where providers cannot enforce limits. | With 500,000 input tokens allocated, 180,000 used, 40,000 active and 50,000 unresolved, report 230,000 remaining (46%) before protected capacity. With missing provider telemetry show quota unavailable. Never label 46% as subscription quota. |
| F6 | Preserve isolated candidates and recover only owned resources. | Simulate a verifier crash, low memory, a missing worktree and a dirty conflicting checkout. Restore proven state on a short path, queue resource-intensive work and stop on uncertain user changes. Compare user files and sessions before and after. A status query changes no execution state. |

## G. Source consolidation

**Baseline.** At inspection the original checkout was at `1c16015`. The implementation branch at `3dc7c91` was ten commits ahead. It had 24 tracked modifications and two untracked files, `src/unity_coder/core/compact_edits.py` and `tests/test_compact_edits.py`. The design branch at `fcd4b85` carries the approved Markdown and Word edition. These observations are a starting inventory, never a deletion list.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| G1 | Refresh the inventory before any consolidation. Preserve branch tips, ancestry, staged and unstaged changes, untracked sources, tests and unrelated user files. | Produce a private manifest with relative paths, hashes, ownership and intended disposition. Demonstrate recovery of pending framework files in isolation. Any drift, unknown ownership or missing source stops affected integration. |
| G2 | Compare ancestry and unique patches in an isolated feature worktree. | Map each branch delta to already included, integrated, deliberately retained separately or deferred with rationale. Reconcile every pending file including both compact-edit files and pending decision changes. No unexplained omission, duplicate application, project data or private runtime evidence enters the framework. |
| G3 | Establish one reproducible candidate and accurate discovery instructions. | From a clean checkout verify installation from pins, offline regressions, graph discovery, documentation links, policy references and compatibility fixtures. Identify the candidate by exact commit. A second checkout reproduces the result without the old worktree. |
| G4 | Preserve authority and rollback boundaries. | Compare original worktree manifests after the rehearsal. Document the source mapping and rollback reference. No cleanup, mainline update, push or branch retirement follows from passing tests. Promoting a canonical branch requires its own decision. |

## H. Framework verification

**Baseline.** Existing suites cover delegated Apply, graph execution, review, transition and recovery. They provide regression anchors. New failure modes need independent evidence at their actual boundaries.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| H1 | Freeze offline tests with deterministic providers, fake tools, clocks, fixtures and private temporary repositories. | With no network, provider credentials or Unity installation, run the full suite. Exercise malformed and interrupted responses, exhausted budgets, corrupt artifacts, stale revisions, forged approvals, case-sensitive paths and overlapping ownership. Require zero external calls, no unauthorized writes and the expected stop or recovery for each case. |
| H2 | Verify orchestration under interruption, concurrency and restart. | Race two workers for one lease, crash between reservation and receipt, replay a transition and resume from fresh state. Compare normalized traces, resulting hashes and ledger totals to the uninterrupted reference, accounting separately for actual interrupted requests. |
| H3 | Verify release readiness using pinned dependencies and separate live evidence. | Record results of `uv sync --frozen`, `uv run pytest -q` and `uv run langgraph dev --allow-blocking`. Confirm the expected graph compiles and is listed. Run applicable authorized provider and production-tool smoke checks separately. Report unavailable live checks as blocked and never count offline doubles as live proof. |

Regression anchors include `test_delegated_apply.py`, `test_local_executor.py`, `test_cycle_transition.py`, `test_production_effect_recovery.py`, `test_review_accounting.py`, `test_unity_cli.py` and the pending `test_compact_edits.py`. Name additional tests by the behavior they protect.

## I. Compatibility

**Baseline.** Contracts, profiles, private checkpoints, usage records, archived OpenSpec tasks and accepted evidence have different lifetimes. An old record can remain readable without being safe to execute.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| I1 | Publish a compatibility matrix per artifact and schema revision. Distinguish readable, resumable, migratable, archival-only and unsupported inputs. Keep storage schema versions independent of `contract_version`. | Test a supported older fixture, a current fixture, a future format and a truncated record. Unknown or corrupt inputs return explicit diagnostics without mutation, dispatch, implied approval or budget renewal. |
| I2 | Migrate on an isolated copy with source hashes, reversible mapping and verified completion. | Interrupt conversion, restore the original and run migration twice. Require equivalent normalized output, original bytes intact, no duplicate receipts, unchanged cycle, grant history, confirmed usage and unresolved holds. Verify both old and new evidence references. |
| I3 | Preserve accepted history and distinguish it from current execution authority. | Reopen an archived change and resolve task, contract, accepted candidate, Judge and human evidence. Alter a candidate hash or remove a required provider capability. Historical inspection remains available where valid. Resume and delivery fail closed on incompatible state. |

## J. Efficiency measurement

**Baseline.** Operation receipts and usage records are inputs to a benchmark. A lower prompt size in one repair does not establish lower total cost per accepted feature.

| ID | Required behavior | Acceptance scenario and evidence |
|---|---|---|
| J1 | Establish a pre-change reference before optimizing. | Pin a reproducible framework revision, synthetic feature, starting files, tests, model and tool settings, tokenizer, cache policy, budgets and acceptance criteria. Include a clean run, a local diagnostic repair, an oversized component, an interrupted request and a visual revision. Separate simulated counts from actual provider receipts. |
| J2 | Attribute consumption by feature, contract, unit, role, stage, attempt and outcome. | Reconcile totals with F including rejected output, retries, replacements and outstanding reservations. Report input, output, caching, calls, review share, repeated context, time, manual interventions, first-pass success, revisions, escaped defects and accepted features. Report unavailable values explicitly. |
| J3 | Compare matched workloads with the same quality obligations. | Publish paired before and after results, sample counts, variation and confounders. For the deterministic repair require less input and output than broad context and full-file regeneration, identical expected changes, zero unrelated transmissions and zero contract renewals. Routine operations require zero AI calls. |
| J4 | Prevent savings through reduced coverage or omitted failures. | Compare required checks, blocking defects, final review and human acceptance. Reject a cheaper run that skips any required gate. Include failed attempts in the numerator. With zero accepted features report the ratio unavailable and the failed outcomes. Never infer subscription quota or money saved from token counts. |

For each comparable resource, divide all attributable consumption in the matched workload by its accepted feature count. Report unresolved exposure separately. Keep provider units separate unless an approved conversion exists. Set workload-specific improvement targets and repetition counts before collecting results. Treat unmatched or incomplete measurements as inconclusive. No universal savings percentage is assumed.

## Closure record

For each proposed change, publish a table with one row per applicable ID and the actual evidence references. Summarize remaining blockers, authority decisions, migration impact and measured cost changes. An issue closes only when all mandatory rows for that issue pass on the identified candidate and its required approvals are recorded. Keep deferred work visible. Engineering acceptance does not grant release authority.
