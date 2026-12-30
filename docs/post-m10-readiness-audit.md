# Rehearsal readiness after M10

**Audit date** 2026-12-30 · **Revision** `334460fee6fc660bfb4dce37f236108f4908d0f5` · **Status** Proposed scope for owner review

## Decision

Proceed with **M11, a reproducible framework baseline**. Hold a general release and a real project pilot. Begin **M12, self-service onboarding and operation**, against that baseline. The first practical test of adoption is whether a second developer can run a disposable target using the checked-in instructions without writing a host or borrowing the original operator's files.

The owner accepted assessment `28692516` for one synthetic Windows study. That decision stands. This audit reviews what a new operator can reproduce from Git. It grants no permissions, changes no approved requirements and adds no rows to the original acceptance matrix.

| Decision | Finding | Evidence still needed |
|---|---|---|
| Reuse the framework core | Supported within tested scope | Preserve the existing negative controls and compatibility reference on the release candidate |
| Install from a source checkout | Passed on the audit machine with populated caches | Second clean environment, pinned candidate identity and rollback drill |
| Delegate from a fresh target | Blocked pending host installation and binding | Independently installed reference host, positive and negative routes for both schemas |
| Run a Unity feature without private glue | Blocked for the tested typed interface | Verified native signature projection, readiness handling and documented tool boundaries |
| Transfer the M10 result to another project | No evidence of portability yet | New target-specific authority, evidence, budget and isolated pilot after M12 |

## Evidence and limits

The [roadmap](implementation-roadmap.md), [capability specification](framework-capabilities.md), [traceability matrix](requirements-traceability.md) and [M10 report](../openspec/changes/archive/2026-12-30-rehearse-end-to-end-production/verification.md) are the evidence base. The audit used an external worktree and a new Python environment. It inspected public repository records and existing Git metadata. No access to private study inputs was needed.

- Compared the ten roadmap rows with the published PASS table. The 110 distinct lead IDs (69 capabilities and 41 engineering criteria) and Q1–Q12 account for 122 unique rows with evidence prefixes. Across the 14 commits after roadmap commit `d7a76f5`, 47 new archived task lists have 47 verification reports and no unchecked tasks. Counts establish traceability. They do not independently certify the private observations.
- Fresh offline installation with `uv sync --frozen --offline` and `pnpm install --frozen-lockfile --offline` succeeded. OpenSpec 2.0.0 passed all 27 strict checks. The four targeted suites below passed 30 tests in 173.56 seconds. No model or Unity credentials were needed.
- M10 tasks 5.2–5.4 record 1,828 passing tests, discovery of the 13-node graph and a later 223-test verification run. These are historical results. This audit did not repeat that full run, dispatch providers, reopen the private ledger, run creative tools or a player, or perform delivery.
- The accepted study used five runs for one feature. Its 18 settled requests include 8 Coder and 10 Judge requests, 212,333 input and 21,590 output tokens, two human revisions and verifier recovery. The published report shows no outstanding holds. Both role allowances were exhausted. One observation cannot establish a typical cost, first-pass rate or intervention saving. Currency, subscription quota, end-to-end elapsed time and total interventions remain unknown.

### What transfers from each milestone

| Milestone and principal handoff | Reusable result | Boundary to test during adoption |
|---|---|---|
| M01 `45e4b65` | Reference replay and source inventory | Retain the historical reference independently of a new release |
| M02 `127afdf` | Scoped authority, distinct review decisions, retained regressions | A host must authenticate the actor and exact operation |
| M03 `b8c1bb0` | Ledger, holds, restart and recovery | No old grant or balance moves to a new target |
| M04 `d1a4a77` | Pinned context, scoped edits and artifact publication | Bind the target’s paths, disclosure and ownership policy |
| M05 `7769817` | Design register, typed contracts and frozen checks | Test type projection against the real adapter |
| M06 `3c270db` | Scheduling and shared controls | Exercise an installed host without fixture substitution |
| M07 `018468d` | Asset identity, authorization and creative baselines | Target supplies rights, tools, inventory and approved references |
| M08 `fca8cb9` | Media verification and retention | Probes and measurements depend on tooling, content and hardware |
| M09 `a24b993` | Playable review, verified archive and controlled transfer | Require fresh decisions and a separately authorized destination |
| M10 `334460f` | Assessment, successor validation and end-to-end evidence | Rehearsal host, input bindings and evidence readers were operator supplied |

## Findings and priorities

