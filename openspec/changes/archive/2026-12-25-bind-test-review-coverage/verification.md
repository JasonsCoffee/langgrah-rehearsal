# Apply evidence

## Entry

Base a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. Recorded HEAD, index and dirty or untracked file digests across 22 checkouts. M10 had 51 pending files. Existing edits include local_executor.py, delegated_apply.py and docs/delegated-apply.md. Preserve them in place. New tests are test_test_review_coverage.py and test_pinned_test_rejection.py. Additional implementation paths are contract_compiler.py and coding_workers.py. Only this change's tasks and verification record are in scope otherwise.

docs/production-contracts.md binds H and the companion before dispatch. docs/boundary-contract.md allows bounded preparation for editable inputs. parallel-tdd requires independent review before the runtime freeze. The original prepare branch used missing bytes or previous attempts to authorize authoring even for H. Its Judge received the short spec and general file context without mapped checks. Parent task 4.3 remains held. The live inventory covers 54 files with digest 5af9fae7d69161987ccee6b723fac469122e678d59e92873f70da48d2125b67b.


## RED and freeze

- `uv run pytest -q tests/test_test_review_coverage.py` produced eight expected failures. The prompt omitted “Interact, restart and measure layout”. All seven admission faults reached review.
- `uv run pytest -q tests/test_pinned_test_rejection.py` produced four failures and three passing controls. Both registered calls entered test_authoring after rejection. Missing H also entered authoring. The settled review returned preparation with no terminal result. Editable preparation, malformed replies and retained reservation controls passed.
- Before production edits, SHA-256 over sorted, indented JSON of repo-relative file hashes from `git ls-files --cached --others --exclude-standard -z -- tests conftest.py` was `5a43dd04ab9a823684a8173784ac8a4dc48630d4f772cc69ea67c4685efcd6ce` (220 files including the two new modules). All 218 prior pins matched. Offline runs use unique short temporary roots.


## Focused verification

Offline `uv run pytest -q` with short temporary roots and the following selections passed.

| Selection | Result |
| --- | --- |
| tests/test_test_review_coverage.py -k admission | 7 passed, 1 deselected |
| tests/test_test_review_coverage.py | 8 passed |
| tests/test_pinned_test_rejection.py | 7 passed |
| Both modules before and after refinements | 15 passed twice |

## Specification review

| Scenario | Evidence |
| --- | --- |
| Shared automated and live requirement | test_wire_and_replay inspects actual serialized inputs. H sees both tasks, I only play. Shared check IDs are unique and sorted. Each receives its own test, thresholds and pending checks. Two original calls reach Red without verification or freeze. |
| Missing assertion | The mapped behavior includes cancellation. The offline independent negative reply names that missing assertion even with an integration check. The registered executor honors the rejection. This exercises prompt and routing, not a live model's judgment. |
| Missing or stale authority | Seven test_admission variants hold before the first send, including denied I. Missing H stops before authoring. Compiler regeneration checks task and verification mappings. |
| Restore settled review | A private Git probe stopped immediately after the settled negative effect and before the stage receipt. Two fresh processes reconstructed the compiler, workspace, ledger and local services with model and authoring calls forbidden. Transaction recovery and subsequent receipt recovery both returned rework, 8 input and 3 output charged, zero attempts. Frozen tests also reject changed identity and revoked access. |
| Rejected pinned test | Registered Apply retains H, both task references, links, original verdict and zero attempts in dossier and evidence. A second registered probe with a scheduler observed one offline review, empty job trace and no occupied resources. |
| Cycle ceiling | With one allowed cycle the same defect accompanies budget abandonment. No worker worktree or new cycle. |
| Editable and operational paths | A registered ordinary contract on the Superpowers schema rejected three times with two intervening authoring calls, then returned rework. Malformed output and an interrupted reservation stopped operationally without authoring. The latter retained 10 input and 5 output. |

## Quality and scope review

Checked compiler regeneration, feature intersections and allowlisted fields, stable packet digests, model request binding, replay checks and terminal paths. The original projection could have attributed a shared unit's first feature to the wrong author. The new projection intersects actual links. Review refinements recheck the original Judge grant on receipt recovery, reject prior pinned attempts across authors and isolate mutable callback inputs. The legacy prompt shape and existing outbound authority checks remain intact.

All 220 frozen files matched. HEADs and indexes matched across 22 checkouts. Only the four implementation files, operator guide, two new test modules and this change's tasks and verification record differed from entry. Source SHA-256 relative to src/unity_coder follows.

```text
core/contract_compiler.py 2063e0f1891c920d918a2c114f0b27286ce344803cd6334494e844f05e1ac831
core/coding_workers.py 4856195a08663d9afd3382d89b155d30a6bc677549fd8ef9610ee30e8db9ac12
core/local_executor.py 6678f61ce9f091263689c6c535501292b82f6ff86cac3bd951657a9e08f057fa
delegated_apply.py 6aed4714d22bb61e063bd38d772265ae33ef849d8c559b37e398ec0a5702fb86
```


## Integration and acceptance

- `UV_OFFLINE=1 uv run pytest -q --basetemp <fresh-private-child> --tb=short` exited 0 with 1,507 passed in 1,552.32 seconds.
- `uv run langgraph dev --allow-blocking --no-browser --no-reload --port <private-port>` returned HTTP 200 from the local assistants search and listed unity_coder. Stopped the test server.
- `pnpm exec openspec validate bind-test-review-coverage --strict` and `git diff --check` passed.
- Post-suite source and test hashes matched. All 54 private live records matched the entry digest. No subscription call, reservation change, final-review use or parent transaction update.

All seven corrective scenarios are covered offline. Apply is complete. Formal OpenSpec Verify, sync and archive are separate. Keep parent task 4.3 held. The external host still needs binding and an explicit recovery decision covering original evidence, current authority and fresh review allowance.


## OpenSpec Verify

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers 5/5 artifacts and 10/10 tasks. Two added requirements, no modifications, removals or renames. |
| Correctness | 2/2 requirements and all seven scenarios covered by the checks above. |
| Coherence | Compiler admission, scoped disclosure, receipts, existing rework and budget policies agree with the design. |

Reviewed delegated_apply.py:203 and core/contract_compiler.py:236 against core/coding_workers.py:191 and core/local_executor.py:146–201, 367–375, 824–856 and 1212–1262 under src/unity_coder. The positive review advances to Red with live gates pending. Rejection retains the unit, mappings and original verdict before any editable retry. Recovery rechecks the evidence and rights.

Fresh offline pytest run of tests/test_test_review_coverage.py, tests/test_pinned_test_rejection.py and tests/test_framework_resilience.py passed 45 tests in 37.57 seconds. The four source hashes and 220 frozen files match Apply. Full-suite and graph results above are Apply evidence. Strict change validation and git diff --check passed.

No critical issues, warnings, suggestions or skipped corrective checks. Ready for sync and archive. The live parent, its private host and budget decisions remain outside this verification.
