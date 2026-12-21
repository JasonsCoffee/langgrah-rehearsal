# Tasks

## 1. Protect the starting state

- [x] 1.1 Before any source edit, follow docs/implementation-roadmap.md M01. Run git worktree list --porcelain, git branch -avv and git --no-optional-locks status --porcelain=v1 -uall per worktree. Record private ref, index, raw byte and ownership manifests with recoverable copies. Block on drift or missing owners.
- [x] 1.2 Compare git log --left-right --cherry-mark across each base and tip. Account privately for every delta including src/unity_coder/core/compact_edits.py, tests/test_compact_edits.py, docs/decisions.md and unrelated files. Verify one disposition per item and choose an isolated development checkout.

## 2. Freeze the recovery contract

- [x] 2.1 In tests/test_framework_baseline.py author offline temporary Git fixtures for mixed staging, deletion, empty and binary files, untracked paths, unsafe links, duplicate patches, missing owners, drift, private receipts and target assets. Assert exact restoration and zero changes to originals.
- [x] 2.2 Run uv run pytest -q tests/test_framework_baseline.py and record a meaningful missing-behavior RED in openspec/changes/preserve-framework-baseline/verification.md. Freeze every cycle test by digest before implementation. Return invalid tests to planning.

## 3. Rehearse reconstruction

- [x] 3.1 Implement read-only capture and source mapping in scripts/framework_baseline.py. Check captured layers against the independent inventory and require explicit dispositions for unique patches and pending policy.
- [x] 3.2 Implement isolated restore and comparison in scripts/framework_baseline.py. Run uv run pytest -q tests/test_framework_baseline.py to GREEN, refactor within tool ownership and rerun with unchanged test hashes.
- [x] 3.3 Use scripts/framework_baseline.py to recover the pending framework layers on private copies and reproduce the clean reference twice. Compare manifests, rollback points and original states. Block unexplained differences. Hand off the reviewed map without integrating optimizations.

## 4. Review and verify

- [x] 4.1 Review openspec/changes/preserve-framework-baseline/specs/framework-source-preservation/spec.md scenario by scenario against results. Record ARC-003, G1, G2 and G4 evidence and remaining gates in openspec/changes/preserve-framework-baseline/verification.md.
- [x] 4.2 Review scripts/framework_baseline.py for path safety, privacy, maintainability and failure isolation after spec compliance. Resolve findings and recheck frozen hashes.
- [x] 4.3 From the isolated checkout run uv sync --frozen from cached pins, uv run pytest -q offline without Unity, uv run langgraph dev --allow-blocking until unity_coder is listed and pnpm exec openspec validate preserve-framework-baseline --strict. Record commands, statuses, findings, redacted reference and rollback evidence in openspec/changes/preserve-framework-baseline/verification.md. Leave G3 and full M01 acceptance pending.
