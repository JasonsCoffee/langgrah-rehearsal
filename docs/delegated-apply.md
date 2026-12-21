# Delegated Apply for target projects

OpenSpec supplies planning instructions. The trusted target host launches the
graph. The framework checkout keeps its standard Apply workflow. Enable
delegation in the target's planning worktree, usually its Harness.

## Configure once

From a trusted framework checkout run the [offline setup](../QUICKSTART.md#1-offline-setup).
Use the existing planning root containing `openspec/changes`. The target
must already use OpenSpec. No planning root or change is created here.

```powershell
$target = (Resolve-Path -LiteralPath '<target-planning-worktree>' -ErrorAction Stop).Path
uv run --frozen python -m unity_coder.delegated_apply configure --root $target
if ($LASTEXITCODE -ne 0) { throw 'Target setup failed. Stop before Apply.' }
git -C $target status --short -- AGENTS.md openspec/schemas
```

Review and version the resulting target instructions and local schema files.
The installer appends a mandatory routing section to the project's AGENTS.md
and installs project-local copies of the pinned spec-driven and superpowers
schemas with delegated Apply instructions. It keeps schema names, planning
templates, active changes, schema selection and generated skills intact.
It refuses conflicting local definitions. Re-running with identical inputs
is safe. For schema upgrades review the local overrides against upstream
before updating them. Superpowers retains its test-first workflow,
ordered reviews and verification.md evidence requirement. A missing or altered routing policy blocks dispatch.

The target agent follows the project instructions and the CLI's Apply
instruction in place of the generated skill's inline implementation loop.
Use the framework checkout's maintained framework-architect and framework-apply
skills. A plain `openspec instructions apply` query returns instructions only.
The CLI cannot prevent a person or agent from ignoring instructions and
editing files separately. Limit write access to the authorized worktrees.

## Bind the trusted host

An operator installs a reviewed target host package in the framework's
Python environment. For example, its package metadata can declare

```toml
[project.entry-points."unity_coder.apply_hosts"]
team = "team_host:open_execution"
```

Select the unique registered name in the trusted process environment. Use
a trusted Node installation and the framework's pinned OpenSpec dependency.
Run from the framework directory. Keep credentials, budgets and host selection
out of planning files. If using a separately installed host with uv, preserve
the installed distribution when syncing the environment.

The host implements a context manager `open_execution(root, instructions)`.
It receives the resolved planning root and fresh Apply JSON. Before any model
dispatch it must verify the authorized root, change, scope and run binding.
Compose the following objects using the target's existing deployment policy.

1. Call `discover_context(root, instructions, sources=...)` with reviewed source
   mappings. Validate the versioned contract and the mapping from CLI task IDs.
   A displayed task label may differ from its CLI ID.
2. Create or reconnect the [ArchitectBoundary](boundary-contract.md) with the
   same durable run, state root and ledger. Hold the run lease while yielding
   `(boundary, executor)`. Use a ProductionExecutor with preflight, worktrees,
   independent workers, blocking verification and authenticated review.
3. Release the lease on exit, including exceptions. Never dispatch from the
   factory or select executable code from change content. Keep the latest
   approved run binding outside the planning checkout.

A trusted Python caller with an existing host may instead use
`dispatch(root, change, host)` directly. Both paths use `invoke_local`.

## Check routing without dispatch

Run from the trusted framework checkout after setting `$target` above. Replace
both placeholders with the operator-approved provider name and an existing
ready change. Keep this shell for execution. This check reads the effective
Apply instructions and installed package metadata without loading the host,
calling models, launching Unity or changing task checkboxes.

```powershell
$env:FRAMEWORK_APPLY_HOST = '<registered-provider-name>'
$change = '<ready-change-name>'
@'
from importlib.metadata import entry_points
from pathlib import Path
import os, sys
from unity_coder.delegated_apply import instructions

root = Path(sys.argv[1]).resolve()
plan = instructions(root, sys.argv[2])
name = os.environ["FRAMEWORK_APPLY_HOST"]
providers = list(entry_points(group="unity_coder.apply_hosts", name=name))
if len(providers) != 1:
    raise SystemExit("Expected exactly one registered Apply host")
print("Delegated Apply:", root, plan["schemaName"], plan["changeName"], name)
'@ | uv run --frozen python - $target $change
if ($LASTEXITCODE -ne 0) { throw 'Apply blocked. Fix routing or host registration first.' }
```

Confirm that the printed root, schema, change and host match the intended
handoff. This checks registration only. Host availability, authorization and
contract identity are checked at dispatch. If there is no ready change yet,
finish planning and repeat the check before execution. If the instructions
allow direct implementation, stop and inspect the selected planning root
and local schema overrides.

## Apply and reconnect

After architecture and execution authorization, use the same command for the
first handoff and subsequent review reconnections.

```powershell
uv run --frozen python -m unity_coder.delegated_apply apply --root $target --change $change
if ($LASTEXITCODE -ne 0) { throw 'Apply stopped. Inspect the reported outcome before proceeding.' }
```

The command checks policy, pinned CLI output, pending tasks, planning identity
and contract mappings. Unsupported schemas, blocked or completed changes,
missing providers and host failures stop the command. No inline coding,
alternate worker dispatch or checkbox writes are provided. Check the original
run's status and reconcile uncertain effects before retrying a failure.

Only an authenticated `pass` returns exit code 0 from Apply. For a nonzero
exit inspect the reported outcome. A pending review is an expected stop.
Present its exact candidate to the human. Keep an operational stop distinct
from a rejection. Request contract revision for rework. Only after accepted
pass may the Architect reconcile eligible tasks against complete evidence.
Verification, synchronization and archive stay with the Architect.

## Independent final review

After the last successful full-suite check, the local executor asks the
configured Judge to review the final candidate before offering it to the
human. This is a separate call from test preparation and defect routing.
Allow for it in the Judge's call limit and shared run budget. The default
`StageTokenBudgets.final_review` allocation is 32,768 output tokens. A
uniform output allowance overrides it. Remove any target-only duplicate
final call when adopting the framework step.

Use the standard shared BudgetLedger. The final Judge call covers the whole
contract. Its ledger entry has a null unit and counts once toward run totals
and limits. Unit totals and successor lineages exclude that cost. Only the
Judge can dispatch a unitless model call for the current cycle's final review.
Test review and defect routing still charge their respective units. Preserve
existing receipts when upgrading. Never reassign historical calls or replay
pending operations under a different identity.

The Judge receives the scoped source and tests, contract spec, coding rules,
unit ownership, task and test links, candidate revision and passed test IDs.
Coder identities, patch explanations, model transcripts, raw Editor logs
and unrelated planning documents stay out of the prompt. The Judge checks
specification compliance, quality and each mapped task. The trusted executor
records the reviewer and coder models separately. A custom worker must
provide `final_review(evidence, files, operation_id)` with the same structured
response as `ModelCodingWorkers`. Never substitute an approval stub.

A blocking implementation finding returns to bounded coding and fresh
verification. Contract findings or exhausted repair allowances return to
the Architect, subject to the existing budget governor. A missing reviewer
or unusable response blocks the run. Reconcile interrupted calls through
the existing durable effect and usage procedures. A clear report allows
the human review offer. Read the Judge summary and task assessments in
the boundary report's `independent_review` field. This evidence cannot
authorize acceptance, mark tasks or
finalize the candidate.

## OpenSpec Verify

**Upgrade existing configured targets.** Run [configure](#configure-once)
again in their planning worktree to add the Verify instructions to AGENTS.md.
Keep the local schemas and generated OpenSpec skills intact. Changes accepted
before final Judge evidence was recorded cannot satisfy this new check.
Never backfill a verdict or manufacture a human decision.

Once the trusted host has finalized a human-approved candidate, the Architect
checks the evidence and reconciles only covered task checkboxes. During
OpenSpec Verify, run the following from the trusted framework checkout, using
the same planning worktree and the host's private state. Use the original
clean completion worktree, before any downstream merge or cherry-pick.

```powershell
$state = '<trusted-run-state-root>'
$run = '<run-id>'
$candidate = '<clean-completion-worktree>'
uv run --frozen python -m unity_coder.delegated_apply verify --root $target --change $change --state-root $state --run-id $run --candidate $candidate
if ($LASTEXITCODE -ne 0) { throw 'Verify blocked. Do not archive.' }
```

This read-only command reuses the independent assessment already made on
the final code. It launches no models. It checks the selected schema, task
identities and planning hashes, permits checkbox reconciliation only, and
requires coverage of every tracked task by this run. It also checks the
authenticated acceptance record, full-suite evidence, hashed Judge report,
approved parent and metadata-only completion. Multi-run aggregation is not
supported. Leave partially covered changes open.

Include the returned Judge summary, per-task assessments and evidence
references in the normal OpenSpec Verify report. Treat any failed check as
a critical blocker. Independently inspect the planning artifacts for
completeness, correctness and coherence. Resolve discrepancies before
synchronizing or archiving. A successful check neither changes planning
files nor grants permission to archive, merge or publish.

## Regression checks

Run `uv run --frozen pytest -q tests/test_delegated_apply.py tests/test_final_review.py` after installing
the pinned Node dependencies. A skipped integration suite provides no proof
of CLI routing. Fixtures exercise real OpenSpec discovery and LangGraph with
disposable Git repositories, offline workers and a simulated human credential.
No model subscription or Unity host is required.

## Production authority

An installed Apply host must supply a private Authority bound to the executor
state root, run and contract digest. Issue grants only in the trusted host
after authenticating the issuer. Resolve actor identities from the host session,
never from a prompt, project file or model response. The directly injected host
argument exists for trusted offline composition. A missing installed policy
blocks Apply without a direct implementation fallback.

Use exact operation, role, unit, resource and destination strings. The engine
Apply scope uses unit *, change name and run ID. Worker writes name an owned
path and base revision and still pass ownership and freeze checks. A refusal
blocks the effect. Refer domain choices to the planner, shared interfaces and
ownership to the Architect and product, creative or exposure changes to the
human. No referral edits a contract.

Use ProductionExecutor.steer with a host-authenticated owner session.
Status reads without advancing. Pause covers the selected unit and dependencies
waiting on it. Supply the contract dependency map at enrollment. Independent
peers can finish and retain receipts. Resume requires successful host
reconciliation and fresh checks on the next operation. Cancel and scope
changes cannot be unpaused. Use * for the whole run. Keep prior charges,
including unknown reservations, and quarantine late cancelled results.

Bind every ModelCalls and LocalExecutionServices instance to the same authority.
Grant send to the exact model and destination returned by the client, including
any upstream route. Reject redirects, changed routes, nonempty CLI workspaces
and unverified tool context. The trusted inspect callback must map every
prompt byte to approved originals with category, digest and recipient-specific
rights. Build optional omissions with packet before generating the prompt.
Missing classification or required material stops transmission. Audit hashes
and host identities stay private. Never use a model to certify its own inputs.

### Production review sequence

1. Supply canonical model names, contributor identities and session IDs to
   Reviewer. Use a separate read-only session. The routing reason is a
   non-sensitive host label. Grant review for tests, defect or final using
   the effective Judge model as destination. Model sends still need their own
   grants. Expose only criteria, spec, evidence and candidate material.
2. Offer full-suite evidence and the exact snapshot. A visual package requires
   both visual and behavior decisions. Call ReviewGate.decide separately for
   each component using an authenticated human credential. Record deferred
   limitations explicitly. Findings instead require repair or contract review.
   The ordinary code package retains code-only acceptance.
3. Recheck hashes before resume and completion. A changed input requires
   verification and a new request. Prior decisions remain historical.
   Grant complete for finalize on the integration branch separately.
   An accepted result does not authorize transfer, merge, push or release.
   A downstream host must check the accepted revision, action and exact
   destination and consume a distinct grant before each effect.

Use work and integrate grants for each authorized stage on the integration
branch. Use restore only for explicit restoration. The write permission still
names the private base and path. Reserve new authority for a changed base.
Trusted offline callbacks with no model clients remain available for tests.
An installed host cannot use that exception.

### Repair evidence

Use the original evidence and current contract to reproduce each failure.
The service stores a private occurrence per issue and projects owned scopes
into each Coder request. A compile finding retains the location when supplied,
an excerpt from the failing revision and instructions to recompile. The Judge
classification is separate. Preparation feedback goes to the test author.
Frozen-test defects require contract review. An operational stop needs
reconciliation before further work.

The host labels excerpts for the actual endpoint. For synthetic media bind
the source digest, image region or frame interval and timebase to the candidate
and reproduction steps. Omit restricted optional inputs before serialization.
Missing mandatory rights or unverifiable content stops the affected request.
Never reconstruct missing evidence from a summary or the current checkout.

### Review selection and protected capacity

Before the first protected model operation call BudgetLedger.protect_final
with a conservative input bound including provider framing, the final output
allocation and judge_calls set to the total approved Judge allowance. The ledger
persists these limits across restarts. Competing requests must leave space for
one independent final request. A final reservation uses actual requested bounds
and charges usage through normal reconciliation. Before a repair, protect the
next final review again within the same allowance. A capacity stop needs host
review and grants no replacement or renewal.

Use review_routes to supply per-unit access labels and risk levels. Equal labels
assert permission to combine the questions under one authorized transport.
Use distinct labels for incompatible material. Each unit still requires review
authority. A grouped answer must cover each unit exactly once. Keep design,
contract, preparation and integrated gates separate when readiness differs.
The first integrated review covers all tasks. Follow-up highlights open findings,
affected units and regressions while retaining full-suite and task coverage.
A mandatory violation blocks. An optional preference remains in the audit.

For a material dispute use LocalExecutionServices.adjudicate with the current
evidence, unit, topic and documented justification. The host supplies a separate
read-only session and a second review grant when adjudication is warranted.
The existing budget and disclosure rules still apply. The Architect resolves
technical disagreements. Humans resolve creative and scope changes. No review
can accept the candidate or increase the retry limit.

When a finding has linked originals, the trusted host can supply
repair_materials(candidate, gate, observed) to LocalExecutionServices. Return
a tuple of Archive.put references for that exact observation and revision.
Include source identity, region or timed interval and reproduction state.
Set optional=True on a reference only when its absence cannot affect repair.
Use repair_access(unit_id) to return the currently permitted categories at
dispatch. Additional originals default to withheld. Missing required access
stops the send. The authority gate still checks the complete outgoing bytes.
When several tests fail together, prefix each assertion with the exact test
name followed by a colon and space. Ambiguous messages require attribution.
