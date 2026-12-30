# Storage compatibility at M01

This matrix describes the offline gate against d7a76f5. A cycle is contract_version.
It never supplies a missing format identifier. Unversioned means a recognized shape
at this revision, with no generic forward-compatibility promise. The gate rejects
unknown or truncated shapes before dispatch. Native readers alone are not a
general schema firewall.

| Stored family and reader or writer under src/unity_coder | Revision | Read | Resume or reuse | Migration and evidence |
| --- | --- | --- | --- | --- |
| Specifications, contracts and pinned profiles, core/contracts.py and core/target_profiles.py | format_version 1 for contracts and target profiles, referenced bytes by digest | Validated references | Only with matching identity and ownership | None, test_contracts and test_target_profiles |
| Planning snapshot and run identity, core/architect_boundary.py and core/cycles.py | 1 | Bound to inputs | Validated context and cycle only | None, test_architect_boundary and test_cycle_transition |
| Execution snapshot, progress and result, core/executor.py, core/progress.py and core/lifecycle.py | 1 | Same revision | Active work only under service guards, terminal history is archival | None, test_executor_graph |
| Operation journal, effects, branches and workspaces, core/journal.py, core/effects.py, core/branches.py and core/workspaces.py | Unversioned | Matching operation, revision and lease | Reconcile effects before retry | None, test_recovery and test_production_effect_recovery |
| Budget, core/budget.py | Unversioned unit calls at 11c4b57, also contract-wide Judge from 1182b6d | Matching limits, cycles and lineages | Existing reservations count until reconciled | Identity copy, test_budget and M01 ledger |
| Model call, core/model_calls.py | Legacy identity without upstream_provider | Read with empty upstream only | Reuse confirmed response only for identical request | Copy adds empty upstream, M01 old |
| Model call, core/model_calls.py | Current identity with upstream_provider | Same identity | Reply reusable, unresolved failure blocks retry | Idempotent copy, M01 current |
| Provider receipts, request and call state, core/antigravity.py, core/codex_backend.py, core/direct_deepseek_client.py and core/context_call_accounting.py | Provider-specific unversioned records | Same provider and policy | Reconcile unknown results first | No cross-provider conversion, test_token_limits |
| Grants and recovery, core/coder_extension.py and core/recovery.py | Unversioned extension, cycle identity 1 | Authorized operation only | Bound to original policy and run | No renewal, test_coder_extension and test_abandoned_recovery |
| Judge, review, acceptance and delivery, core/review.py, core/completion.py and core/architect_boundary.py | Review and result v1, associated evidence by reference | History with valid links | History alone grants neither resume nor delivery | Preserve links, test_final_review and M01 archive |
| Evidence, presentation, frozen tests and dossiers, core/evidence_packet.py, core/presentation.py, core/tdd.py and core/dossiers.py | Evidence packet 1, other revision-bound records | Matching hashes | Reverify changed inputs | No automatic conversion, test_presentation and test_verification |
| Managed constraints, core/constraints.py | 1 | Valid managed block | Only with confirmation | None, test_constraints |
| Context and packing, core/context_packing.py and core/context_optimizer.py | Packed packet 2, derived cache by identity | Rebuildable | No execution authority | No migration, regenerate from inputs |
| Host policy, routing, service and local worker state, delegated_apply.py, core/execution_host.py, core/local_executor.py and core/loop_control.py | Revision-bound, no common version | Matching host configuration | Qualified host only | None, test_delegated_apply |
| Adapter materialization, CLI and transport evidence, adapters/unity | Adapter-specific | Same target and revision | No portable replay authorization | No conversion, test_candidate_materialization |
| Private recovery manifests and Git bundles, scripts/framework_baseline.py | Digest-pinned unversioned | Independent pin required | Restore into new copies only | No live migration, test_framework_baseline |
| Unknown fields or future versions, truncated or damaged fixture | Unsupported | Diagnostic only | Never | Reject before writes, M01 future and truncated |

Test names refer to modules under tests/. M01 fixture names refer to
tests/fixtures/framework_compatibility/manifest.json. No conversion is claimed
for a family lacking a proven mapping. Keep original evidence when a reader is
missing. The simulation wrapper is a test fixture, not a new runtime format.

## Offline results and reproduction

Run `uv run pytest -q tests/test_framework_compatibility.py` for the gate.
For a clean comparison, use the pinned environment's Python with
`-I -B <runner> <exact-commit> <new-private-directory>` from each measured
checkout. Use the same external scripts/framework_compatibility.py and
adjacent frozen tests tree for the reference and candidate. Compare JSON
including missing evidence and holds. The runner rejects changed runtime trees
for M01. Later optimization work needs separately reviewed pins.

Both receipt shapes replay through ModelCalls.generate with dispatch disabled.
The legacy evidence is the reader's explicit empty-upstream default, without
an inferred historical release number. The migration fixture adds just that
field, retains a hashed original and requires a verified completion record.
Confirmed 3 input and 6 output plus a pending 1030 and 32 remain 1033 and 38.
An interrupted conversion has no completion record. Repeating the conversion
and reopening completed output produce the same destination digest.

