# Tasks

## 1. Reproduce and freeze before implementation

- [x] 1.1 Record HEAD, index, tracked and untracked file hashes in a private inventory. Record the baseline and offline protocol in openspec/changes/resolve-versioned-contract-dependencies/verification.md. Preserve unrelated changes and all live records.
- [x] 1.2 Author tests/test_contract_snapshots.py for exact publication and import, shared bytes, unchanged runtime layout, competing writers, interruption and replay, wrong lineage, path aliases, escaping links and changed dependencies. Confirm collection with uv run pytest --collect-only -q tests/test_contract_snapshots.py.
- [x] 1.3 Author tests/test_snapshot_delivery.py using tests/test_revision_delivery.py as a reference. Reproduce four same-path specs, shared early profiles and two updated final profiles. Require original hashes, both votes, independent review, exact completion, explicit fourth-cycle grant and stable proof after restart. Cover revoked authority, missing or swapped records, pre-effect changes, archive recovery, transfer denial and unchanged legacy proofs.
- [x] 1.4 Run uv run pytest -q tests/test_snapshot_delivery.py tests/test_contract_snapshots.py offline. Record the observed flat-root spec mismatch and meaningful missing behavior failures in openspec/changes/resolve-versioned-contract-dependencies/verification.md. Exclude setup or import errors as RED evidence.
- [x] 1.5 Freeze every cycle test and fixture by hash before implementation. List paths and hashes in openspec/changes/resolve-versioned-contract-dependencies/verification.md. Return fixture or contract defects to planning.

## 2. Preserve publication inputs

- [x] 2.1 Implement canonical manifests, immutable blobs, path confinement and guarded enrollment in src/unity_coder/core/contract_snapshots.py. Run uv run pytest -q tests/test_contract_snapshots.py for storage and conflict cases.
- [x] 2.2 Integrate guarded publication and matching-intent recovery in src/unity_coder/core/contract_compiler.py. Add authorized historical import to src/unity_coder/core/contract_snapshots.py. Require a complete validated chain before eligibility and no dispatch, budget or approval writes. Obtain GREEN with uv run pytest -q tests/test_contract_snapshots.py tests/test_contract_compiler.py.
- [x] 2.3 Document enrollment, import, retry and rollback in docs/production-contracts.md. Check examples against tests/test_contract_snapshots.py and preserve runtime names.

## 3. Verify and retain versioned evidence

- [x] 3.1 Integrate trusted cycle resolution and version-qualified proof inputs in src/unity_coder/delivery_planning.py using existing checks in src/unity_coder/core/contracts.py and src/unity_coder/openspec_verify.py. Run uv run pytest -q tests/test_snapshot_delivery.py tests/test_delivery_verify.py tests/test_revision_delivery.py and confirm four-cycle preview, reconciliation and Verify.
- [x] 3.2 Check and adapt retained inventory validation in src/unity_coder/delivery_archive.py and src/unity_coder/controlled_delivery.py. Reopen after removal of the synthetic active path and reject stale evidence before effects. Obtain GREEN with uv run pytest -q tests/test_snapshot_delivery.py tests/test_delivery_archive.py tests/test_delivery_transfer.py.
- [x] 3.3 Document trusted host setup, format selection, diagnostics and historical access in docs/controlled-delivery.md. Verify the documented workflow against tests/test_snapshot_delivery.py. Refactor only within owned files and rerun both new suites without changing frozen inputs.

## 4. Integrate and assess

- [x] 4.1 Review compliance against openspec/changes/resolve-versioned-contract-dependencies/specs/production-contracts/spec.md and openspec/changes/resolve-versioned-contract-dependencies/specs/controlled-delivery/spec.md. Map every scenario to observed results in openspec/changes/resolve-versioned-contract-dependencies/verification.md.
- [x] 4.2 Review code quality, adapter boundaries, race handling, disclosure limits and compatibility against openspec/changes/resolve-versioned-contract-dependencies/design.md. Record findings, resolutions and affected reruns in openspec/changes/resolve-versioned-contract-dependencies/verification.md.
- [x] 4.3 Run uv run pytest -q offline without Unity, uv run langgraph dev --allow-blocking until unity_coder is compiled and listed, and pnpm exec openspec validate resolve-versioned-contract-dependencies --strict. Record fresh results, frozen hashes and worktree preservation in openspec/changes/resolve-versioned-contract-dependencies/verification.md.

## Workflow follow-up

- Verify this corrective change separately. Resume the live M10 task only under current authority with original approvals and accounting intact.
