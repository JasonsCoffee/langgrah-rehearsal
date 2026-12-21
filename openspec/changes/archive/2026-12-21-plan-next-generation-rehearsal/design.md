# Design

## Context

**Rehearsal next-generation implementation roadmap** — proposed sequence against revision `7563bc3`. Start with source preservation and finish with an independently reviewed playable rehearsal. All milestones are pending. See proposal.md for the planning boundary.

Use the [approved architecture](../../../../docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md), [capabilities](../../../../docs/framework-capabilities.md), [engineering criteria](../../../../docs/engineering-requirements.md) and [matrix](../../../../docs/requirements-traceability.md) together. The first two establish intent and observable behavior. The latter two supply mandatory engineering scenarios and dependency edges. The 41 criteria are obligations across 69 capabilities, not 110 independent work packages.

## Goals / Non-Goals

**Goals.** Preserve the working delegated pipeline, fix evidence and cost defects early, then build design conversion, autonomous execution and creative production on measured foundations. Each milestone ends with a demonstration, an evidence record and a recoverable revision.

**Non-goals.** This change does not run those milestones. No source consolidation, production code, live subscription requests, local AI model support, dependency installation or delivery is included. The schedule makes no calendar or savings promises.

## Decisions

### Delivery sequence

Each row gives the first accountable milestone for each ID. Read capability IDs left to right within a row. All direct prerequisites occur earlier in this order. Start each row after the preceding milestone's required gates pass. The detailed matrix permits independent work within a row when prerequisites, budget and exclusive ownership allow. Priority alone would put some controls ahead of their prerequisites. A single rewrite would hide regressions and couple unrelated approvals.

| Milestone | Capabilities in dependency order | Engineering criteria led here |
|---|---|---|
| M01 Preserve sources and establish the reference | ARC-001, ARC-003, ARC-004 | G1, G2, G3, G4, I1, I2, I3, H1, J1 |
| M02 Enforce authority and improve repair evidence | AUT-001, AUT-002, AUT-003, AUT-004, AUT-005, JDG-002, JDG-003, JDG-001, JDG-004 | C1, C2, C3, C4 |
| M03 Make recovery and accounting reproducible | RES-001, RES-006, EXE-002, EXE-004, EXE-003, EXE-005, RES-002, RES-004 | F1, F2, F3, F4, F5, F6, H2, J2 |
| M04 Limit context and publish compatible work | KNW-001, KNW-002, KNW-005, KNW-006, COL-001, COL-002, COL-003, COL-004, RES-003 | D2, D3, J3 |
| M05 Compile design intent into contracts | ARC-002, GDM-001, GDM-002, GDM-003, GDM-004, GDM-005, PLN-001, PLN-002, PLN-003, PLN-004, PLN-005, VER-001, VER-005 | B1, B2, B3, B4, D1, D4 |
| M06 Run delegated work from shared controls | EXE-001, RES-005, TOL-001, TOL-002, DEV-001, DEV-002, DEV-003 | A1, A2, A3, A4 |
| M07 Establish asset and creative controls | KNW-003, KNW-004, VER-002, VER-003, TOL-003, TOL-004, ART-001 | E1, E2 |
| M08 Produce and verify an integrated scene | ART-002, ART-003, ART-004, ART-005, VER-004, JDG-005, DEL-001, VER-006 | E3, E4 |
| M09 Review, verify and deliver a candidate | DEV-004, DEV-005, DEL-002, DEL-003, DEL-004 | E5 |
| M10 Rehearse the whole lifecycle | Integrated replay of all prior rows | H3, J4 |

A lead milestone establishes the check and proves the paths available there. Repeat it at every later linked capability in the matrix. For example, M02 tests evidence routing with synthetic visual inputs. M08 repeats it with actual captures. M06 proves shared operations without a visual client. M09 reruns the same checks through that client. A later obligation stays open until observed. No synthetic pass substitutes for live or human evidence.

### Milestone outcomes and proposed change boundaries

Use the suggested change names as starting points for future OpenSpec proposals. Split a milestone further at distinct test, ownership or approval boundaries. Each new change must name its subset of IDs, affected existing specs, dependencies, acceptance checks and rollback point.