**F1 · Release identity.** [source_pin](../scripts/production_rehearsal.py) combines HEAD with raw file hashes. Across the 396 selected paths the fresh checkout produced `312379ed20935990dd4b9e992d4c23c19730da34613d1fcccbb7d9e70a57740f`. Holding those bytes constant and using the recorded parent identity `a24b993` reproduced `51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557` from task 5.2. This diagnostic explains the difference. It cannot stand in for a new decision or authorize comparison under a substituted HEAD. Archive evidence must remain attached to its original identity. Document checkout line-ending settings since the hash uses file bytes.

**F2 · Release and handoff ambiguity.** At the branch check, GitHub default `codex/framework-implementation` and `main` were respectively 32 and 38 commits behind M10 with no unique commits on either side branch. Recheck before promotion. [Quick start](../QUICKSTART.md) still calls `0835b0d` the latest verified workflow. [Handoff](../HANDOFF.md) opens with M01 and the December 15 checkpoint. [Package metadata](../pyproject.toml) names unity-coder 0.1.0 and has no console script. No tracked GitHub Actions workflow was found. The primary checkout is older. Of 22 pre-audit worktrees, three had local changes. No checkout is safe to discard based on branch ancestry alone.

**F3 · Host bootstrap.** A clean environment exposed zero `unity_coder.apply_hosts` registrations. Selecting a deliberately absent provider and running `python -m unity_coder.cli control onboard --root . --change audit-probe` returned blocked, exit 2, with a generic host/worktree remedy. This probes missing registration only. [Host selection](../src/unity_coder/delegated_apply.py) correctly demands exactly one provider. [Shared controls](../src/unity_coder/production_controls.py) themselves require a host. [Registered handoff tests](../tests/test_successor_handoff.py) substitute entry-point discovery. Installation alone cannot enable target delegation. Unconfigured ordinary Apply can still take the direct route described in the [README](../README.md). Keep framework development distinct.

**F4 · Typed Unity interface.** [Compiler projection](../src/unity_coder/core/contract_compiler.py) passes the full provides value as signature. For symbol Caption and source `public class Caption {}`, [UnityAdapter](../src/unity_coder/adapters/unity/__init__.py) returned zero parse violations and respectively 1, 0 and 1 interface violations for `behavior:class Caption`, `class Caption` and `class Other`. This independently reproduces the adapter half of the mismatch in M10 task 4.2. The study used a private adapter. Preserve typed graph validation and keep native syntax behind the stack boundary.

**F5 · Recovery and observation.** M10 task 4.3 records successful compilation followed by COMMAND_FAILED before a test ticket and a bounded read-only wait in the private host. This differs from the intermittent Windows admission error recorded in 5.2–5.4, whose cause remains unknown. Neither observation justifies general retries. [Rehearsal operations](production-rehearsal.md) also depend on trusted resolvers and original evidence. The checked-in measurement command does not provision the live host, private reader or owner callback.

