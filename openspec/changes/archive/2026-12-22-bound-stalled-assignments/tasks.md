# Tasks

## 1. Reproduce and freeze

- [x] 1.1 In the M05 worktree record `git status --short` and hashes of existing pending files. Check the archived compile-production-contracts Verify warning against docs/engineering-requirements.md D4. Preserve all prior edits.
- [x] 1.2 Add tests/test_stalled_assignments.py using tests/production_fixture.py. Compare B with two stalled labels x/x and x/y on the same candidate, each attempt charging 12 input and 8 output. Require no-progress, a usable split, unchanged candidate and policy, usage (24, 16) and no dispatch.
- [x] 1.3 In that file cover three mixed unsuccessful attempts, below-bound and changed-candidate controls, truncation across candidates and full-history accounting beyond the window. Publish an approved synthetic bundle before injecting B’s stalled history. Verify rejection before a worker invocation for B using a recording handler and an eligible positive control.
- [x] 1.4 Run `uv run pytest -q tests/test_stalled_assignments.py`. Record RED from varying diagnostics permitting dispatch at both boundaries. Resolve setup errors before freezing. Hash all cycle tests, helpers and fixtures under tests/ and freeze before implementation.

## 2. Correct and review

- [x] 2.1 After freeze change only src/unity_coder/core/assignment_sizing.py. Compare candidate identity independently of failure text for the full unsuccessful window. Keep the separate truncation guard, other limits, cumulative usage and split behavior.
- [x] 2.2 Run `uv run pytest -q tests/test_stalled_assignments.py tests/test_assignment_sizing.py` to GREEN. Refactor only within that production file if needed and repeat. Return test or contract defects to planning.
- [x] 2.3 Review all five delta scenarios against assessment and src/unity_coder/core/contract_compiler.py preflight and dispatch, then review code quality, window boundaries, authority and test isolation. Confirm frozen hashes.

## 3. Verify offline

- [x] 3.1 Run `uv run pytest -q` offline without Unity and confirm no regressions or collection warnings. Run `uv run langgraph dev --allow-blocking` and confirm unity_coder discovery. Stop only the verification listener.
- [x] 3.2 Run `pnpm exec openspec validate bound-stalled-assignments --strict` and `git diff --check`. Confirm prior pending work is intact and frozen hashes still match.
- [x] 3.3 Record fresh results in openspec/changes/bound-stalled-assignments/verification.md. Compare worker counts and total repair usage under section J for both histories, document split and unchanged limits, and report M05 PLN-003 and D4 status with remaining limitations. Leave formal closure to Verify.
