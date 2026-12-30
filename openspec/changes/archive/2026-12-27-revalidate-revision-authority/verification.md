# Apply verification

## Preflight

HEAD a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. SHA-256 of git ls-files -s was bfeb7787eeb6c5521bf9892642afb78e9e35e2ff3b2aebd369c8f7058423c139. Captured 109 dirty and untracked path hashes with git ls-files -mo --exclude-standard -z. Compact JSON inventory digest df1a10d0639b2845feca4a07b41205b3f571df77c594c8c65f492a2a4df0aff9. Live ledger SHA-256 360727d97aa6400482322db41a29952b114682f847a3357814793627f7921135. Read only.

Reproduced W1 offline via Python -B using test_post_review_apply.rig, test_registered_fourth_cycle and a temporary directory. On the accepted pair, replaced the host grant callback with denial, called RevisionGrant.check directly and repeated target_verify. Probe exited 0 and showed denied authority but successful Verify of 440264bf. No live requests.

## Offline RED

Using UV_OFFLINE=1, PYTHONUTF8=1 and a unique external short --basetemp with forward slashes for each run.

- uv run --frozen pytest -q tests/test_revision_authority.py tests/test_revision_delivery.py -k "unbound_and_cli or archived_receipt" --tb=short exited 1. Two failures, three deselected. An unbound accepted fourth cycle returned a report. An archive receipt alone produced a transfer offer with synthetic destination and observation. Both expected denial. Neither probe made a transfer.
- uv run --frozen pytest -q tests/test_revision_authority.py tests/test_revision_delivery.py --tb=short exited 1, five failures. Only the two unexpected successes above count as behavioral RED. Exclude the missing revision_source keyword, missing require_revision helper and early read of an unavailable historical input in the numeric-bound case. The latter must require authority before attempting runtime reads. This case alone does not prove successful delivery through a numeric override.

The new tests exercise the registered synthetic pair with a copy for reconciled tasks, pending and completed Verify, grant scope variation, CLI refusal, delivery preflight, archive recovery and read-only history. Expected results are pending GREEN. The existing positive fixture remains frozen at 146fa1aa048434e21c93f745b48bd4df2129a05f0d15dff0efda03834c6a8b4a. Task 1.5 requires a separate owner decision before rewiring it. No production changes yet.

## Approved refreeze before production edits

Owner approved only the positive Verify setup in tests/test_post_review_apply.py. Reconcile on a planning copy and supply the original compiler and bundle. All 15 assertion lines are byte-identical. Prior SHA-256 146fa1aa048434e21c93f745b48bd4df2129a05f0d15dff0efda03834c6a8b4a, replacement fe304610e2532fd00f749b26dbe24b267ca5fb1ff21c410ad6af8ecc7906dd62.

Reviewed coverage of fresh authority, stale successes, untrusted input, CLI, restart, archive inspection and refusal before new effects. Frozen inventory includes conftest.py and all tests/ files except Python bytecode and __pycache__. SHA-256 of sorted JSON path to SHA-256 mapping (230 files) is b1dadae7fed21f0d817318428b4b4551550cfc31af87c569267dc20b3897790b.

- tests/test_post_review_apply.py fe304610e2532fd00f749b26dbe24b267ca5fb1ff21c410ad6af8ecc7906dd62
- tests/test_post_review_capacity.py f40846948625bb5687ef68141ada020273fd29192aeb76e7bb04e57ed6dd3755
- tests/test_post_review_consumer.py e8af51a8ded6304c9ab0f55a44dcc194af969ded8aca42690ba5079e2221975b
- tests/test_post_review_cycles.py 5df10ca1fdf08a8a7b85909e37bdd72235434da28ebb595178c5129cc7572192
- tests/test_revision_authority.py 8d5420aa9ce43f32ce0efcb09b889a0820e94728168f0fafa31d9322d47293d3
- tests/test_revision_delivery.py 05497e0ba0bce4fa30f3842cffd23dc059aaee39c897aa6f5425cdc34cba8ec3

## Focused checks and refactor

- uv run --frozen pytest -q tests/test_revision_authority.py tests/test_post_review_apply.py --tb=short initially exited 2 at collection due to a missing Callable import in openspec_verify.py. Added the import. Rerun exited 0 with 10 passed in 141.07 seconds.
- uv run --frozen pytest -q tests/test_revision_delivery.py tests/test_delivery_verify.py tests/test_delivery_archive.py tests/test_delivery_transfer.py --tb=short exited 0 with 9 passed in 197.14 seconds.
- Consolidated session scope and version checks, retained stricter policy, checked exact record version types and documented trusted inputs in docs/boundary-contract.md. Repeated both commands, exits 0 with 10 passed in 168.60 seconds and 9 passed in 237.44 seconds. All 230 frozen files match the refreeze digest.
- With PYTHONUTF8=1, uv run --project <worktree> --frozen langgraph dev --allow-blocking --no-browser --no-reload --port 58362 using a private copy of src and langgraph.json. POST /assistants/search returned 200 with unity_coder. Discovery harness exited 0 after stopping its server.

## Specification compliance review (inline)

### production-contracts — Admit a bounded post-review contract version

