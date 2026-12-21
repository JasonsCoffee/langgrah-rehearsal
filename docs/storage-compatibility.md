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
