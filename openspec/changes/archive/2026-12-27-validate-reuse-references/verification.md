# Downstream reference verification

## Baseline

HEAD a24b9937db4e4bc7a541727f673dc7cf7f6b52ab, SHA-256 of git ls-files -s bfeb7787eeb6c5521bf9892642afb78e9e35e2ff3b2aebd369c8f7058423c139. Captured all 121 modified and untracked paths with content hashes before editing. Tracked clean content is identified by HEAD and index. Existing production_successors.py 2c6a07c3fd0ff346a142c5a67a531da975e402642d805a867dc3d718159a096d, production-contracts.md 0dfd21badf9958985fc63eb1bd12123649f3f1b3985b9cafb7bae54bbc0d7faa. Limit changes to these two files, tests/test_reuse_references.py and this change's tasks and evidence. Parent 4.6 stays open. Shared ledger SHA-256 5cafda660e42ef73b0ce9c6e75135fb088ad2e9f97a21ab4d7b5a805ac32cc01.

## RED and freeze

The default Windows pytest temporary directory denied access and the stalled initial process was stopped. A first alternate path lost Windows separators during option parsing (eight setup errors). Neither is behavioral evidence. Subsequent pytest runs use UV_OFFLINE=1, PYTHONUTF8=1, LANGSMITH_TRACING=false, a unique short TMP and TEMP and PYTEST_ADDOPTS="--basetemp=<private>/t -o cache_dir=<private>/cache" with forward slashes.

uv run pytest -q tests/test_reuse_references.py --tb=short exited 1 with six failures and two passes. All three real changed reference combinations reached _producer_change and raised Unattributed successor difference at the unsuffixed allowlist. Unchanged references passed. Malformed input escaped structural checking, a mismatched runtime pin reached approval and stale authorization failed at the earlier wrong gate.

Frozen before production edits. tests/test_reuse_references.py SHA-256 f81bef1fdcff6552c585e31bd1bcb5c9d416de0f92d4b3f12573fd592ca49133. All 230 files from git ls-files -co --exclude-standard -- tests, sorted unique paths mapped to SHA-256 and encoded with Python json.dumps(sort_keys=True), hash a6d1d6d9d51d59ff5e99bb9496875f5ad73e40489e2e4266a6280beb40c0c812. Includes imported helpers and fixture data.

## Implementation

uv run pytest -q tests/test_reuse_references.py --tb=short exited 0 with eight passes in 10.02 seconds. Canonical paths and digest syntax are checked on both plans. Both raw contracts must agree before independent authorization.

uv run pytest -q tests/test_reuse_references.py tests/test_post_review_consumer.py tests/test_post_review_apply.py tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py tests/test_revision_authority.py exited 0 with 47 passes in 300.24 seconds. All 230 frozen hashes matched. No further refactoring was needed.

## Specification compliance (inline self-review)

1. Approved updates met. test_approved compiled and published separate snapshots for neither, each and both pins, checked the exact reuse record, and observed verify for G and recheck for H. No automatic pass. Read-only replay of the original structural comparison for private draft 1d843137 also passed with both sets of file and contract pins checked. This is not live admission.
2. Invalid references met. test_reference_shape_and_obligations exercised both sides for malformed keys, paths, digests, extra fields and environment changes. test_contract_disagrees_with_plan stopped before authorization. test_drift_and_stale_attribution refused altered content at admission.
3. Exact attribution met. The stale resolver saw the current bundle and refused it. Changed consumer task failed the structural check. Prior evidence, independent host authorization and full-suite requirements still apply.
4. Existing boundaries met. test_ordinary_and_upstream and the dependency and post-review regression suites retained normal classification, upstream refusal and fresh checks. No changes to runtime grants.

## Code quality (inline self-review after compliance)

Reviewed production_successors.py and tests/test_reuse_references.py. Both reference sets must match the compiler exactly. Only downstream reuse reaches the new checks. No case folding, path rewriting, changed output rights or bypass of authorization. The stale-approval test checks the exact callback and the inconsistent contract test fails if it reaches approval. Content and semantic trust remain with compiler admission and authenticated host evidence. The path map mirrors the compiler format and the real compilation cases guard against drift. No blocking finding. In-memory reversal of only this change reproduced both pre-existing file hashes.

Graph discovery exited 0 with PYTHONUTF8=1 and LANGGRAPH_CLI_NO_ANALYTICS=1 using a private copy of src and langgraph.json. Ran uv run --project <worktree> --frozen langgraph dev --allow-blocking --no-browser --no-reload --port 58431. POST /assistants/search returned HTTP 200 with unity_coder. Stopped the isolated process tree.

## Final Apply evidence

uv run pytest -q offline exited 0 with 1593 passed in 1996.17 seconds. No Unity or provider calls. pnpm exec openspec validate validate-reuse-references --strict and git diff --check both exited 0. Graph discovery passed as recorded above.

All four scenarios met. Recomputed the same 230-file freeze digest and original shared ledger hash after the suite. HEAD, index and all earlier changes outside the five scoped files match the snapshot. The two pre-edited files passed the in-memory reversal check. Only task checkboxes changed in the original proposal. No commit, push, live enrollment or consumption. No acceptance transferred. The original structural blocker is resolved. Task 4.6 still needs current authority, independent reviews, delegated execution, live evidence, separate votes and target Verify. This Apply does not close M10.

## OpenSpec Verify — 2026-12-27

Completeness passed. All five planning artifacts and 11 tasks are complete. The production-contracts delta adds one requirement with four scenarios. No modifications, renames or removals.

Correctness passed. Fresh offline uv run pytest -q tests/test_reuse_references.py tests/test_post_review_consumer.py --tb=short exited 0 with 10 passes in 11.17 seconds using isolated temporary paths. All 230 frozen files match. The original draft 1d843137 passed a read-only structural replay with both contract and file pins checked. Apply provides the full offline suite and graph discovery evidence.

Coherence passed. production_successors.py lines 69–110 enforce canonical plan references and the unchanged environment. Lines 185–214 compare both contracts, retain evidence checks and require exact authorization. Lines 127–130 and 270 preserve the upstream path and pending verification. The four scenario mappings above hold on fresh review. Admission retains file checks and the trusted host retains semantic attribution.

No critical issues, warnings or suggestions. Strict validation passed. Ready to sync and archive this correction only. No live dispatch or grant change. The parent rehearsal remains open at task 4.6.
