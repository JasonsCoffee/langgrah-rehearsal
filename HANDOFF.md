# Handoff

Read this file, then [the design index](docs/README.md). For setup and
commands see [Quick start](QUICKSTART.md). Recreate the local environment
with `uv sync --frozen` after moving a checkout.

## Status

**M11 is preparing a release candidate.** M10 completed an owner-accepted
synthetic Windows study. M11.1 established a source baseline and corrected
the way blocked checks identify a ref or checkout. This evidence does not
qualify a release or authorize a real project deployment.

### Identify the checkout

Run `git rev-parse HEAD`, `git status --short -uall` and
`pnpm exec openspec list` in the selected worktree. Compare the revision
and pending files with the evidence below. A branch name, an empty change
list or the Python package version alone cannot establish release status.

| Evidence | Interpretation |
|---|---|
| [M01 compatibility](docs/storage-compatibility.md) | Keep `d7a76f5` as the original offline reference. Recover only on authorized copies. |
| [M10 rehearsal](openspec/changes/archive/2026-12-30-rehearse-end-to-end-production/verification.md), tasks 5.2–5.4 | The measured working tree had parent `a24b993`. The owner accepted assessment `28692516` for this study. The implementation and archive were committed as `334460f`. HEAD participates in the source fingerprint. |
| [Post-M10 audit](docs/post-m10-readiness-audit.md), findings F1–F6 | `bc44c7a` adds the audit. The same 396 measured inputs explain the differing fingerprints. Preserve the original decision against its original assessment. |
| [M11.1 baseline](openspec/changes/archive/2026-12-30-establish-release-baseline/verification.md), sections 3.4–3.5 | The observation of the audit handoff covered 1,124 tracked entries and 24 checkouts. Its private receipt describes one point in time. Recheck current state separately. |
| [W1 correction](openspec/changes/archive/2026-12-30-identify-baseline-blockers/verification.md), OpenSpec Verify | 36 offline checks passed. Diagnostics distinguish affected refs and safe checkout IDs. Existing version-one manifests remained readable. |

At the M11.2 handoff, the M11.1 tool, guide and both archives were local
additions on `codex/establish-release-baseline`. A checkout of `bc44c7a`
alone lacks them. Confirm that [the operator guide](docs/release-baseline.md)
and `scripts/release_baseline.py` exist together before relying on them.

### Scope and next decisions

- M10 traced one authorized feature through restart, revisions, independent
  review, separate behavior and visual decisions and a local transfer.
  Its 122 assessment rows include earlier evidence. The study used a private
  host, a Unity signature adapter and a bounded readiness wait. Its 18 calls
  are historical usage. Elapsed time, currency and remaining subscription
  quota were unavailable. An intermittent Windows admission error remains
  unexplained. Never infer retry permission from a passing rerun.
- M11.2 refreshes this handoff. M11.3 still needs an exact candidate,
  independent environments and an isolated rollback drill. Branch promotion,
  publication and cleanup require separate decisions.
- M12 covers host installation, readiness diagnostics, Unity integration
  and independent adoption. A real project still needs its own scope, owner,
  evidence and budget. Follow the [approved audit](docs/post-m10-readiness-audit.md).

### Earlier live checkpoints

**2026-12-15 · Tested framework revision `0835b0d`.** This revision includes
the consolidated model backends, subscription coder and Unity CLI transport.
Check the checkout before relying on these capabilities. Earlier branches may
contain only the original demo.

| Checkpoint | What the evidence establishes |
|---|---|
| Framework regression | 679 offline tests passed at the CLI checkpoint, with the known `TestResult` collection warning. Local graph discovery listed `unity_coder` with 13 nodes. |
| Live graph | Two Gemini 4 Neon Medium workers ran in separate Git worktrees. An independent Codex judge reviewed the frozen test coverage and final logic. The host serialized compilation and EditMode checks through Unity CLI. |
| Isolated rehearsal | Five tests failed on stubs, then passed after implementation and again after refactoring. Missing review instructions initially blocked the handoff. Supplying explicit guidance allowed the saved review step to resume without replaying paid calls. |
| Target delivery | The same worker arrangement produced gameplay logic against an Architect-prepared visual baseline. Play Mode inspection exposed visual issues. A separate display revision passed fresh verification and desktop interaction checks. The owner accepted gameplay and visuals, and both target repositories published the delivery. |
| Review boundary | The Harness recorded the owner's decision outside the authenticated framework gate. The graph stopped at `awaiting_human_review`. The Codex verdict covers the logic before the display revision. The delivery establishes neither autonomous visual authoring nor a framework `pass` for that revision. |

**Earlier authenticated pass.** On 2026-11-18 the isolated code-only run
`production-graph-live1` finalized with `pass` and zero learned constraints.
The [acceptance audit](openspec/changes/archive/2026-11-18-formalize-unity-feature-delivery/live-evidence/production-graph-accepted/acceptance-audit.json)
records the reviewed parent and completion. The [initial checklist](openspec/changes/archive/2026-11-18-formalize-unity-feature-delivery/tasks.md)
closed with 61/61 tasks and four synchronized capability specs.
Run `pnpm exec openspec list` for current changes.

