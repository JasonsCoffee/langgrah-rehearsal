# Tasks

Paths are repository-relative. The evidence file is `openspec/changes/establish-release-baseline/verification.md`. Use fresh external paths for private inputs and outputs. Keep the real observation window free of task edits. Record results immediately after the comparison.

## 1. Establish the reference and freeze tests

- [x] 1.1 Recheck docs/post-m10-readiness-audit.md and QUICKSTART.md against `git rev-parse HEAD HEAD^ HEAD^^` and `git diff --name-status HEAD^ HEAD`. Expect bc44c7a, 334460f, a24b993 and only the audit addition. Preserve a private inventory before editing.
- [x] 1.2 Run `uv run --frozen --offline pytest -q tests/test_framework_baseline.py tests/test_framework_compatibility.py`. Record the passing reference, input pins and existing exclusions in openspec/changes/establish-release-baseline/verification.md.
- [x] 1.3 Author tests/test_release_baseline.py with disposable bare remotes, differing default and main tips, ancestry and unique deltas, stale or missing observations, detached and dirty siblings, unknown owners, omitted checkouts and concurrent drift. Assert zero source, ref or index mutations.
- [x] 1.4 Add tests/test_release_identity.py covering complete tree membership, raw bytes, lock and mode drift, private leaks, substituted parent, incorrect evidence, unchanged measured inputs across commits and different checkout locations. Use synthetic pins independent of the implementation.
- [x] 1.5 Add subprocess cases in tests/test_release_baseline.py for fresh readback, self-consistent substitution, unknown versions, redirected or interrupted output, stale observations, preserved prior records, redaction and denied effects. Map all ten scenarios in openspec/changes/establish-release-baseline/specs/release-baseline/spec.md to tests.
- [x] 1.6 Run `uv run --frozen --offline pytest -q tests/test_release_baseline.py tests/test_release_identity.py`. Confirm collection and observe the expected missing baseline behavior on the positive path. Record RED diagnostics and SHA-256 hashes for both files and all cycle fixtures in openspec/changes/establish-release-baseline/verification.md. Freeze before implementation. Return fixture or contract defects to planning.

## 2. Implement only after freeze

- [x] 2.1 In scripts/release_baseline.py implement read-only ref observation and ancestry checks against explicit trusted inputs. Run `uv run --frozen --offline pytest -q tests/test_release_baseline.py -k refs`. Require matching tips to pass and drift to block.
- [x] 2.2 In scripts/release_baseline.py implement per-checkout custody, layer identity and consistency checks without collecting pending payloads. Run `uv run --frozen --offline pytest -q tests/test_release_baseline.py -k custody`. Require complete ownership and no mutations.
- [x] 2.3 In scripts/release_baseline.py bind tree entries, exclusions, environment, locks, rollback and evidence references. Compare the original measurement and subsequent revisions independently. Run `uv run --frozen --offline pytest -q tests/test_release_identity.py` to GREEN.
- [x] 2.4 In scripts/release_baseline.py finish capture and check commands, atomic external recording, strict independent readback and safe diagnostics. Repeat 1.6 to GREEN. Refactor within that script only and repeat both suites with unchanged frozen hashes.
- [x] 2.5 Document private inputs, trusted pins, failure remedies, read-only version support and rollback limits in docs/release-baseline.md. Check `uv run --frozen --offline python scripts/release_baseline.py --help` and reproduce the documented capture and fresh-process check on a disposable repository.

## 3. Review and collect evidence

- [x] 3.1 Review scripts/release_baseline.py and docs/release-baseline.md against openspec/changes/establish-release-baseline/specs/release-baseline/spec.md. Record outcomes for five requirements, ten scenarios and audit F1–F2 before quality review.
- [x] 3.2 Review scripts/release_baseline.py for read-only Git behavior, unsafe paths, secret exposure, races, deterministic encoding and failure isolation. Confirm scripts/framework_baseline.py and scripts/production_rehearsal.py remain unchanged. Recheck frozen hashes.
- [x] 3.3 Run `uv run --frozen --offline pytest -q` and `uv run --frozen --offline langgraph dev --allow-blocking --no-browser --no-reload`. Confirm the suite passes and langgraph.json exposes unity_coder through local discovery. Stop only the test server.
- [x] 3.4 Follow docs/release-baseline.md against the fixed handoff with current read-only origin observations and operator custody declarations. Run scripts/release_baseline.py capture then check from a fresh process with independent pins. Verify exact evidence relationships and unchanged worktrees. Leave incomplete if authority, ownership or provenance is unresolved.
- [x] 3.5 Record redacted results and remaining limits in openspec/changes/establish-release-baseline/verification.md. Distinguish M11.1 coverage of ARC-001, ARC-003, ARC-004 and G1–G4 from preserved I1–I3 and J1 references. Run `pnpm exec openspec validate establish-release-baseline --strict`, `pnpm exec openspec validate --all --strict` and `git diff --check`. Confirm only planned files differ.

## Workflow follow-up

- Request separate OpenSpec Verify, sync and archive after Apply. Preserve the original baseline and leave qualification and promotion pending.