**F6 · Intervention cost.** Shared CLI and conversation operations, review UI and a ledger already exist. The remaining work is to connect and measure them. The study mixed genuine decisions, research corrections and routine operational recovery. Counting chat turns as approvals would misstate autonomy. See [DEV-001 through DEV-005](framework-capabilities.md#dev-001) and the [control interface](delegated-apply.md).

## M11 proposal — establish a reproducible baseline

**Exit decision.** Can a maintainer independently build, identify, verify and roll back this exact candidate? Scope covers F1–F2 and the Windows guard observation in F5. Use existing framework-source-preservation, framework-compatibility, assessment-evidence and production-rehearsal specs. Start with ARC-001, ARC-003, ARC-004, G1–G4, I1–I3 and J1. The following are proposed adoption checks.

| Order and suggested OpenSpec change | Required demonstration | Stop or rollback |
|---|---|---|
| 11.1 `establish-release-baseline` | Record exact Git remote tips, ancestry, tracked source and lock manifests, environment, exclusions, evidence references and current worktree ownership. Require a per-checkout disposition. Reconcile the old and new source identities without changing historical records. Reject a changed source, omitted input, wrong parent or leaked private file. | Stop on divergence or missing provenance. Preserve the M10 branch and every existing checkout. |
| 11.2 `refresh-framework-handoff` | Update README, AGENTS, HANDOFF, QUICKSTART and the design index together. Identify supported setup, correct release identity, target versus framework Apply, current hosts, cost limits, demonstrations and recovery. Have a second operator locate each entry point from the README. | Keep changes reviewable in a separate branch. No changes to settled decisions or the approved matrix. |
| 11.3 `qualify-release-candidate` | Pin a candidate before testing. Rebuild in two fresh source checkouts, one independent of the developer's user environment. Verify dependency and content manifests, deliberate drift rejection, complete offline suite, graph discovery, strict specs and compatibility replay. Capture Windows guard diagnostics with a concurrent negative control. Restore an isolated prior copy and verify its state and ledger. | A mismatch, unexplained failing run, lost receipt or unsafe recovery blocks promotion. Keep reports outside the pinned tree so recording evidence does not silently change HEAD. |

**Promotion policy.** Prefer a versioned source checkout as the first supported distribution. Defer a wheel-only promise until the CLI, skills, schemas and external resources are accounted for. Recommend `main` as the eventual canonical branch. Refresh remote heads, check branch protections, integrations and rollback references, and ask for a separate promotion decision. Merging, changing the GitHub default, tagging, publishing and removing worktrees are separate operations. No version number is assigned here.

## M12 proposal — make onboarding and recovery repeatable

**Exit decision.** Can a second operator use the documented package and configuration on a new disposable target, with no handwritten Python, injected test provider, private M10 helper or copied grant? Scope covers F3–F6. Reuse production-controls, production-authority, production-contracts, execution-ledger, execution-lifecycle, playable-review and controlled-delivery. Trace DEV-001–005, AUT-001–005, TOL-001–004, EXE-001–005, RES-001–006, A1–A4, F1–F6 and J2/J4 to the specific checks in each proposal.

| Order and suggested OpenSpec change | Acceptance demonstration |
|---|---|
| 12.1 `diagnose-target-readiness` | Before host loading, report framework and selected target identities, protected roots, schema routing, installed host count and compatibility, tool availability and precise remedies. Distinguish unset, missing, ambiguous, incompatible and unauthorized providers. Setup previews its edits, is idempotent, and refuses conflicting overrides. Both spec-driven and superpowers must block unready target execution without direct coding. Missing optional tools must leave unrelated operations available. |
| 12.2 `package-reference-execution-host` | Install a versioned host through normal entry-point discovery in a new environment. Document operator-owned bindings, secret sources, authority, snapshots and evidence resolvers. Use an offline disposable profile by default. Verify two roots cannot exchange credentials, approvals or writes. Exercise successful registered Apply, independent review and separate human decisions across restart with no fixture monkeypatch. |
| 12.3 `verify-unity-host-boundaries` | Validate type, symbol and native signature through compiler and adapter together. Reject malformed prefixes, wrong declarations and ambiguous matches. Test bounded read-only polling before a ticket, timeout, lost acknowledgement and a ticket already issued. Prove no duplicate launch, test, dispatch or charge. Run one separately authorized disposable Editor and player check before claiming live Unity support. |
| 12.4 `rehearse-guided-adoption` | A second operator follows one documented path from onboarding through proposal, delegated Apply, pause, fresh-process resume, revision, review, Verify and a disposable archive. Compare conversation, CLI and visual workspace IDs, next actions and accounting. Exercise stale approval, an unknown hold and denied delivery. Reopen evidence from a fresh process. Any actual transfer needs its own authorization. |

12.2 and 12.3 can be developed independently once the host interface is agreed. Integrate both before 12.4. Prefer extending existing module commands. A new command name is optional. Keep stack-specific translation in the adapter, authentication and privileged operations in the trusted host, and project settings, creative inputs, probes and decisions in the target Harness. Do not package the original study host or ship its data.

**Measure the adoption exercise.** Require zero framework source edits by the operator, zero unplanned helper scripts, zero model calls for passive inspection, zero duplicate effects and zero unauthorized fallback. Report setup time, manual steps, prompts by reason, retries, held and settled usage by role and the number of accepted features. Record unavailable telemetry explicitly. Keep scope, spending increases, unknown paid outcomes, creative decisions and delivery under their existing authorities. Set improvement targets only after a comparable second observation.

## Decision after M12

Proceed to a bounded real-project pilot only after both exit decisions are recorded and the target owner approves its own scope and budget. A failed check retains the prior baseline and reopens the smallest affected change. Game work, automatic migration of existing Harness repositories, a new orchestration engine, local model support and changes to approval policy are outside this audit.

## Reproduction notes

Run from a clean checkout at the audited revision. Use a fresh external environment and an unused short temporary directory. The following commands install from existing caches and run the audit subset.

```powershell
uv sync --frozen --offline
pnpm install --frozen-lockfile --offline
pnpm exec openspec validate --all --strict
uv run --frozen --offline python -B -m pytest -q -p no:cacheprovider tests/test_delegated_apply.py tests/test_production_controls.py tests/test_rehearsal_journey.py tests/test_successor_handoff.py --basetemp <fresh-private-temp> --tb=short
```

For F1, inspect [source_pin](../scripts/production_rehearsal.py) and compare its output with task 5.2. For F3, enumerate the `unity_coder.apply_hosts` group via Python package metadata before loading a provider. For F4, call [check_interfaces](../src/unity_coder/adapters/unity/__init__.py) with one Interface per signature against the same in-memory file. No Editor launch is required for that parser check.