The synthetic archive holds hash-linked task, contract, candidate, Judge and
human records. Matching history is inspectable, never a delivery credential.
Changed candidates and absent capabilities fail the compatibility check.
The fixture gate recognizes only these pinned records. It does not add a
general importer, confer authority on legacy data or alter live readers.

## Private production authority

Format 1 stores the host policy digest, revocations, interventions, operation
bindings and audit in the private run's authority directory keyed by contract
digest. The host retains verified grants and reconstructs them on each open.
The checksum detects damage. Access control on the private root and the
trusted host establish provenance. Denials use separate content-addressed
records so a refused operation cannot modify a restored policy.

Inspect historical results without enrollment. Missing, incompatible, damaged
or differently scoped records cannot resume. Never initialize over a lost
record or infer authorization from a receipt. Enroll only fresh mandates,
reconcile holds first and keep the earlier records. No in-place migration.
For rollback stop dispatch, preserve private history including revocations,
compare copies and use the compatible isolated checkout for inspection.
Older readers cannot enforce new gates and must not resume protected work.

## Repair evidence

Version 1 records keep immutable originals under the private service directory.
Each reference binds category, reproduction context, candidate and content hash.
The service checkpoint indexes occurrences by issue ID and operation. Restore
only exact compatible inputs. A four-field violation has unknown coordinates.
Do not infer them. A historical review remains readable without creating new
evidence or permission. A missing, damaged or unsupported required original
blocks dispatch. Inspect a copy, reconcile usage and obtain fresh verification.
Rollback to 7021ead is for isolated inspection. Retain evidence and revocations.

## Review rollback

A private review_bases entry records the source, unit and revision through
a reference to a version 1 review-base original and its baseline plan.
The snapshot binds the run, contract, operation and exact owned bytes,
including absent files. Final and human repairs keep separate baselines.
A mechanical refactor can change the Green snapshot independently.

On regression, resume from the existing transaction and review-actions plan.
Check the reviewed candidate, original decision and ordered integration
receipts before continuing. The same operation IDs identify durable grants
and completed effects. Keep history, counters and unknown usage holds.
Restoration invalidates shared and dependent evidence. A changed candidate
requires fresh verification and human review.

Older checkpoints remain readable. If a required baseline is missing,
corrupt or incompatible, stop and reconcile against preserved originals.
The same applies to lost receipts, changed ownership, withdrawn authority
and unrecognized commits. Preserve partial effects for inspection. Never
infer a baseline from the latest mechanical snapshot or reset the checkout.


## M03 shared accounting

A trusted private state root holds `.agent/execution-ledger.json` version 1. Its checksum covers scopes, grants, run bindings, run states and any pending publication. The per-run `budget.json` with a shared binding is a projection. Count the authoritative data once. Checksum validation detects damage. Authorization still comes from the host.

Use `execution_ledger.inspect_snapshot` on a private copy. Current, legacy, projection, unsupported and corrupt are inspection results only. An old run without a binding keeps its original single-run rules. Legacy totals may lack stage, provenance or dispatch evidence. Never enroll historical calls by guessing these fields. Preserve model receipts, original limit extensions and archived recovery evidence alongside the budget. No in-place migration is provided.

A pending transition retains the prior projection hash and intended state. Stop writers and recover under the matching exclusive run lease. Only the exact before or after projection is eligible. Missing dispatch proof keeps the full hold. Divergent, incomplete, corrupt or newer records require review before further use. Preserve separate original and recovered copies and compare their hashes. For rollback use revision `127afdf` on an isolated pre-change copy for inspection only. Keep all new charges, holds, grants and revocations before reconciling forward. Never run the old writer against enrolled state.


### Request bindings on existing holds

New direct reservations store their accounting identity in the existing shared call binding field. Read it with `budget.request_binding(call_id)` under the original run. A later revision cannot reconstruct missing evidence. Lookup rejects unknown operations, unshared budgets and absent or blank bindings.

An unresolved shared hold without a usable binding keeps its full exposure. The run reports waiting and blocks new dispatch, including previously reserved peers. Preserve the ledger, projection and receipts together for owner review. Never backfill an identity, infer zero consumption or start a replacement. This correction provides no historical migration. Unshared runs retain their original accounting rules.


## M03 worker reconnect

| Evidence | Read | Resume | Migration and retention |
| --- | --- | --- | --- |
| Executor v1 with matching run, contract, transitions and original effects | Yes | Only under a verified host and lease with current authority | Existing format, no conversion |
| Executor v0 marker | Classification only | No | Archival only, preserve original bytes |
| Future, truncated, inconsistent or foreign checkpoint | Diagnostic only | No | Preserve for inspection |
| Verification journal completion with evidence hash | Check exact request, candidate and bytes | Reuse matching completion only | Legacy unpinned completion needs independent review before replay |
| Reconciliation proof under the private run | Host audit | Requires current evidence checks and matching operation | Preserve with original operational result |

