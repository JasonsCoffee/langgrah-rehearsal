# Tasks

Use the existing M11 worktree. Keep all temporary repositories, receipts and logs outside the checkout. Use an unused short private temporary root for each test invocation.

## 1. Reproduce and freeze

- [x] 1.1 Read openspec/changes/archive/2026-12-30-establish-release-baseline/verification.md W1. Snapshot existing worktrees and pending file hashes. Retain a private copy of scripts/release_baseline.py and verify tests/test_release_baseline.py and tests/test_release_identity.py against the archived freeze.
- [x] 1.2 In tests/test_release_blockers.py exercise independent main, default and symbolic HEAD faults, missing or divergent refs, shared roles, duplicate rows, reordered multiple failures, malformed observations and second-pass drift using the disposable Study fixture. Assert exit 2, the expected safe role or stage and no publication.
- [x] 1.3 In tests/test_release_blockers.py cover two distinct unavailable registrations, missing custody, inspection failure, concurrent changes and altered checkout state on fresh-process readback. Assert exact IDs, deterministic selection, safe fallback for invalid pins and no path, owner, URL, credential or stderr leakage. Check unchanged records and Git state.
- [x] 1.4 Run `uv run --frozen --offline pytest -q tests/test_release_blockers.py --tb=short`. Observe RED for missing attribution on both W1 reproductions. Record failing reasons, expected identities and SHA-256 hashes of all three release test modules and any added fixtures in openspec/changes/identify-baseline-blockers/verification.md. Freeze before implementation. Return test or scope defects to planning.

## 2. Correct diagnostics

- [x] 2.1 In scripts/release_baseline.py update observe and lineage to identify approved roles, retaining exact comparisons and generic denial for unassignable failures. Run `uv run --frozen --offline pytest -q tests/test_release_blockers.py -k ref` and confirm the ref cases pass.
- [x] 2.2 In scripts/release_baseline.py carry safe checkout IDs through registered, custody and execute, including independent readback. Run `uv run --frozen --offline pytest -q tests/test_release_blockers.py -k checkout` and confirm the custody cases pass.
- [x] 2.3 Repeat 1.4 to GREEN. Refactor only within scripts/release_baseline.py, then compare capture and check against the retained script on an unchanged disposable checkout. Confirm earlier valid manifests reopen, no eligibility change and no mutation on failures.
- [x] 2.4 Update docs/release-baseline.md with safe role and identifier mapping, exact-string compatibility, deterministic priority, fallback and operator remedies. Compare examples with actual redacted output from tests/test_release_blockers.py.

## 3. Verify the correction

- [x] 3.1 Review scripts/release_baseline.py and docs/release-baseline.md against both modified requirements and all eight scenarios in openspec/changes/identify-baseline-blockers/specs/release-baseline/spec.md. Map each scenario to evidence and resolve compliance findings before quality review.
- [x] 3.2 Review scripts/release_baseline.py for raw-input disclosure, identifier spoofing, ambiguous records, ordering, unchanged comparisons and side effects. Confirm the frozen tests and unrelated pending files still match their recorded hashes.
- [x] 3.3 Run `uv run --frozen --offline pytest -q tests/test_release_blockers.py tests/test_release_baseline.py tests/test_release_identity.py tests/test_framework_baseline.py tests/test_framework_compatibility.py --tb=short` without Unity or network. Confirm all pass. Run `pnpm exec openspec validate identify-baseline-blockers --strict`, `pnpm exec openspec validate --all --strict` and `git diff --check`. Inspect untracked paths separately.
- [x] 3.4 Record exact commands, outcomes, RED and GREEN examples, freeze checks, review findings, preservation results and remaining limits in openspec/changes/identify-baseline-blockers/verification.md. Distinguish the W1 tooling correction from a fresh live baseline or milestone qualification.

## Workflow follow-up

- Request separate Verify, sync and archive after Apply. Keep the previous W1 report intact.
