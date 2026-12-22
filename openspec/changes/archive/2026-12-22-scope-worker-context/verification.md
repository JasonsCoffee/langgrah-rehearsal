
# M04 scoped context evidence

## Baseline

Captured git worktree list --porcelain, git rev-parse HEAD, git ls-files -s and git status --porcelain -uall with private pending hashes for all 16 checkouts. All matched the proposal snapshot. codex/scope-worker-context starts at b8c1bb0b78f715b48a7ae2851c9725b9d0eee612 with only the five planning artifacts and schema metadata pending.

## Reference before production edits

uv sync --frozen (93 packages) and uv run pytest -q tests/test_authority_disclosure.py tests/test_authority_review.py tests/test_codex_context_staging.py tests/test_model_calls.py tests/test_model_coding_workers.py tests/test_repair_evidence.py tests/test_resume_authority.py --tb=short exited 0. All 30 controls passed. uv run python tests/worker_context_probe.py exited 0. Before freeze corrected diagnostic column 54 to 58 and repeated the control with the same counts. All three corrected broad/full samples transmitted the synthetic sibling marker to the offline fake, measured 3713 in and 1751 out, version 1. Syntax, interface and targeted result checks passed. Remaining gates require integration controls. Digests in source, result, prompt, response order

    5e86b934b213dc9367d6330db3ebf784eced3b5eae9613b4bce3d258ad284f37
    1dc8a28ee9591f0566decd2b68a9b4152f13316b4efb2bae7cfade112b885c80
    43d0e97c0a1664b01fb489b0fa20ed61d081386e54d099bbec3ed1fed7833faf
    69fd2b1edf701a1fbefef40cb3d1149fe8197d3f0cc9e657ce9f78bc3a457535


## Frozen red evidence

uv run pytest -q tests/test_worker_knowledge.py tests/test_worker_handoff.py tests/test_scoped_context.py tests/test_compact_edits.py tests/test_context_efficiency.py --tb=short exited 1. Initial 24 failures, then 25 failed and one passed after adding paired blocking ladder and final review controls before freeze. Legacy full passed. The real worker sent the sibling marker despite scope, ignored denials, accepted full output and rejected the compact reply. Missing index, exchange, span, selection, reconstruction, schema and batch entry points failed at use. SHA-256 at freeze follows.

    2d03c9e02f792ff501f729f7926392b84f6414e67f9531c4346fe424b9959a15  tests/test_worker_knowledge.py
    e3e6de069066cc242e7191e0e90fabd45e7e2abbc5d11825090ecc12f58b6ac9  tests/test_worker_handoff.py
    79454d697d0e91f81638d3a620d7c90530f441ca625a7625079c994ea4438daf  tests/test_scoped_context.py
    74ed47c7500677661281d02eaff1c041762f1e874ad774f4379a7cb5faefc590  tests/test_compact_edits.py
    cbc4e0c4faf6de52095782ad71c226fd586b7df2d18b99da7a852b4b7f250809  tests/test_context_efficiency.py
    d85f633fb32b3e0b8fc7c16e47f87c3bcf9ac26d13bc226d646f083429147935  tests/worker_context_probe.py
    9d522f4a2af686dfe19d5d9e4a0048f56fd96f0f429d0d14d0a19e6e227550f6  tests/fixtures/worker_context/repair.json


## Implementation checks

All targeted pytest commands from tasks 2.1 through 4.3 exited 0. Counts in order were 1, 2, 12, 1 symbol, 22 adapter, 1 selection, 24 dispatch and compatibility, 2 reconstruction, 6 parser, 1 provider, 35 schema and limits, 15 batch and recovery. The 26-case frozen group from 1.9 passed before and after implementation-only refactoring. Recomputed all seven hashes.

A separate disposable Git smoke run used the existing local and workspace fixtures, synthetic frozen state and diagnostic, real _code, isolated capture and integration. First invocation worked. The second initially rejected its own already-applied source. Restricted replay to exact saved result plus matching apply intent. Both invocations then returned with one total fake request, unchanged source checkout and expected integrated bytes. Removing the scoped route blocked replay. No payment or live provider.


## Scenario review

The 13 scenarios in worker-context/spec.md map to the following frozen controls.

| Scenario | Implementation and evidence |
| --- | --- |
| Changed content and index loss | KNW-001 Index.update and query, test_index_update_rebuild_access_and_history |
| Ambiguous or inapplicable matches | KNW-002 Index visibility and adapter span, test_symbol_identity and test_actual_transport |
| Scoped learning | KNW-005 Source, promote, index history and test_lesson_and_retention |
| Reclaim disposable data | KNW-006 reclaim, test_lesson_and_retention |
| Replace a session | COL-001/002 Handoff, test_restore_question_in_fresh_process |
| Withheld assignment material | COL-002 restore and dispatch, same restart case plus test_revocation_and_full_pins and authority disclosure suite |
| Local repair | KNW-002/D2 select and prepare, test_actual_transport |
| Progressive expansion | KNW-002/D2 select, test_selection_progression |
| Missing mandatory input | D2 context_manifest, test_block_before_dispatch and test_revocation_and_full_pins |
| Exact repair | D3 reconstruct and validate_repair, test_reconstruction_exact and test_equal_blocking_gates |
| Reject the entire batch | D3 write_batch, test_reconstruction_refuses_bad_batch, test_no_fallback_or_out_of_span and test_batch_preflight_and_interrupted_capture |
| Provider limits and cache | RES-003 ModelCalls and Antigravity, test_provider_schema_and_replay, test_advisory_accounting and test_unsupported_and_ceiling |
| Matched comparison | J3 test_matched_repair with test_equal_blocking_gates |

