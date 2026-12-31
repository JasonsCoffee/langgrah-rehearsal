# Quick-start menu

Codex + OpenSpec plans the work. LangGraph runs isolated coding units through
Red–Green–Refactor, with sequential verification and human review. Unity/C# is
the first adapter. Run commands below from the framework repository root.

Start with [checkout identity and evidence](HANDOFF.md#status). M10 exercised
a private Windows study. Candidate qualification and repeatable target
onboarding are pending. For framework changes use the [repository workflow](README.md#openspec-workflow-for-framework-development).
Target features require the separate Harness checks below.

| I want to… | Start here |
|---|---|
| Install and check the framework | [1. Offline setup](#1-offline-setup) |
| Compare two complete offline runs | [Optional Asus benchmark](docs/framework-test-execution.md) |
| Set up a target before Apply | [Configure the target project](#configure-the-target-project) |
| Configure the coder and judge | [2. Model configuration](#2-model-configuration) |
| Try the isolated Unity demonstration | [3. Unity demonstration](#3-unity-demonstration) |
| Execute a feature from OpenSpec | [Check target routing](#configure-the-target-project), then [4. Feature workflow](#4-feature-workflow) |
| Check progress or handle a stopped run | [5. Progress and review](#5-progress-and-review) |
| Review implementation status and limits | [Current evidence](HANDOFF.md#status) |

## 1. Offline setup

Use a source checkout with Git, uv, Python 3.12, Node.js 22.12 or newer
and pnpm. `.python-version`, `pyproject.toml` and `uv.lock` constrain Python
to 3.12.x. `package.json` and `pnpm-lock.yaml` select OpenSpec 2.0.0.
M11.2 observed Git 2.44.0.windows.1, uv 0.13.9, Python 3.12.16, Node
24.22.3 and pnpm 11.25.0. These exact tool builds are examples.

In a fresh framework environment, install from both locks. The first install
may download packages. Keep a provisioned host environment separate.

```powershell
uv sync --frozen
pnpm install --frozen-lockfile
$env:PYTHONUTF8 = '1'
uv run --frozen --offline pytest -q
```

For cache-only setup substitute `uv sync --frozen --offline` and
`pnpm install --frozen-lockfile --offline`. Have the interpreter, tools
and both dependency caches ready. Stop on missing packages and provision
them through an approved source. Offline tests need no Unity or credentials.

On Windows, the repository's pytest hook gives each session a fresh
`%USERPROFILE%\.uc\t-<random>\p` directory. This keeps two-digest receipt
paths short across worktrees. Pytest cleans up the session on exit.
No changes to Windows policy, `TEMP` or `TMP` are needed.

An explicit `--basetemp` or `PYTEST_DEBUG_TEMPROOT` takes precedence.
To inspect files after a test run or use a shorter writable location,
set `$scratchRoot` to a private directory and choose a fresh child.
Pytest clears an existing base directory, so never pass a shared folder.

```powershell
$base = Join-Path $scratchRoot ([guid]::NewGuid().ToString('N').Substring(0, 8))
if (Test-Path $base) { throw 'Choose a fresh directory' }
uv run pytest -q --basetemp=$base
```

For the [M01 compatibility replay](docs/storage-compatibility.md), use
`uv run --frozen --offline pytest -q tests/test_framework_compatibility.py`.
Keep the reference checkout clean and replay in fresh private storage.
For OpenSpec discovery and validation run the following in the framework root.

```powershell
pnpm exec openspec list
pnpm exec openspec validate --all --strict
```

To inspect the graph locally:

```powershell
uv run langgraph dev --allow-blocking --no-browser --port 2025
```

Keep that terminal open. In a second terminal, list the graph:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:2025/assistants/search -ContentType application/json -Body '{}'
```

Expect `unity_coder`. Stop the server with Ctrl-C when finished. Starting this
server checks graph availability; it does not provision a target or start coding.

### Framework milestone worktrees

1. Identify the previous milestone's verified handoff and record its full
   commit ID. If the published tip includes later archive or documentation
   changes, check that difference against the verified candidate first.
2. Run `git worktree list --porcelain`. Record each existing checkout's HEAD,
   index and pending files privately, including untracked files. Keep prior
   work in place. Do not stash, clean, reset or reuse a pending checkout.
3. Choose a short unused external path and a fresh feature branch. For
   example, use `git worktree add -b codex/<first-change> <milestone-dir>/dev <handoff-commit>`
   with the actual values substituted. Keep private evidence outside dev.
4. In the new checkout compare `git rev-parse HEAD` with the recorded commit
   and require empty `git status --porcelain -uall` before writing. Stop on
   unexpected differences. Install from pins using [offline setup](#1-offline-setup)
   and run the relevant baseline tests. Record the checks that ran.
5. Plan and test in the isolated checkout. Preserve the original manifests
   and compare them again at handoff. Verify each milestone on its own evidence
   before selecting the next base. Apply, publication, promotion and cleanup
   remain separate decisions.

### Configure the target project

**Required before target Apply.** The framework install, model credentials
and Superpowers skills alone leave the generic implementation loop available.
Skip this step for framework-only development and the isolated demo.

1. In a trusted framework checkout, select the target's existing planning
   worktree. This is usually its Harness, the directory **containing**
   `openspec/changes`. Keep the framework and Unity verification host separate.
2. With permission to modify the Harness, install its routing policy once. Replace the placeholder first.

```powershell
$target = (Resolve-Path -LiteralPath '<target-planning-worktree>' -ErrorAction Stop).Path
uv run --frozen python -m unity_coder.delegated_apply configure --root $target
if ($LASTEXITCODE -ne 0) { throw 'Target setup failed. Stop before Apply.' }
git -C $target status --short -- AGENTS.md openspec/schemas
```

3. Review and version the target's `AGENTS.md` and both local schema directories
   (`spec-driven` and `superpowers`). Make sure each feature worktree inherits
   them. Configuration preserves the selected schema. Resolve conflicts before
   continuing. Do not overwrite custom schemas or edit generated skills.
4. [Bind the trusted host](docs/delegated-apply.md#bind-the-trusted-host) in
   the framework environment. Set `FRAMEWORK_APPLY_HOST` in each execution
   session to the installed provider name. Configuration alone installs no host.
5. Once a change is ready, [check routing without dispatch](docs/delegated-apply.md#check-routing-without-dispatch)
   in the actual planning worktree before Apply. Repeat after switching
   worktrees, refreshing skills or upgrading OpenSpec.

**If any check fails, stop.** Repair the target configuration or host binding.
Never continue with the generic Apply loop, manual implementation or checkbox
updates as a workaround.

### Trusted host discovery

List installed entry points in the selected framework environment without
loading provider code.

```powershell
uv run --frozen --offline python -c "import importlib.metadata as md; print([p.name for p in md.entry_points(group='unity_coder.apply_hosts')])"
```

The framework supplies no default Apply host. M11.2 returned `[]`.
Stop there until an operator provisions a reviewed provider. Require
exactly one match for `FRAMEWORK_APPLY_HOST`, then check its authority for
the root, change, run and write scope. A dedicated Unity Editor verifies
assets and code. It cannot supply the execution provider. Follow the
[host binding procedure](docs/delegated-apply.md#bind-the-trusted-host)
and repeat the routing check for the selected schema before dispatch.

## 2. Model configuration

### Spending and quota

Obtain a fresh grant for the provider, roles, finite calls and token limits.
Protect capacity for independent final review. Check the shared ledger and
current subscription quota separately. Missing quota is unknown. Stop if
availability or authorization cannot be established. Never switch to paid
API calls or enable credit overages as a fallback.

Where a CLI reports usage only after generation, require explicit consent
for dispatch accounting. A reservation cannot cap actual generation.
Charge actual overruns in full and stop for reconciliation. Keep unknown
usage reserved across restarts. See [backend policies](docs/backend-consolidation.md)
and [shared ledger](docs/delegated-apply.md#shared-execution-ledger-m03).

### Subscription coder and independent judge

The tested combination requires a trusted host. Sign in to Antigravity CLI
and Codex CLI separately. Check the intended subscription before dispatch.
This reports shared five-hour and weekly quota remaining without generating
code. The run ledger tracks token usage separately.

```powershell
uv run --frozen python -m unity_coder.antigravity_usage
```

1. Follow the [Antigravity coder guide](docs/antigravity-coder.md) to inject
   `AntigravityCoder` for Gemini 4 Neon Medium. Give the two implementation
   units disjoint ownership and separate worktrees.
2. Configure [CodexModelClient](docs/codex-worker-backend.md) as the independent
   judge with a fresh working directory. The tested judge was `gpt-6.3-astra`
   at high effort. Codex dispatch accounting requires explicit authorization
   and a finite call limit. Actual usage can exceed a reservation.
3. Wrap each role in `ModelCalls` with the same run ID and durable budget.
   Supply both to `ModelCodingWorkers` using [host composition](docs/backend-consolidation.md).
   The quota command checks availability only. It neither selects workers nor
   authorizes a live run.

### Default OpenRouter configuration

The built-in loader and isolated production example use OpenRouter.
For this path, create the ignored local configuration if missing.

```powershell
if (!(Test-Path ai.local.toml)) { Copy-Item ai.example.toml ai.local.toml }
```

Set `provider = "openrouter"` in both `[coder]` and `[judge]`. Supply a local
`api_key` and distinct `model` IDs. Leave `base_url` empty for the default
endpoint. An optional positive `max_output_tokens` sets the role's capability
limit.

Temperature defaults to zero. Use optional `temperature_mode = "provider"` only
under an explicitly approved policy. Optional `effort` and `upstream_provider`
settings are described in [ai.example.toml](ai.example.toml).

Only run the following OpenRouter connection check with authorization for real API calls.

```powershell
uv run python -m unity_coder.ai_check
```

Keep credentials in `ai.local.toml`; do not put them in contracts or evidence.

## 3. Unity demonstration

Choose the offline suite above for a check without external tools like
Unity. The deterministic demo below needs explicit permission to write
to an isolated Unity project. The production graph additionally requires
credentials and approved live spending. Neither reproduces the private
[M10 study](docs/production-rehearsal.md). Its typed signature adapter,
bounded readiness wait and evidence resolvers required private host setup.
The [audit](docs/post-m10-readiness-audit.md) distinguishes that readiness
failure from the unresolved intermittent Windows admission error.

Use an already-open, dedicated verification host with resolved packages and the
game-local verifier installed. Coding worktrees belong outside its imported
directories. Follow the [Unity CLI host guide](docs/unity-cli.md) to install
the Editor-only Pipeline commands. Select an existing game directory beneath Assets.

Set local selectors, replacing the placeholder strings:

```powershell
$env:UNITY_HOST = '<dedicated-unity-project>'
$env:DEMO_GAME_MOUNT = 'Assets/<game-directory>'
$env:DEMO_ROOT = '<new-empty-external-demo-directory>'
unity status --json
unity command --project-path $env:UNITY_HOST --result-only framework capabilities
uv run --frozen python -m unity_coder.adapters.unity.cli $env:UNITY_HOST
$env:DEMO_ATTEMPT = '<unique-attempt-id>'
```

Read [the isolated demo instructions](examples/isolated_demo/README.md) first.
Preparation writes a synthetic fixture overlay in the dedicated host; it does
not select existing game tests. Use a separate authorized host/fixture when an
earlier demonstration or review candidate must remain intact.

```powershell
uv run python examples/isolated_demo/run.py prepare
uv run python examples/isolated_demo/run.py demonstrate
```

This deterministic two-unit rehearsal demonstrates Red, shared failure routing,
Green and Refactor confirmation without paid model calls. Evidence is under
`DEMO_ROOT`; inspect `summary.json` and the associated results.

For the exported production graph with real coder/judge calls, use a separately
prepared fresh fixture and configured models:

```powershell
uv run python examples/isolated_demo/production_graph.py
```

A successful automated run stops at `awaiting_human_review`. This diagnostic harness
deliberately cannot authenticate approval. Do not use its `DEMO_RESUME` switch
as automatic recovery: reconcile prior effects and uncertain usage first.
The historical presentation rehearsal is archived in the separate Harness.

## 4. Feature workflow

Start with [target setup](#configure-the-target-project). Use delegated
Apply for both schemas. A blocked handoff stops implementation.

Start with paired external Git worktrees for the target project and its
Harness. Pin both revisions. Keep design, OpenSpec, orchestration and review
records in the Harness. Deliver runtime assets, metadata and permanent tests
to the target project. Use separate external storage for private evidence.
The verification host needs its own worktree and `Library/`.

The Architect is Codex using OpenSpec outside the LangGraph execution boundary.
Load the maintained [framework-architect skill](.agents/skills/framework-architect/SKILL.md)
to bootstrap a fresh session with the framework's current instructions. It locates
the framework checkout, reads its authoritative docs, and routes handoff mechanics
through framework-apply. It does not install or automatically configure a target
execution host.

Example invocation:

```text
$framework-architect
Framework checkout: <framework-root>
Target project and allowed module: <target-root>, <allowed-module>
Existing OpenSpec change or feature: <change-name-or-feature-description>
Design sources: <design-and-visual-reference-locations>
Prepare the baseline and validated execution handoff; show readiness before execution.
```

For an existing run, ask the same skill to inspect and resume `<run-id>` with its
existing state root and budget. To execute new work, explicitly request preparation
and execution through the configured dedicated host. The skill is available in
this checkout; for other workspaces install its folder under your Codex skills
directory or supply the skill file directly. A global copy still needs the framework
checkout location (or the optional `FRAMEWORK_ROOT` environment variable). Keep
installed copies in sync with the versioned skill when it changes.

1. **Plan.** Use `$openspec-explore` and `$openspec-propose` in the target Harness's
   OpenSpec project. Resolve design/wiki/rule conflicts before export.
2. **Prepare.** Have the Architect create compilable shells, explicit bindings,
   placeholder artwork and the scene/prefab baseline. Validate and identify the
   actual assets before freezing the contract.
3. **Handoff.** Use the maintained
   [framework-apply skill](.agents/skills/framework-apply/SKILL.md) to export
   planning provenance and map tasks/tests/units. Runtime contracts live beside
   `spec.md` at `specs/<feature>/contract.v<N>.json`.
4. **Execute.** [Check routing](docs/delegated-apply.md#check-routing-without-dispatch)
   and use the [delegated command](docs/delegated-apply.md#apply-and-reconnect)
   only when execution is authorized. The trusted host composes the executor and calls
   `unity_coder.cli.invoke_local(boundary, executor)`. It supplies the run lease,
   persistent budget, isolated workspaces, model workers, blocking verifier,
   preflight and authenticated review gate. Test preparation/review/Red precedes
   global test freeze and implementation dispatch.
5. **Review.** Budget for [independent final review](docs/delegated-apply.md#independent-final-review)
   after the full suite passes. Only a human may accept the reviewed candidate.
   For visual work, supply entry points, references, launch steps
   and required interactions. Capture the live Game view and exercise controls
   in Play Mode. Check visible state changes, including failure and replay.
   Reverify each changed candidate and bind review to the exact revision.
   Repair implementation defects within the contract. Return layout or
   requirement changes to the Architect for the next contract version and
   retain the same run budget.
6. **Finish.** After explicit human acceptance, have the trusted host call
   `services.confirm_constraints(request, entries)` for any confirmed learned
   constraints before resuming finalization. Complete provenance and reconcile
   eligible planning tasks. Run the [Judge evidence check](docs/delegated-apply.md#openspec-verify)
   during OpenSpec Verify. Stop on missing or stale evidence before sync or archive.

There is currently no standalone shell `run` command that constructs a production
host from contract JSON. [production_graph.py](examples/isolated_demo/production_graph.py)
demonstrates composition for the isolated fixture; a real target must supply its
own preflight, materialization and human-authentication integration.

## 5. Progress and review

### Recover a stopped run

Use the read-only controls below first. Compare the original run, contract,
candidate and frozen inputs with the host, lease and last receipts. Check
the [baseline record](docs/release-baseline.md) for source identity.
Reconcile previous effects, pending verification and uncertain charges
with the owner. Preserve the worktree and ledger on any mismatch. Never
replay a request merely because the terminal closed.

Only [resume the registered run](docs/delegated-apply.md#resume-a-delegated-run)
with current authority and an explicit retry decision where required.
A changed scope needs planning. Under [D-33](docs/decisions.md), exceeding
the normal three cycles requires a separate fourth-cycle grant after
settled review and owner revision. Preserve charges and protect a fresh
review. Acceptance and transfer require separate decisions.

### Switch between the Architect and CLI

For a configured target with a [control-enabled host](docs/delegated-apply.md#shared-production-controls),
use the existing planning worktree and its registered run. The following
operations only inspect the run.

```powershell
$target = (Resolve-Path -LiteralPath '<planning-worktree>').Path
$change = '<change-name>'
uv run --frozen python -m unity_coder.cli control onboard --root $target --change $change
uv run --frozen python -m unity_coder.cli control plan --root $target --change $change
uv run --frozen python -m unity_coder.cli control status --root $target --change $change
uv run --frozen python -m unity_coder.cli control usage --root $target --change $change
```

Ask the Architect to inspect the same change or use `control contract` for the
authorized unit summary. Match the run and revision before switching clients.
Read the current actor and next action. A resource wait, a stale heartbeat and
a human decision require different responses. A missing quota means unknown.
The original file-based status command remains available below.

Inspect supported command arguments without contacting models or Unity:

```powershell
uv run python -m unity_coder.cli --help
uv run python -m unity_coder.cli export-context --help
uv run python -m unity_coder.cli status --help
```

The [framework-apply guide](.agents/skills/framework-apply/SKILL.md) provides full
export/status command templates. Run records live under
`<state-root>/.agent/runs/<run-id>/`: `status.json` and `progress.jsonl` describe
activity; `result.json` records the outcome; review and dossier records retain
decisions and evidence. The status response also exposes `review_package` with candidate-bound launch
and interaction guidance. Progress alone is never acceptance.

| Outcome | Next step |
|---|---|
| `awaiting_human_review` | Review the identified candidate and submit an authenticated decision |
| `rework` | Architect revises the contract from the dossier, keeping the run ID and budget |
| `operational` | Reconcile tooling, effects and uncertain usage before explicit resume |
| `cancelled` | Inspect retained work; cancellation is not a pass |
| `abandon` | Inspect budget/dossier evidence; do not reset accounting to continue |
| `pass` | Reconcile accepted task evidence, then proceed with planning-level completion |

Use `ProductionExecutor.request_cancel()` from the trusted host to request
cancellation. Already-active operations must settle before the cancelled result.

An owner may accept delivery through a separate target process. Record that
decision against the exact verified revision in the Harness. Keep the graph's
reported outcome intact. Only an authenticated decision and successful
framework finalization establish `pass`. See [current evidence](HANDOFF.md#status).
