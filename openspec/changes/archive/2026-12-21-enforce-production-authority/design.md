# Design

## Context

The approved architecture assigns product choices and final acceptance to the human. The registered pipeline owns execution. Host authentication, contract ownership, model accounting, independent Judge evidence and revision-specific review already exist. Enforce authority before effects while keeping those checks. M01 supplies the rollback base and offline test approach.

## Goals / Non-Goals

Make delegated authority explicit, bounded, revocable and inspectable. Keep routine work inside standing grants without repeated human prompts or extra model calls. Exclude new schedulers, paid replacements, provider activation, a general permissions UI, repair packet redesign and actual release operations. The second M02 change exercises finding propagation and convergence.

## Decisions

### 1. Authenticate at the host and decide in portable core

The trusted host supplies verified actor and issuer identities, current grants, source rights and destination identities. Never trust a role or endpoint asserted in a prompt. In src/unity_coder/core/authority.py evaluate a typed request against a versioned policy and return allow, refuse or refer with a reason and responsible actor. Missing or conflicting facts block the effect. A prompt-only rule cannot constrain a transport or file write.

A worker can change its own permitted outputs. A specialist planner resolves domain conventions. The Architect owns shared interfaces and contract revisions within the mandate. The human decides product scope, creative direction, exposure, ceilings and acceptance. The engine schedules and enforces. Judges inspect and recommend. Refer the smallest affected scope. Run-wide cancellation retains its existing meaning.

### 2. Bind grants to real effects

Use stable grant and operation identities, actor, issuer, run and contract digest, unit or branch scope, resource and operation, destination, validity, limits and applicable candidate or input hashes. Check the intersection of valid authority and existing constraints. Never aggregate unrelated partial permissions. A valid bounded grant can cover several distinct assignments. Replay of one operation cannot create a second charge.

Wire the checks at delegated host admission, worker writes, actual provider dispatch and review or delivery boundaries. Before new reservation check the exact resolved request. Recheck under the same ordering mechanism as revocation at dispatch admission. Persist admission before the external call, release the lock before waiting for I/O and reconcile late outcomes. A revocation ordered first blocks dispatch. An admitted operation with uncertain effects retains its hold. Release only on proven non-dispatch or normal settlement. Do not introduce automatic replacements, fallback, overages or new budget windows. Keep D-30 through D-32 and the pending D-33 boundary.

### 3. Keep a private decision history

Persist versioned, host-controlled grant, revocation, steering, admission and human decision records under the existing private run root, separate from the source tree and planning record. Use existing guarded atomic writes and journal identities. Preserve receipt references, not payload copies. Use idempotent operation IDs and reject conflicting replays. Reconstruct active scope on restart and revalidate against the host. Unknown versions, broken links or stale policy allow no new effect. Existing results remain available for historical inspection. Explicit authenticated current inputs may satisfy equivalent checks. Never infer new standing authority from old success or rewrite old receipts.

Status is read-only. Pause blocks only the selected scope and dependents awaiting its outputs. Cancellation reconciles active work and quarantines late output. A scope change keeps compatible outputs while the Architect revises affected contracts. Resume requires valid current authority. Neither unpausing nor restarting resets charges.

### 4. Authorize the payload and isolate the Judge

Resolve the actual endpoint, including provider routing, attached artifacts and any context visible to a CLI worker. Require permitted categories, recipient and usage rights before supplying bytes. Block when the transport cannot enforce that boundary. An optional withheld item must be omitted and recorded. Missing mandatory evidence blocks the affected request. Revalidate any new route independently. Use synthetic assertion, image-region and motion references for C2 access tests.

Give a separate reviewer session read-only inputs, approved criteria, spec, original evidence and candidate material. Exclude worker rationale and identity cues per architect-execution. Verify effective model and contributor identity before dispatch and validate the receipt again afterwards. Retain separate model, temperature and D-28 routing requirements. Never let reviewer access mutate tests or candidate bytes. Keep routing, actor, policy and evidence IDs in a separate redacted audit. No standing panel or new paid call is needed to decide access.

### 5. Preserve exact human scope

Extend the host-authenticated review boundary without weakening D-24 or D-26. Match the applicable decision set to the exact candidate, input and evidence digests. Distinguish visual and behavioral decisions, refusals and explicit deferrals. A deferral cannot waive a mandatory failure. An existing code-only decision stays limited to that scope. Revisions invalidate affected acceptance while retaining history. A grant to transfer cannot authorize publication. Use spies to prove denials without adding actual merge, push or release functions.

### 6. Keep verification independent

Maintainers freeze the offline fixture set before implementation. Use deterministic time, private repositories, transport and write spies, and concurrent restart tests. Keep StackAdapter path rules, generated exemptions, protected tests, per-unit defect_class, blocking verification and contract_version as sole cycle. Keep runtime artifacts beside their existing spec or in private state as appropriate. No engine or language dependency enters core. Record per-ID evidence and a human review for AUT-004.

## Risks / Trade-offs

- [Queued work uses stale authority] → Recheck after dequeue, replay, route resolution and immediately before effects. Race revocation against admission with a controlled barrier.
- [Legacy host cannot prove permission] → Name the missing input and block that action. Test existing valid paths and reject any silent direct fallback.
- [Audit leaks sensitive data] → Use typed reason codes and opaque references. Test with recognizable synthetic secrets.
- [Overbroad pause] → Compare independent and dependent traces, including a late receipt and a fresh process.

## Migration Plan

Introduce the gate with protected host inputs and document the private schema in docs/storage-compatibility.md. Exercise current, legacy, future and damaged examples on copies. No in-place conversion. Preserve the original M01 revision and private logs. On rollback stop new admissions, reconcile outstanding effects and restore only an isolated compatible checkout. Never discard revocations, restore invalid authority or erase usage.
