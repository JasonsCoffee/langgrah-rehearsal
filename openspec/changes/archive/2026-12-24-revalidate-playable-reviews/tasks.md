# Tasks

## 1. Reproduce both warnings and freeze tests

- [x] 1.1 Snapshot pending work, HEAD and index. Record the M09 baseline in openspec/changes/revalidate-playable-reviews/verification.md. Run uv sync --frozen and uv run pytest -q -k playable. Confirm the existing tests pass before adding cases.
- [x] 1.2 Author tests/test_playable_readiness.py against the host and decision book. Cover both vote types, identical scope with lost checks or recommendation, revoked authority, unavailable final observation, replay, stable approvals and completion after restart. Verify collection with uv run pytest --collect-only -q tests/test_playable_readiness.py.
- [x] 1.3 Author tests/test_playable_archive.py using temporary synthetic roots and process doubles. Cover authorized historical reads, reconnect, missing active route, wrong or ambiguous pins, traversal, links, missing evidence, revoked media, active credentials and forged effects. Verify collection with uv run pytest --collect-only -q tests/test_playable_archive.py.
- [x] 1.4 Run uv run pytest -q tests/test_playable_readiness.py tests/test_playable_archive.py. Record meaningful RED evidence in openspec/changes/revalidate-playable-reviews/verification.md for the stale write and failure to reopen the moved delta with intact originals. Distinguish import failures from behavioral failures.
- [x] 1.5 Freeze conftest.py and all tests/ files including untracked cases by relative path and SHA-256 in openspec/changes/revalidate-playable-reviews/test-freeze.json. Recompute and match before implementation. Exclude frozen tests from implementation ownership. Return test defects to planning.

## 2. Guard current approvals and completion

- [x] 2.1 After freeze, update src/unity_coder/core/playable_review.py and src/unity_coder/playable_review.py to bind current eligibility and authority to guarded publication. Run uv run pytest -q tests/test_playable_readiness.py and verify withdrawal at the last guarded observation leaves history byte-identical.
- [x] 2.2 Check completion, replay and client presentation in src/unity_coder/playable_review.py and scripts/verify_playable_review.py. Run uv run pytest -q tests/test_playable_readiness.py tests/test_playable_decisions.py. Require GREEN for restart while unready, legitimate separate approvals, permitted nonapproval choices and unchanged delivery denial.
- [x] 2.3 Document stale approval recovery in docs/playable-review.md. Compare the documented pending states to the stable, revoked and reopened observations from tests/test_playable_readiness.py.

## 3. Restore inspection after archival

- [x] 3.1 Add explicit pinned archive selection to scripts/verify_playable_review.py. Verify uv run python scripts/verify_playable_review.py --help and run uv run pytest -q tests/test_playable_archive.py. Check correct original selection and refusal of unsafe sources without active fallback.
- [x] 3.2 Restrict archived operations in src/unity_coder/playable_review.py and the study host before effects. Run uv run pytest -q tests/test_playable_archive.py tests/test_playable_workspace.py tests/test_playable_launch.py. Require GREEN including denial of active replays, zero process starts and unchanged durable bytes.
- [x] 3.3 Label archived inspection and suppress effects in src/unity_coder/review_workspace/review.js and src/unity_coder/review_workspace/index.html. Run node --check src/unity_coder/review_workspace/review.js. Document the verified command, pins, restart, revocation and rollback in docs/playable-review.md.
- [x] 3.4 Use the documented archive mode on openspec/changes/archive/2026-12-24-review-playable-candidates and the original authorized private evidence. Compare browser and uv run python -m unity_coder.cli review inspect before and after restart. Check 144 originals, evidence 1075bac0, three historical records, native playback and zero new effects. Record any unavailable checks in openspec/changes/revalidate-playable-reviews/verification.md. Do not edit originals or issue new votes.

## 4. Integrate and verify

- [x] 4.1 Review each scenario in openspec/changes/revalidate-playable-reviews/specs/playable-review/spec.md against implementation and evidence. Then review code quality, lock ordering, path confinement and portability. Record both reviews in openspec/changes/revalidate-playable-reviews/verification.md. Refactor within ownership and rerun uv run pytest -q -k playable to GREEN.
- [x] 4.2 Compare the complete frozen file set against openspec/changes/revalidate-playable-reviews/test-freeze.json. Run uv run pytest -q offline and uv run langgraph dev --allow-blocking. Confirm unity_coder discovery and stop only the test listener. Record exits and limitations in openspec/changes/revalidate-playable-reviews/verification.md.
- [x] 4.3 Run pnpm exec openspec validate revalidate-playable-reviews --strict and git diff --check. Compare pending hashes and index to the initial snapshot. Record fresh W1, W2, DEV-004, DEV-005 and E5 results separately in openspec/changes/revalidate-playable-reviews/verification.md.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately. Keep M09 open for verify-controlled-delivery.