COL-003/004 publication, downstream invalidation and unresolved exchange escalation belong to publish-production-artifacts. Publication references here carry no authority.


## Quality review

Reviewed SQLite transaction, scoped queries, manifest revalidation, adapter byte spans, claimed policy, staged transport, current source and authority checks, batch boundaries, effect identities and retry behavior. Cache reuse is disabled. Whole files remain mandatory when selected by host policy. No global maximum was imposed on unrelated legacy transports. Compact and shared Coder paths keep the 50000 ceiling.

Additional synthetic checks exposed two gaps. An altered executable retained the initial policy digest and a project identifier could survive in lesson metadata. Recompute the provider policy before authorization and use, check identifiers across metadata and content, commit promotion provenance and checksum the private handoff. Both negative probes now pass. Recheck required pins and reservation cost and constrain archived repairs to diagnosed targets. A post-reservation guard failure before dispatch releases only that unsent hold. The affected group including Antigravity, ModelCalls and resume effects passed 63 tests. Rechecked all 26 frozen cases after hardening.

The mixed configuration smoke used the Git fixture, synthetic frozen state, archived compiler finding, actual feedback projection and ModelCalls with intercepted CLI transport. A malformed synthetic event separator failed closed on the first test setup. With proper event framing in a fresh disposable run, two invocations made one simulated request, transferred no marker and charged one simulated 11000/90 receipt. Changing the route stopped recovery. These numbers are mock accounting inputs only.


## Integrated evidence

uv run pytest -q tests/test_context_efficiency.py tests/test_worker_handoff.py tests/test_scoped_context.py tests/test_compact_edits.py tests/test_worker_knowledge.py tests/test_ledger_admission.py tests/test_resume_effects.py tests/test_archive_before_recovery.py exited 0, 68 passed. Separate child-process probe rebuilt the deleted index, matched the assignment pin, resolved a dependency question and left the synthetic ledger unchanged. Signature, method, component and explicitly pinned dependency expansion reserved 3177, 3261, 8009 and 8168 offline units respectively, leaving 17385 of 40000. The dependency appeared only at the last step. No sibling marker, AI calls or transcripts in this exercise.

uv run pytest -q -s tests/test_context_efficiency.py tests/test_compact_edits.py exited 0, 10 passed. Three deterministic matched pairs on the same 240-field CRLF fixture with cache off, one offline invocation each, no expansion, retry or renewal, version 1 throughout. Same input budget 40000, stage allocation 4000 and compact target 500. The Unicode word/punctuation counter measures complete serialized fake prompts and replies. This excludes live CLI framing, provider tokenization, model reasoning and independent review costs. Response content is scripted, including precomputed span hashes. This single workload does not predict provider costs or generation success rates.

| Route | Input min / mean / max | Output min / mean / max | Sibling marker |
| --- | --- | --- | --- |
| Broad/full | 3713 / 3713 / 3713 | 1751 / 1751 / 1751 | 3 of 3 |
| Scoped/compact | 580 / 580 / 580 | 80 / 80 / 80 | 0 of 3 |

Both routes matched the source and result hashes above. Standard deviation zero in all columns. Scoped prompt and reply hashes

    9bafb12b996566b3e39c7d138930ad0cfeaea09d09ca963dd0af38d884f3e914
    ea4fdff7d25bcbfcd3b346c7c96da52dac4468a10f2e8462614e74500a4c04ce

Real adapter syntax and interfaces plus deterministic result checks passed in every sample. Separate paired gate controls ran the same blocking ladder for affected and full selections including compile and tests with offline doubles and a separate final review fake. No live Unity, provider, model review or human acceptance claimed. Cache savings unknown. Routine retrieval and handoff use no model.


## Final candidate and limits

The uncommitted candidate on codex/scope-worker-context is based on b8c1bb0b78f715b48a7ae2851c9725b9d0eee612. The 25 changed or new files under docs, src and tests have manifest SHA-256 487fec720f2de264e1dca9c028a75db92bc6b852cda3388c5db2d3befc9bafbe (sorted repository paths, each raw SHA-256, two spaces, path and LF, UTF-8). OpenSpec records excluded to avoid self-reference. Rollback uses a separate checkout of the base and preserves worktree edits, accounting and review history.

- uv sync --frozen exited 0. A first uv run pytest -q overlapped hardening and exited 1 with 1019 passes and one failure. It combined an already loaded Source definition with a later policy expecting provenance. The failing test passed in isolation. A fresh full run started after both files were finalized exited 0 with **1020 passed** in 979.77 seconds. One pre-existing TestResult collection warning in test_human_review.py. Used separate short private temporary directories, offline dependency resolution and credential filtering.
- uv run langgraph dev --allow-blocking with local ephemeral port, browser and reload disabled. Discovery probe exited 0, HTTP 200 from assistants search listed unity_coder. Stopped only the probe process tree and confirmed the listener closed.
- Pinned local OpenSpec strict change validation and git diff --check exited 0. All seven frozen hashes matched. Repeated worktree inventory matched all other 15 checkouts including pending bytes, indexes and HEADs. The M04 index and HEAD are unchanged. Only tasks.md changed among the six original planning files.
- No unmet offline Apply checks identified for this change. Support is opt-in and requires host-supplied manifests, scope, access checks and verified pins. No deployment, live token claims, semantic search, scheduled deletion or artifact publication. M04 remains open pending publish-production-artifacts. Formal OpenSpec Verify, sync and archive remain separate.

