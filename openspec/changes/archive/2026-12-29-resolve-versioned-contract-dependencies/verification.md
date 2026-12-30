# Verification

Baseline a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. Private inventory includes index entries and SHA-256 of tracked and untracked working files. Offline Python 3.12, frozen environment, disposable fixtures, no Unity, model calls or live state changes.

## RED and freeze

Windows temporary directory initialization stalled in conftest.py before collection. Stopped both collection processes. All subsequent pytest commands use UV_OFFLINE=1, UV_FROZEN=1 and PYTEST_ADDOPTS="--tb=short --basetemp=<fresh-short-private-directory>".
- uv run pytest --collect-only -q tests/test_contract_snapshots.py exited 0, eight collected.
- uv run pytest -q tests/test_snapshot_delivery.py tests/test_contract_snapshots.py -s exited 1, 12 failures in 58.00 s. The four distinct specs reproduced Artifact hash mismatch against the latest root. All tests reached the missing immutable publication store assertion. No fixture or collection errors.

- tests/test_snapshot_delivery.py 2F7ABDD8F750DCA813B2B56BCC7071CA8DF25BCA48E655C8272D092D9EDDA276
- tests/test_contract_snapshots.py 09C46025CFEE92CC9EF73B67E65F428CC544E939102B614DD31A3C322BF2E04E

## GREEN and scenario review

Inline self-review against both capability deltas. Commands below used the same offline protocol.
- uv run pytest -q tests/test_contract_snapshots.py exited 1 after store implementation. Six invalid imports were denied. Interruption and competing publication still required compiler integration.
- uv run pytest -q tests/test_contract_snapshots.py tests/test_contract_compiler.py exited 0 with 26 passed after wiring publication.
- uv run pytest -q tests/test_snapshot_delivery.py tests/test_delivery_verify.py tests/test_revision_delivery.py exited 0 with 9 passed.
- uv run pytest -q tests/test_snapshot_delivery.py tests/test_delivery_archive.py tests/test_delivery_transfer.py exited 0 with 8 passed.
- uv run pytest -q tests/test_snapshot_delivery.py tests/test_contract_snapshots.py exited 0 with 12 passed after path and project checks.

| Scenario | Observed evidence |
| --- | --- |
| Repeated filenames and restored four-cycle history | test_original_versions recovered distinct spec bytes, changed profiles and one shared environment object. It resolved all cycles after original profile edits and rejected a foreign lineage and default limit. |
| Interrupted and competing publication | test_publication_restart_and_conflict blocked admission after interruption, accepted identical retry and preserved history on conflict. test_competing_writers accepted exactly one conflicting writer. |
| Untrusted recovery | test_import_rejects_invalid_source rejected foreign tip, altered bytes, traversal, alias, hard link and absent permission. |
| Reopened approval | test_four_cycle_acceptance checked two decisions, Judge identity, exact parent and completion, equal preview, reconciliation and Verify proof with a reopened store. Missing and revoked grants failed. |
| Evidence changes and legacy compatibility | test_pre_effect_and_legacy repeated legacy preview, distinguished enrollment and denied changed and missing inputs before checkbox edits. Existing delivery suites exercised legacy proof replay. |
| Archived recovery and transfer | test_archive_and_transfer reopened retained history after active path and live object removal, denied transfer and rejected altered retained bytes. Existing transfer tests cover authorized local recovery. |

Synthetic coverage only. The approved live completion remains outside this correction.

## Code quality review

Inline self-review after scenario review. Storage and dependency validation remain stack independent. Existing adapter normalization governs identity. Trusted host configuration supplies access and lineage. No worker-selected paths or new dependencies. Private writer guards serialize conflicting claims, exact retries preserve bytes and proof inventories retain versioned keys. Recovery after a partial multi-cycle import requires the requested tip and every predecessor. Enrolled hosts must keep their protected bindings and configuration outside untrusted roots.

Resolved during Apply and rechecked in the 12-test run above: validate store and guard paths before locking, reject malformed references, bind the current fourth-cycle project and preserve the original non-enrolled publication checks. Archive reads check retained manifests and transfer reopens current evidence. The additional checks preserve the disjoint authority for inspection and execution. Corrected two documentation line endings. git diff --check exited 0.

Additional offline probe using two separate Python processes, each invoked with the frozen interpreter and -B - (exit 0 both). Publish via production_fixture.compiler, make and approve with test_post_review_cycles.grant on the fourth version. Change both final profiles. Reopen with Snapshots.resolve from the second process. Both returned c9cb6446, with four distinct specifications and 24 inventory entries. Replacing the second manifest object with the third in this disposable store blocked reopening at v2. No live input was used.

## Final verification

- Initial uv run pytest -q exited 1 with 1569 passed and 36 failures. Windows backslashes in PYTEST_ADDOPTS produced a nested base inside the checkout. 32 paths failed and four isolation checks refused private output there. Moved only the generated session directories outside the checkout. The explicit short-path focused rerun passed 19 checks. The first full retry was interrupted at 40% and supplied no verdict.
- uv run pytest -q --basetemp <fresh-short-private-directory> --tb=short with UV_FROZEN=1 and UV_OFFLINE=1, explicit command-line path, exited 0 with 1605 passed in 2008.56 seconds. No Unity or live provider calls.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --port 58761 compiled the graph. POST /assistants/search returned HTTP 200 listing unity_coder. Discovery probe exited 0 after stopping its own temporary server.
- pnpm exec openspec validate resolve-versioned-contract-dependencies --strict and git diff --check exited 0. Both frozen test hashes matched the RED inventory.
- HEAD and index matched the baseline. The pre-interruption comparison showed only the planned source, test, guide, task and verification paths changed. A fresh 1083-file comparison after the interrupted run matched exactly before the final evidence and checkbox updates. Live ledger c8bd4d40 remained unchanged.

All corrective Apply criteria met offline. This record does not authorize live import, target reconciliation, sync, archive or transfer. Parent task 4.6 remains open and requires renewed live authority before further execution.

## OpenSpec Verify 2026-12-29

All 14 tasks and five planning artifacts complete. All three additions and eight scenarios reviewed against the scenario table above, current implementation and frozen tests. The compiler and contract_snapshots cover publication and import. delivery_planning resolves cycle-specific records. delivery_archive checks retained manifests and controlled_delivery checks current authority. These use existing adapter paths, storage guards and blocking checks. The public runtime layout remains unchanged.

Fresh uv run pytest -q tests/test_contract_snapshots.py tests/test_snapshot_delivery.py --basetemp <fresh-short-directory> --tb=short exited 0 with 12 passed in 79.09 seconds. Both frozen hashes matched. Strict change validation passed. No critical findings, warnings or suggestions. This review covers the framework correction only.