#### M01 Preserve sources and establish the reference

**Start with `preserve-framework-baseline`.** Refresh the Git inventory before writing anything to source. Map branch ancestry, staged and unstaged deltas and untracked files in a private hash manifest. Rehearse reconstruction on an isolated copy before integrating a unique patch. Treat the 24 tracked edits and two compact-edit files observed on codex/coder-allowance as a snapshot to recheck. Separate pending decision changes from accepted policy. Stop on unexplained drift or unknown ownership.

**Then propose `verify-framework-compatibility`.** Freeze all five J1 inputs and measure the unoptimized reference before absorbing any optimization. Record unsupported paths as missing evidence. Prove adapter isolation and case behavior, publish the storage compatibility matrix and exercise reversible migration twice on copies. Exit with a candidate hash reproducible in two clean checkouts, an accounting comparison, unchanged original manifests and rollback references. Designating a canonical branch is a separate decision.

#### M02 Enforce authority and improve repair evidence

**`enforce-production-authority` then `preserve-repair-evidence`.** Bind grants to scope, actor, destination and revision. Test revocation, refusal, human steering, disclosure and self-review before changing dispatch. Connect original diagnostics to the serialized repair request in core/local_executor.py. Inject an error with no failed test names and require the full authorized location and message after restart. Prove duplicate handling, per-unit shared attribution, independent final capacity and bounded escalation. Exit with the request comparison and a reviewer-access audit.

#### M03 Make recovery and accounting reproducible

**`reconcile-execution-ledger` then `resume-authorized-work`.** Exercise budget, governor, cycles, journal and effects together. Freeze race and crash fixtures before altering checkpoint semantics. Demonstrate idempotent renewals, a late receipt after interruption, conservative holds, current explicit reconciliation and denied fallback. Keep pending D-33 behind its decision gate. Route by provider capability and available subscription. Show forecasts, protected final review, no unauthorized charges and a fresh-process resume with no duplicated effects. Preserve separate before and after ledger snapshots.

#### M04 Limit context and publish compatible work

**`scope-worker-context` then `publish-production-artifacts`.** Build a rebuildable scoped index, role handoff and bounded retrieval. Expand only on demonstrated need. Validate compact edits against exact source bytes before writes. Bind consumers to published revisions, invalidate affected results and retain recoverable history. Exit with zero unrelated marker leakage, equivalent resulting bytes, reduced input and output on the matched repair, and a clean replay after index loss and session replacement.

#### M05 Compile design intent into contracts

**`synchronize-game-design` then `compile-production-contracts`.** Prove a synthetic specialist registers without core edits. Normalize design and owner decisions in a Harness fixture. Change one of ten requirements, reorder the others and preserve unaffected identities. Generate the interface graph, sized assignments and common contract envelope deterministically. Reject cycles and scope expansion. Freeze V1–V7 applicability and exercise blocking verdicts. Exit with matching canonical output on repeat generation, a trace from source to checks and an eight-unit successor report proving selective reuse.

#### M06 Run delegated work from shared controls

**`schedule-production-resources` then `unify-production-controls`.** Connect the graph to capability discovery, session ownership, memory limits, provider quotas and delegated preflight for both supported target schemas. Exercise two ready workers and one exclusive verifier. Demonstrate CLI and conversational operations against one persisted record, including status, scope changes and pause. Exit with zero model calls for deterministic operations, no direct Apply fallback, preserved user sessions and a progress report identifying the next authorized action.

#### M07 Establish asset and creative controls

**`index-production-assets` then `authorize-creative-tools`.** Index native IDs, rights, dependencies and cached previews. Prove reuse before generation and approval inheritance before new direction. Test constrained scripts in an isolated host, session identity and actual CLI or authorized extension evidence. Exit with an approved representative preview, separate design and regression references, a denied unsafe script and no repeat rendering for unchanged preview keys. A missing production capability blocks the affected live claim.

#### M08 Produce and verify an integrated scene