1. Approved fourth contract. openspec_verify.require_revision uses Compiler.admit against the original publication. test_registered_fourth_cycle verifies the same approved parent with both human votes and the existing call counts.
2. Refuse unsupported version changes. require_revision rejects invalid types and out-of-range versions. test_cycle_bounds and test_unbound_and_cli cover these and the absent source. Session._revision checks the run and contract path independently of the ceiling.
3. Revoke authority after acceptance. test_reopen_and_revoke exercises expiry, explicit denial and missing source data on the accepted candidate. The checked tasks and accounting snapshot remain unchanged.
4. Reject substituted authority. The same test substitutes the actor, project, predecessor, parent, evidence, owner request, run and bundle against the host's exact proof. test_numeric_override_and_restart checks a different contract digest.
5. Reopen the authorized successor. test_reopen_and_revoke compares reports after reopening services with a fresh resolver. Independent validation of the current planning copy preserves the original compiler snapshot.

### controlled-delivery — Verify the complete record

1. Reopen complete proof. Session.planning rechecks evidence before recording Verify. test_reconciliation_and_proof interrupts before publication, then repeats successfully with one Judge prompt.
2. Reject a false completion. accepted_pass retains existing coverage, Git, decision and final evidence gates. test_reconciliation_and_proof rejects lost votes and drift under both schemas.
3. Refuse stale proof before reconciliation. Session.evidence resolves authority before historical dependencies. test_numeric_override_and_restart rejects a raised ceiling and stale permission without edits. The fixture deliberately exercises preflight and does not establish a complete fourth-cycle delivery chain.
4. Inspect an archive after revocation. delivery_archive.history remains subject to inspection permission and hashes. test_archived_receipt_is_not_a_grant permits intact inspection, rejects denied access or tampering and blocks new archive receipts, offers and transfers without current authority.
5. Preserve ordinary verification. test_cycle_bounds passes versions one through three without a resolver. Existing delivery tests exercise ordinary reconciliation, restart, sync and transfer in disposable repositories.

All ten scenarios have offline coverage. No live target or real transfer is claimed.

## Code quality and authority review (inline self-review)

Reviewed openspec_verify.py and delivery_planning.py separately after the scenario review. The host callback stays outside run JSON, CLI arguments and task data. The guard compares run and contract before compiler admission, which reopens the original publication, recomputes pins and checks RevisionGrant against current host authority. Resolver errors become denials with a chained cause. Host authentication of enrolled identities remains essential. No cache renews a grant. Existing adapter path handling and independent approval checks are unchanged.

Session.evidence checks the versioned runtime chain and predecessor identity in addition to compiler admission. Pending and completed checks forward the source. Reconciliation, archive continuation and transfer recheck current authority before effects. Inspection remains read-only with integrity and permission checks. No code review blocker found. The missing import identified during collection was fixed and both focused groups reran after refactoring. No implementation edits followed those reruns.

## Final Apply evidence

uv run --frozen pytest -q exited 0 with 1585 passed in 1909.91 seconds (offline, no Unity). Post-suite comparison confirmed all 230 frozen inputs, including the approved fixture, match the refreeze digest. pnpm exec openspec validate revalidate-revision-authority --strict and git diff --check exited 0. Graph discovery is recorded above.

Resumption snapshot comparison confirmed unchanged HEAD, index and all unrelated pending edits. Differences limited to the approved fixture, the five Verify and delivery modules, docs/boundary-contract.md and this change's task and verification records. Live ledger digest matched preflight. No live provider calls, budget reconciliation, target changes, commits or pushes.

W1 is addressed in offline framework Apply. Formal OpenSpec Verify, sync and archive remain separate. No live fourth-cycle authority, complete target delivery, localization or further acceptance is claimed. Parent M10 task 4.6 stays open.

## OpenSpec Verify - 2026-12-27

| Dimension | Result |
| --- | --- |
| Completeness | 11/11 tasks, five artifacts, two modified requirements, no removals or renames |
| Correctness | 2/2 requirements mapped, ten scenarios reviewed against the evidence above |
| Coherence | D-33, the host boundary, immutable inputs and existing verification patterns preserved |

Fresh offline command: uv run --frozen pytest -q tests/test_revision_authority.py tests/test_revision_delivery.py tests/test_post_review_cycles.py tests/test_post_review_apply.py::test_registered_fourth_cycle --tb=short exited 0 with 8 passed in 162.66 seconds. All 230 frozen inputs still match. Strict change validation passed. The full regression run, ordinary delivery tests and graph discovery are the Apply evidence above.

- Production contracts. openspec_verify.py:87-136 checks run, version and contract and invokes compiler admission on the original publication. contract_compiler.py:126-141 checks current authority. A valid fourth cycle survived checkbox reconciliation and reopen. Revocation on the same accepted pair, expiry, substitution, resolver failure and unbound CLI use were rejected. W1 is resolved offline.
- Controlled delivery. delivery_planning.py:90-132 and 190-239 guard session evidence and both accepted-pass calls. delivery_archive.py:148-172 preserves authorized inspection and guards new effects. controlled_delivery.py:64 and 118 recheck authority for offers and publication. A numeric override or stored receipt did not suffice. Existing completion, vote, evidence and destination checks remain in place.

No critical issues, warnings or suggestions. All change checks passed. Ready for archive. Live fourth-cycle delivery and localization remain outside this verification. No live calls or budget changes. M10 task 4.6 remains open.
