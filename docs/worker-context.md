# Worker context

## Restore a role

1. Start from host-approved records and the private run store. Keep each recipient, policy, accepted snapshot and worktree in a distinct private namespace and SQLite file. The host verifies source pins, provenance and permissions before supplying Source objects. Execution facts contain only approved references. Keep raw ledgers and unreviewed material outside the manifest.
2. Call Index.update with the complete current manifest. Keep its generation with the assignment. Supply that expected generation to query. Refresh on any source or grant change. Stop on failed refresh. For loss or corruption, create a fresh projection from the same pins and compare generation and sorted results. Never recover charges from the index. Search uses literal phrases and stable ID order. Only explicitly authorized historical views may set history=True.
3. Load Handoff.restore with project, run, unit, role, destination, candidate, contract_version and contract digest. Check the assignment, decisions, constraints, pins, checks and open exchanges against current authority. The host authenticates participants and checks the exact resource digest through a Request policy at start, record and restore. Require an explicit allow. A response points back to one question. Repeating identical records is safe. Resolve a changed pin, grant or ownership request through the Architect before continuing.
4. Recheck disclosure at dispatch. Keep private drafts out of exchanges. Judges get independently authorized review material. Never attach a transcript to repair missing evidence.

## Retain evidence

Keep permanent approvals, operational checkpoints and historical evidence. Capture facts from versioned source data. Proposals require evidence, a host-supplied identifier inventory and review of the exact generalized candidate including metadata. Reclaim only synthetic, privately owned disposable scratch data. All producers must share the retention guard. Supply a trusted inventory, a fresh authorization check and a live reference lookup. Unknown answers, edits or links prevent removal. No scheduled cleanup.

Exercise restart, denial, rebuild and retention with `uv run pytest -q tests/test_worker_knowledge.py tests/test_worker_handoff.py`.


## Select a request

A trusted host supplies Scope through ModelCodingWorkers.scope_for(unit, stage, operation). Verify the exact contract, base, diagnostic digest, destination and owned source bytes. Bind authorization to the exact package digest. Require the approved constraints, applicable checks and all mandatory text via context_requirements. Supply actual UTF-8 text hashes under the existing runtime resilience rules. A symbol excerpt never satisfies a whole-file requirement.

An ordinary method repair sends the excerpt and relevant declarations. To require the full target, pin its exact owned path and the SHA-256 of its complete UTF-8 bytes in the unit's context_requirements. Preserve the BOM and original line endings. The approved package then includes the whole file alongside the editable method excerpt. Only the method can be changed. A path alias or dependency cannot substitute for this pin. Budget for both representations and provider framing. If approval or capacity is missing, dispatch stops without truncation or a wider retry.

Use select for a signature lookup. An exact repair diagnostic allows the enclosing method directly. For a wider request provide the prior Package and a specific reason. Advance one level at a time to component then explicitly pinned dependencies. Keep pins and assignment fixed. Costs include provider framing and reduce the remaining input allowance. Keep the private parent record and its authorization available on resume. The executor records scope, cost, remaining allowance, reason and hashes before invocation.

The payload carries the unit criteria, instructions, interfaces, constraint and check lists, approved whole text, diagnostic, path, original digest and byte-addressed excerpts. The adapter selects declarations. Recheck the final serialized payload at the provider boundary. An ambiguous declaration requires a more precise pin. Changed evidence requires fresh verification. A mandatory context overflow requires a new authorized plan. Do not trim required text or switch silently to a wider route.


## Configure and recover repairs

Keep the ordinary ModelCodingWorkers for explicit full-file creation, test authoring and legacy jobs. For a mixed run pass a second ModelCodingWorkers as LocalExecutionServices.repair_workers. Configure it with an explicitly approved AntigravityCoder(compact=True), the same model configuration, stage allocations, authority, ledger, subscription route object and mandatory context policy. Use the same independent Judge. Bind scope_for to an approved operation and the digest of its exact projected feedback. A standalone scoped worker requires a Scope for every coding operation. Absent support blocks the repair.

The compact-v1 response contains a nonempty reason and ordered edits with path, source SHA-256, start and end byte offsets, expected SHA-256 of the original span and UTF-8 replacement. Use original half-open intervals. A worker can copy the editable excerpt's offsets and digest when replacing a method. Only existing owned text is eligible. Refactor may report an empty list. The executor validates reconstructed bytes, interfaces, stage, frozen inputs, capture and ownership before integration. Resume only the matching effect identity. Keep interrupted receipts for reconciliation. To roll back, pause pending operations, preserve the private records and return to the verified base in a separate checkout. Never recycle an operation ID across formats.

On restart, retain the original per-unit pin and byte snapshot. Never recompute the pin from the repaired file. The executor checks current disclosure authority, the original assignment, feedback and every other required file. If target bytes changed, the saved worker result, apply identity and verified Git history must account for those exact bytes. Missing or conflicting evidence stops recovery. Preserve the records for reconciliation. The offline regression in `tests/test_pinned_repair_targets.py` checks a second executor against the same operation and ledger.

Select a positive output target up to the smaller of the stage limit and 50,000. Reserve the framed request and approved target. The subscription backend accounts actual overruns. No reusable response cache is enabled. Cache reads alone do not establish savings.

## Reproduce the comparison

Run `uv run pytest -q -s tests/test_context_efficiency.py tests/test_compact_edits.py` offline. Compare the printed input and output counts separately. The fake measures serialized prompt and reply with the frozen lexical counter. Provider framing is reserved separately. Require three stable pairs, identical bytes, no scoped sibling marker and unchanged contract version. The paired ladder uses real syntax and interface checks, simulated compile and test results and a separate review fake. Run the complete offline suite for integration and recovery controls. This benchmark cannot estimate live subscription usage.