**Limits of the earlier target evidence.** That target run did not establish
authenticated visual finalization, a nonempty managed-constraint write or
full target regression coverage. Keep its original review and charges intact.

## Independent review and Verify

The executor requests independent final code assessment after full-suite
success. [OpenSpec Verify](docs/delegated-apply.md#openspec-verify) checks
the evidence against the completed worktree and reconciled planning tasks.
The December 15 run predates this integration. Approval of a reference,
acceptance of a candidate, delivery and publication are separate decisions.

## Current backend integration

The Architect prepares a contract outside the graph. A trusted host composes
workers, leases, budget, verification and review. The default loader selects
OpenRouter. For the tested alternative, follow [backend composition](docs/backend-consolidation.md),
[Antigravity](docs/antigravity-coder.md) and [Codex](docs/codex-worker-backend.md).
Use the [Unity CLI transport](docs/unity-cli.md) for new Unity 6 hosts.
The legacy HTTP bridge is an explicit option for older hosts.

| Location | Responsibility |
|---|---|
| Framework | Stack-independent execution, backend clients, adapters, reusable Editor package and offline tests |
| Target Harness | Design inputs, OpenSpec planning, execution contracts, deployment policy, host composition and acceptance records |
| Target project | Runtime source, scenes, assets, metadata and permanent feature tests |
| External runtime | Private run state, work logs, evidence, screenshots and usage receipts |

Keep coding and integration worktrees outside the Editor's import roots.
Pin the input revisions. Only the verification worker materializes the
allowed candidate on a dedicated host. Each host owns its own `Library/`.
The target team handles publication separately from graph completion.

### Picking up work

1. Follow [offline setup](QUICKSTART.md#1-offline-setup) to restore the pinned
   environment and check the graph. Host availability and credentials are local.
2. For a real feature, [configure the target](QUICKSTART.md#configure-the-target-project)
   before Apply. Stop if delegation cannot be verified. Use the [Architect workflow](QUICKSTART.md#4-feature-workflow)
   to scope a new change in the target Harness. The trusted host supplies
   preflight, candidate materialization and authenticated review to
   `unity_coder.cli.invoke_local`. The CLI also exposes host-backed controls and review.
   The [delegated Apply command](docs/delegated-apply.md) routes configured
   targets through an installed host and stops on unavailable execution.
3. For interrupted work, [inspect the run](QUICKSTART.md#5-progress-and-review).
   Preserve worktrees and reconcile effects and reservations before resuming.
   Keep new demonstrations isolated from historical evidence.

## Read in this order

| # | File                        | Why                                                            |
| - | --------------------------- | -------------------------------------------------------------- |
| 1 | `docs/README.md`            | Scope: general frame, Unity adapter, examples are illustration |
| 2 | `docs/boundary-contract.md` | The two artifacts, ownership rules, defect classification      |
| 3 | `docs/verification.md`      | The gate ladder and how blame is attributed                    |
| 4 | `docs/loop-control.md`      | Trend predicates, escalation, budget, termination              |
| 5 | `docs/adapters.md`          | Core versus adapter; what varies per stack                     |
| 6 | `docs/decisions.md`         | Decision history and rejected alternatives             |
| 7 | `docs/dev-environment.md`   | Toolchain setup and prior workstation checks                      |

## Non-negotiables

Violating any of these is a redesign, not a bug fix.

| #  | Rule                                                                                                                                   | Doc               |
| -- | -------------------------------------------------------------------------------------------------------------------------------------- | ----------------- |
| 1  | Two loops. `defect_class: implementation` never crosses the Architect boundary; only `contract` does                                   | boundary          |
| 2  | Tests are authored by `role: "test"` units and **frozen** before `role: "impl"` units run. A coder never writes the tests it must pass | boundary D-06     |
| 3  | Units and owns are frozen within a cycle. Across versions, explicit migrations can transfer current ownership; preserve history and scope | boundary D-20 |
| 4  | `contract_version` **is** the cycle. Do not add a cycle counter to state                                                               | decisions D-15    |
| 5  | No Unity, no C#, no `dotnet` inside core. Everything per-stack lives behind `StackAdapter`                                             | adapters D-18     |
| 6  | Path normalisation is supplied by the adapter. Never hardcode lowercase                                                                | adapters          |
| 7  | Generated files (`.meta`, `obj/`, `*.g.cs`) are exempt from ownership enforcement                                                      | adapters          |
| 8  | The ladder runs cheap → expensive and stops at the first failure. No bisection, no blame-by-file-path                                  | verification      |
| 9  | Judge uses a different model, temperature 0 by default or explicit D-28 provider control, reads patched files, and never sees coder notes/authorship | boundary D-12/D-28 |
| 10 | Verification is a **blocking** call. Do not convert it to events, queues, or webhooks                                                  | verification      |
| 11 | Owned code/tests and run artifacts are permitted; only accepted pass flushes the managed convention block in AGENTS.md | loop-control D-26 |
| 12 | Nothing is committed to a mainline branch and nothing is pushed. Cycles land on `agent/<run_id>/cycle-<v>`                             | loop-control D-14 |
| 13 | Raw Unity logs never enter a prompt. Distilled, normalised errors only                                                                 | verification      |
| 14 | `defect_class` is per unit, never per dossier                                                                                          | boundary D-10     |

## What exists

| Path | Role |
|---|---|
| `docs/` | Authoritative design and decisions, including D-28 for judge temperature |
| `contracts/queue-reorder.example.json` | Illustrative contract with a test unit |
| `src/unity_coder/` | Active graph, executor, stack-independent core, adapters and CLI |
| `tests/` | Offline regression suite with fake service boundaries |
| `unity/Editor/` | Editor-only verifier and Unity CLI Pipeline commands |
| `examples/` | Isolated synthetic coding demonstration |
| `pyproject.toml`, `uv.lock` | Python 3.12 package and locked dependencies |

## Build order

The table preserves the original phase acceptance criteria. Use the status
above for results. The empty test suite and stub graph describe Phase 0 only.

| Phase | Deliverable                                                                                            | Done when                                                                                                                                   |
| ----- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| 0     | `pyproject.toml`, Python 3.12 pin, `.env.example`, rebuilt package skeleton | uv sync succeeds; pytest collects 0 tests (native exit 5 is expected); dev server starts and lists stub graph without provider keys |
| 1     | Contract loading, ownership validation, supersede semantics                                            | Collision rejected; empty `owns` rejected; `specs/` rejected as an owned path; case rule comes from a fake adapter, not a hardcoded lower() |
| 2     | `StackAdapter` protocol + Unity parse/conformance via tree-sitter                                      | Signature mismatch reported with file/symbol; generated files exempt; runs with no Unity installed                                          |
| 3     | Two-phase dispatch with the freeze gate                                                                | An impl patch touching a frozen test file is rejected by integrate; test units dispatch before impl units                                   |
| 4     | Ladder integration with a `FakeTransport`                                                              | A failure at each rung attributes to the expected unit; ladder stops at the first red rung                                                  |
| 5     | Trend classification, escalation, dossier emission                                                     | `STALLED` → `contract`; `REGRESSED` → revert unit files + escalate on second occurrence; attempt exhaustion → `contract` unconditionally    |
| 6     | Real Unity adapter: `dotnet build` + Test Runner; real model; judge                                    | One real unit completes end to end on a scratch project                                                                                     |
| 7     | `AGENTS.md` managed block, branch model, cost governor                                                 | A passing run writes constraints with provenance; a tripped ceiling produces `abandon` + dossier                                            |

The table records the original milestones. For current Unity checks use the
project-targeted CLI and its Editor verifier. A standalone project build can
miss newly added files. See [verification](docs/verification.md) for gate
ordering and [the CLI guide](docs/unity-cli.md) for host prerequisites.

## Traps

1. **`langgraph dev` refuses blocking I/O by default.** The verify node blocks for
   90 s or more. Use `uv run langgraph dev --allow-blocking`. The blocking call is
   correct in production — this is a dev-mode concession only.
2. **`langgraph dev` watches the project tree.** If this repo were nested inside a
   Unity project, the watcher would see `Library/` and reload continuously. Keep it
   separate.
3. **Unity writes explicit `<Compile Include>` entries.** A newly created `.cs` file
   is not in the csproj, so `dotnet build` can pass without compiling it — a false
   green at rung 3. The dedicated host passed a new-file negative compile
   probe. Repeat it on a new host before trusting this gate.
4. **`Library/` is single-writer.** Batchmode cannot run while the editor holds the
   project. Plan for a `git worktree` copy.
5. **Keep the run lease for the full run.** Verification is only one stage.
   Use the selected adapter's path comparison rules throughout.
6. **Tests must not need the network or Unity.** If a test requires either, the
   boundary has leaked into the code.
7. **Do not reintroduce a dossier-level `defect_class`.** It was a bug.

## Open items for the human

These are earlier design questions. Use the [current status](#status) to
prioritize work. Historical tuning values below grant no spending authority.

- Decide how to select an adapter before adding a second stack.
- Measure convergence and EditMode duration on representative features before
  tuning `k = 3` or the 500k input / 150k output token ceilings.
- Decide whether a headless Architect subprocess is needed.

## How to know you are on track

Follow the [offline checks](QUICKSTART.md#1-offline-setup) before claiming
phase completion. Neither pytest nor graph discovery needs a provider key or
editor. Report outstanding phase criteria alongside passing checks.

## Historical checkpoints

The [archived verification report](openspec/changes/archive/2026-11-18-formalize-unity-feature-delivery/verification.md)
covers the original implementation. Earlier chronological notes remain in
Git history at `0835b0d:HANDOFF.md`. Consult the appropriate target Harness
for target-specific deployment, acceptance and regression history.
