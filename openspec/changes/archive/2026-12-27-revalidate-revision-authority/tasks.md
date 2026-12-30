# Tasks

## 1. Reproduce W1 and freeze the offline tests

- [x] 1.1 Record HEAD, index, tracked and untracked hashes and the read-only live ledger digest in openspec/changes/revalidate-revision-authority/verification.md. Use isolated synthetic state throughout. Reproduce the archived W1 using tests/test_post_review_apply.py and a direct denied grant check after a successful Verify.
- [x] 1.2 Author tests/test_revision_authority.py for authorized reopen after checkbox reconciliation, then revoke on the same accepted pair. Test restart, absent and failing resolvers, stale expiry, foreign project, run, predecessor, evidence, revision and bundle, raised numeric limits, versions one through three and version five. Include the delegated CLI without a trusted source.
- [x] 1.3 Author tests/test_revision_delivery.py using tests/test_delivery_verify.py and tests/test_delivery_archive.py as references. Cover stale preview, reconcile, formal Verify, archive and transfer preflight, valid history inspection, denied access, tampered proof and fresh authority after restart. Assert no new effects, calls, grants or accounting changes on rejection.
- [x] 1.4 Run uv run --frozen pytest -q tests/test_revision_authority.py tests/test_revision_delivery.py. Record meaningful RED caused by stale success or missing enforcement, excluding fixture and signature errors.
- [x] 1.5 Before editing frozen tests/test_post_review_apply.py obtain the owner's explicit approval for only the positive Verify setup to supply the trusted original source. Preserve every assertion. Record the previous and replacement digests, review coverage and freeze all test files and supporting fixtures in openspec/changes/revalidate-revision-authority/verification.md before production edits. Return any test defect to planning.

## 2. Enforce the verified scope

- [x] 2.1 After freeze, implement shared authorization in src/unity_coder/openspec_verify.py using src/unity_coder/core/contract_compiler.py's existing admission and grant checks. Bind the verified run, published bundle and contract to current authority. Check src/unity_coder/delegated_apply.py refuses unbound fourth-cycle CLI requests. Run uv run --frozen pytest -q tests/test_revision_authority.py tests/test_post_review_apply.py and require GREEN.
- [x] 2.2 Thread the source through src/unity_coder/delivery_planning.py including pending and final calls. Close the numeric fallback. Check current permission before new effects through src/unity_coder/delivery_archive.py and src/unity_coder/controlled_delivery.py while keeping historical inspection available. Require uv run --frozen pytest -q tests/test_revision_delivery.py tests/test_delivery_verify.py tests/test_delivery_archive.py tests/test_delivery_transfer.py to pass.
- [x] 2.3 Refactor duplicate checks within the affected verification boundaries only after GREEN. Clarify approved host inputs and resolver-free CLI behavior in docs/boundary-contract.md. Rerun both focused commands and compare frozen hashes.

## 3. Verify the correction

- [x] 3.1 Map every scenario in openspec/changes/revalidate-revision-authority/specs/production-contracts/spec.md and openspec/changes/revalidate-revision-authority/specs/controlled-delivery/spec.md to implementation and evidence. Record conformance and any gaps in openspec/changes/revalidate-revision-authority/verification.md.
- [x] 3.2 Separately review src/unity_coder/openspec_verify.py and src/unity_coder/delivery_planning.py for trusted inputs, restart, adapter isolation, immutable proof, failure handling and preservation of existing gates. Record findings and rerun affected tests after fixes.
- [x] 3.3 Run uv run --frozen pytest -q offline without Unity, confirm unity_coder discovery via uv run --frozen langgraph dev --allow-blocking and run pnpm exec openspec validate revalidate-revision-authority --strict. Record commands, exit status, hashes, preservation checks and remaining limits in openspec/changes/revalidate-revision-authority/verification.md. Keep the live ledger unchanged and parent M10 task 4.6 open.