**`produce-character-preview` then `verify-integrated-media`.** Use a portable character, two poses, a transition and a localized control panel. Verify editable Blender sources, mesh, rig, textures, shader and import before integration. Exercise each claimed provider including audio through its authorized adapter. One scene writer replaces the placeholder only under approved presentation rules. Inject a broken binding, occluded face, overflow, foot penetration and performance breach. Exit with controlled comparisons, rubric findings and corrected Editor and player evidence. Unsupported formats remain unverified.

#### M09 Review, verify and deliver a candidate

**`review-playable-candidates` then `verify-controlled-delivery`.** Compare workspace and CLI state, launch the exact candidate and present references, motion, checks and limitations. Request a larger preview with fixed feet. Preserve unrelated logic and invalidate superseded approvals. Capture independent and human decisions. Reconcile OpenSpec tasks and Verify against the accepted revision. Exercise authorized sync, archive and interrupted feature delivery on disposable repositories. Exit with resolvable evidence after archive, one delivery receipt and denied ungranted merge, push and release.

#### M10 Rehearse the whole lifecycle

**`rehearse-end-to-end-production`.** Repeat all five J1 workloads under matched conditions and complete an authorized live feature from source import through isolated delivery. Include an interruption and a human revision. Recheck the full matrix, review authority, retained history, build and performance evidence. Exit with per-ID results, comparative resource use including failures and holds, real tool and provider receipts separated from simulations, and explicit human acceptance. Missing evidence limits the claim. Never infer release authority from rehearsal success.

### Engineering gates for every future change

1. Independent test authors pin synthetic inputs, scenarios, controls and failure expectations before implementers receive work. Record behavioral RED where applicable, freeze hashes, run GREEN and verify refactoring. Test or contract defects return to planning. Keep implementation units out of their own frozen tests.
2. Keep core stack-neutral. Use StackAdapter rules for path identity, preserve generated-file ownership exemptions, check reference integrity, classify defects per unit and keep verification blocking. Maintain `contract_version` as the sole cycle number. Keep runtime contracts at `specs/<NNN-feature>/contract.v<N>.json` alongside spec.md. Planning files never replace them.
3. Before claiming a framework phase, record `uv sync --frozen`, `uv run pytest -q` offline without Unity or provider credentials, and `uv run langgraph dev --allow-blocking` with observed graph discovery. Exercise H1–H3 throughout. Apply I1–I3 to durable changes and J1–J4 to every efficiency claim. Flag dependencies before introduction.
4. Honor every capability's Offline, Live or Review method, including negative tests. Run authorized live checks separately. Log exact candidate, policy, inputs, environment, commands, observed outcomes, evidence hashes, costs, decisions and blockers per ID. No advancement past failed, blocked or inconclusive mandatory checks. Only approved exclusions permit NOT_APPLICABLE. Never mark a partial phase complete.

## Risks / Trade-offs

- **Policy drift** → Preserve architect-execution requirements for separate Judge models and routing. Require a reviewed superseding decision before relaxing them. Keep D-26 revision-specific human approval. Under execution-lifecycle and D-31 preserve unknown usage and explicit reconciliation. Resolve D-33 against existing budget rules before activating renewal. Add future deltas wherever behavior changes.
- **Creative work bypasses frozen inputs** → Preserve D-24 and presentation-baseline until explicit replacement authority exists. Prepare separate immutable revisions and retain parallel-tdd isolation, sequential integration and blocking verification.
- **Savings are overstated** → Pin workload, tokenizer, model, tool settings, cache, samples and quality goals before measurement. Report resource units separately. Keep the 50,000-token Coder ceiling, protect final review, prohibit unapproved overages and report missing quota as unknown.
- **Large phases recreate expensive contracts** → Use the milestone as a review boundary. Divide work into independently testable changes before dispatch. Keep project assets, private receipts and worktrees outside framework source.

## Migration Plan

Publish this reviewed sequence as a portable document and index link during a future documentation Apply. Verify equality of the ID sets and dependency order against the approved matrix. Roll back publication by reverting only those documentation changes. Implementation starts separately with M01. Thereafter retain the prior verified revision, immutable input copies and ledger before each migration. On failure halt the affected work, reconcile external effects, restore only authorized isolated copies and rerun compatibility checks. No rollback erases usage, alters user work or grants delivery permission.