Use inspect_checkpoint on private copies. Readability never grants execution, acceptance or delivery. Historical review evidence remains inspectable even when a host disappears. Keep the original immutable before and after references and resource history. No automatic migration is performed.


### Private resume evidence

| Record | Read support | Resume decision | Retention |
| --- | --- | --- | --- |
| Reconciled operation v1 | Host compares result, proof hashes and identity | Recheck current authority and exact operation | Preserve original evidence and retired result |
| Subscription route v1 | Private decision, estimate and quota source | Changed decision blocks reuse for that operation | Preserve with the model receipt |
| Replacement claim list with v1 entries | Inspect original and fresh IDs, actor, grant digest and evidence | A claim consumes permission even if interrupted before the send | Preserve both operations and reconcile charges separately |

These are additive records. They do not change the executor format, migrate an
old ledger or create a new contract cycle. Treat unreadable records as unresolved.


### Stopped checkpoint transitions

Paths below are relative to the private run. Copy the complete private state
layout for inspection. Record versions are independent of contract_version.

| Record or phase | Read support | Resume decision |
| --- | --- | --- |
| Executor v1 with no previous stop | Existing structural checks | Normal stage and authority checks |
| Ended with its active result | Inspect original outcome | Only explicit authorized reconciliation or a matching human decision may select a successor |
| transitions/<operation>.json v1 | The stopped step links its decision by SHA-256. The receipt binds run, cycle, contract digest, operation, candidate, result digest, successor and decision. | Validate the exact link and original evidence. A receipt alone cannot activate an ended checkpoint. |
| Successor with retire_result | Active copy, identical archive or both | Publish a missing archive before removing the matching active copy. Clear the marker only after archival. |
| Successor after marker removal | Exact archive and decision required | No stale active result. An already pending successor may have its own terminal result, subject to service reconciliation. |
| Earlier retired step | Retain its linked decision snapshot and archive | Validate history independently of later human decisions |
| Historical transition missing proof, unknown receipt version or conflicting copies | Preserve bytes for inspection | Wait for reconciliation. No inferred permissions or automatic conversion. |

Cycle one retains resumed-results/step<index>.json. Later cycles use
resumed-results/v<cycle>/step<index>.json to avoid reusing a step number.
Keep operational proof and review material in the protected run store. A
digest detects mismatches within trusted storage. The host must protect
the records from unauthorized writes. For rollback, quiesce owned workers
and preserve all decisions and accounting. Keep affected runs paused if
the previous validator cannot enforce the same transition checks.

## Controlled delivery

Private records in the run's delivery directory use format_version 1 independently of contract_version. Identity pins are SHA-256 of canonical records. The trusted host protects originals, policy and operation records outside worker access.

| Family | Read | Resume or reuse | Migration |
| --- | --- | --- | --- |
| Existing invocation, final review and scoped decision records | Original readers and retained history under current rights | Require exact pass, applicable contract chain, current policy and complete votes | No inferred or synthesized decision |
| Reconciliation and Verify v1 | Compare source hashes and full proof | Only matching intent and exact task locations | None |
| Archive plan, sync and move intents, historical receipt v1 | Check independently held plan pin, object hashes and archived files | Only a proven transition under current grants | None |
| Feature intent and receipt v1 | Check exact repository, base, operation, completion and witness | Reconcile one effect or hold ambiguity | None |
| Legacy runs without delivery records | Existing history remains readable through original readers | No implicit delivery rights | Fresh verification required |
| Unknown versions, missing inputs or truncated records | Report unavailable proof and preserve originals | No dispatch, transfer, renewal or silent repair | Unsupported |

No format conversion occurs. If a future migration is required, use a separately reviewed reversible copy. For rollback disable new operations, retain the source inventories, prior refs, receipts and accounting. Never force a ref back over later work.


## Successor write compatibility

| Record | Read and resume | Migration and rollback |
| --- | --- | --- |
| Authority format 1, exact grants | Original policy digest and admissions. No successor writes. | I1 and I2. No conversion or in-place opt-in. Preserve original bytes. |
| Authority format 1 with successors_v1 policy and writes_v1 journal | Identical grants, owner authentication, Git history, frozen inputs, operation identities and verification receipts required. | I1 and I2. No migration. Stop before rollback. Keep the current reader for audit. An older binary cannot resume the extended policy. |
| Missing, changed, truncated or unknown proof | Refuse effects and preserve valid history. | I3. Reconcile from trusted originals. Neither archived evidence nor restoration grants permission. |

Retain the original service effects and verification files with the authority
journal and accounting ledger. Resume through the owning coordinator after
worker and lease reconciliation. A matching staged file is left untouched.
A recorded integration can be reused only with its original worker output,
parent and tree. A torn or ambiguous operation stays held. Do not issue a
replacement or renew the allowance during recovery. See the legacy,
interruption and changed-proof cases in tests/test_successor_recovery.py.
