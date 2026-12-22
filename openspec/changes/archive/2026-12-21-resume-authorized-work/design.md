# Design

## Context

See proposal.md and specs/execution-lifecycle/spec.md. Decisions below extend HANDOFF.md phase 5 under Q9 and Q11. Paths under core are relative to src/unity_coder. Existing ProductionExecutor.resume_operational checks the lease and a host callback. cli.invoke_local already distinguishes operational retirement from human review. ProgressStore._current currently republishes status during observation. WorkspaceManager.reopen_integration requires a clean existing checkout. Preserve these identity checks while separating observation from recovery.

## Goals / Non-Goals

**Goals** include a reproducible decision for every interrupted effect, a usable trusted worker entry point, safe recovery of owned resources and a measured offline demonstration with unchanged user state.

**Non-Goals** include an always-on service, an arbitrary command runner, a new scheduler, later M06 interface work, new model backends, game content, live spend or automatic acceptance. The host must be available. No dependency or superseding policy decision is proposed.

## Decisions

### 1. Reconnect through the existing host

Add a host-facing coordinator in core/resume.py. A trusted launcher supplies the same verified host factory and pinned planning inputs as delegated_apply.py. Each fresh process reconstructs boundary, executor, adapter and clients through that factory. Never deserialize executable callbacks or use a model-selected host. Expose explicit resume separately from status. Run bounded eligible steps through the existing executor and graph independently of the UI. Check cancellation, steering and lease ownership at each effect boundary. Persist progress before yielding. Missing or unverified hosts return a waiting reason, required evidence and responsible actor. Existing Apply refusal still blocks direct implementation.

Read the authoritative ordered log in core/progress.py without updating status.json or creating locks during observation. Preserve snapshot publication for writers. Validate sequence, revision and identity across progress, result and review. If observations race a writer, retry a bounded read or report indeterminate. No automatic repair on read. A stale heartbeat alone cannot prove the lease owner died.

### 2. Decide once per operation

Revalidate run, contract_version and digest, frozen inputs, host identity, candidate, authority and storage compatibility. Acquire the existing exclusive run lease before mutation. Require trusted evidence of owner death before reclaiming. Reconcile pending ledger publication under its guards and release them before host callbacks. Preserve operation guard order. Use core/journal.py and core/effects.py to bind the original before and intended after state to the matching checkpoint and receipts. Keep one executor history. Rebuilding stage history from chat or replaying a whole group would duplicate effects.

| Evidence | Permitted action |
| --- | --- |
| Exact completion or proven Git after-state | Verify content and provenance, complete only missing publication, retain successful peers. |
| Exact before-state plus proof of no effect | Retry an eligible local step within bounds. Release a paid hold only with matching evidence and authority. |
| Missing or conflicting proof, invalid output, unknown usage | Preserve exposure, original diagnostics and last verified candidate. Require explicit reconciliation under D-31. No replacement on timeout. |
| Proven rejected result with usage | Charge once. Require separate authenticated replacement authority, fresh request ID, identical approved inputs, remaining limits and new review. Consume authorization once across reconnects. |
| Pending review, cancelled, abandoned or completed run | Keep outcome and original references. Only the matching human decision may advance review. Only existing D-29/D-30 protocols may recover budget abandonment. |

Check fresh authority before reservation and dispatch. Bind reconciliation decisions to actor, operation, evidence, contract and candidate. A callback returning true without validated evidence cannot authorize worker re-entry. Persist intent before any replacement effect and verify its receipt before advancing. Settlement through BudgetLedger.request_binding grants no execution rights. Keep unknown historical holds blocked. Use contract_version as the sole cycle number.

### 3. Recover owned resources

Use core/workspaces.py and the existing workspace manager. Validate repository identity, branch, recorded revision, ownership, index, tracked and untracked files, required artifacts and path confinement. Prefer reopening a clean exact match. If missing, reconstruct only a proven candidate into a fresh short external location and verify its tree and input hashes before binding the new handle. Preserve the original branch and worktree registrations. Never force checkout, prune unrelated registrations or reconstruct lost uncommitted changes by guessing. Wait on conflicts or unavailable evidence.

Inject host resource and session observations. Require enough memory, storage and exclusive verifier capacity. Reconcile process identity, project, request and completion before controlling an owned session. Queue heavy checks durably under pressure and re-evaluate on a later authorized tick. Preserve user sessions and unrelated work. Keep case handling behind StackAdapter, generated-file exemptions intact and verification sequential and blocking. A missing verifier receipt cannot establish success.

### 4. Resume the responsible work

Reuse core/integration.py, core/repair_evidence.py and core/local_executor.py. Preserve per-unit defect_class, original finding ID, last verified revision, trend and attempts. Route pre-freeze author issues only to the test author. Frozen tests, requirements and baseline changes return to the Architect. Code and asset issues use approved owners and scopes only. Model an asset through a synthetic adapter fixture. Missing ownership stops for planning. Infrastructure enters recovery without consuming a defect attempt. Ambiguity retains independent review. Expand excerpts only on demonstrated need within disclosure grants. Apply existing STALLED, REGRESSED and exhaustion rules across restarts. Recheck affected dependencies and all mandatory final gates. Never reuse stale approvals.

### 5. Route within subscription and ledger limits

Use a deterministic selector in core/provider_routing.py before binding a fresh operation. Filter by current grants, role separation, capability, destination, evidence access, effort, risk, subscription availability and hard limits. Prefer sufficient deterministic work, then the least costly qualifying approved subscription using stable policy order to break ties. Record the reason, identity, forecast and quota provenance. An escalation needs documented need and authority. Unknown quota stays unknown. Wait when eligibility cannot be proved. Recheck through ModelCalls at dispatch. Never change an existing paid identity or silently switch after failure.

Retain D-32 explicit dispatch-accounting consent when hard caps are unavailable, the 50,000 Coder ceiling, mandatory final Judge capacity and all seven applicable allocation levels. Keep credit overages off. No local AI or paid fallback. Separate current capacity from subscription quota. Run renewal and standing replacement examples only in isolated offline policy fixtures. No production D-33 switch.

### 6. Establish evidence before changes

Independent test authors freeze controls, expected stops, child crash points and oracles before implementation. Use real private Git repositories and separate processes with synthetic hosts, fake clocks, resource observations and providers. Compare immutable before/after snapshots, effect IDs, candidate trees, user files, sessions, leases, approval references and attributable costs. Normalize only documented volatile fields. Preserve real interrupted charges separately. Keep planning out of runtime contracts. Use inline compliance and quality reviews under the framework workflow.

## Risks / Trade-offs

- [False replay safety] → Cut between durable writes and external effects. Verify one actual effect independently of checkpoint counts.
- [Stale routes or leases] → Recheck immediately before effect and fail closed when evidence changes.
- [Accidental policy expansion] → Test negative authority cases and production denial alongside isolated policy simulations.

## Migration Plan

Keep existing storage readable. Version any new recovery evidence independently of contract_version. Document readable, resumable, migratable, archival and unsupported states. Test older, current, future and truncated copies. If conversion is required, interrupt and repeat it twice on isolated copies with reversible mapping. Preserve archived references and original hashes. On rollback quiesce owned workers, retain new ledger events, grants and revocations, and inspect the prior verified snapshot in isolation before resuming.
