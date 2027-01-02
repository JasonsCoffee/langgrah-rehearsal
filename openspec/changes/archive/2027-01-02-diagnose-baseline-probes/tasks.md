# Tasks

Use the M11 worktree and new private scratch directories. Keep the active qualify-release-candidate change, prior evidence and historical pins intact. This plan covers the diagnostic correction only.

## 1. Establish and freeze the regression boundary

- [x] 1.1 Record HEAD, index, pending bytes and evidence digests privately. Review docs/release-baseline.md and docs/framework-test-execution.md. Confirm the generic response in scripts/release_baseline.py with controlled exceptions and record the original cause as unresolved.
- [x] 1.2 Obtain scoped approval before changing the frozen Study.run setup in tests/test_release_baseline.py or its inventory binding. Preserve prior hashes, all existing IDs, assertions, command limits and negative controls. Stop for planning if the scope changes.
- [x] 1.3 In tests/test_release_probe_diagnostics.py cover capture and check with isolated timeout, failed launch, access error, nonzero exit, undecodable output, Git and policy faults. Assert exact safe reasons, one attempt, unchanged deadlines and no false publication. Include missing optional tools and specific blocker precedence.
- [x] 1.4 In tests/test_release_probe_diagnostics.py cover unique journal paths, input and checkout aliases, existing files, redirects, failed writes, unmatched starts, secret sentinels, no-flag behavior and unchanged pinned readback. Exercise the approved tests/test_release_baseline.py fixture setup in a fresh process, retaining the invocation journal on failure.
- [x] 1.5 Run `uv run --offline --no-sync pytest -q tests/test_release_probe_diagnostics.py`. Record meaningful RED for missing attribution and recording, separate from setup errors. Compare original assertions and IDs, then freeze all cycle test bytes and controls before implementation. Return test defects to planning.

## 2. Implement within the frozen boundary

- [x] 2.1 In scripts/release_baseline.py classify operations at their source, retain existing specific reasons and keep blocked JSON, empty stderr and exit 2. Verify the focused classification tests pass without extending any timeout or retrying.
- [x] 2.2 In scripts/release_baseline.py implement optional exclusive journal creation, paired sanitized observations and fail-closed recording before publication. Repeat the focused command from 1.5 to GREEN. Refactor only within implementation ownership and verify frozen hashes.
- [x] 2.3 Bind approved test changes in scripts/framework_test_inventory.json and update only the corresponding MANIFEST pin in scripts/run_framework_tests.py. Preserve original module ID hashes, cost and scheduling policy. Require intact inventory acceptance and altered-copy rejection.
- [x] 2.4 In docs/release-baseline.md document safe codes, private storage, limitations of delayed Windows pipe closure and incomplete records. Check the documented examples against scripts/release_baseline.py on disposable local fixtures.

## 3. Review and verify

- [x] 3.1 Review scripts/release_baseline.py against all six scenarios in openspec/changes/diagnose-baseline-probes/specs/release-baseline/spec.md. Then review code quality for exception ordering, privacy, path races, journal lifecycle and frozen test integrity. Record both reviews separately.
- [x] 3.2 Run `uv run --offline --no-sync pytest -q tests/test_release_probe_diagnostics.py tests/test_release_baseline.py tests/test_release_identity.py tests/test_release_blockers.py tests/test_framework_test_execution.py tests/test_framework_test_budget.py`. Require complete passes without Unity or external services. Verify the original first-capture and tamper sequence survives.
- [x] 3.3 Exercise scripts/release_baseline.py with a bounded Windows wrapper and a synthetic delayed child in private scratch. Compare successful and timed-out observations with the actual child and parent timing. Confirm redaction, no retry, no leaked process and no claim of reproducing the historical failure.
- [x] 3.4 Run `pnpm exec openspec validate diagnose-baseline-probes --strict`, `pnpm exec openspec validate --all --strict` and `git diff --check`. Record fresh results, test counts, evidence pins, scope limits and preservation checks in openspec/changes/diagnose-baseline-probes/verification.md. Keep qualification and sections 4 and 5 on hold. No automatic commit, push or archive.
