# Tasks

## 1. Check prerequisites and freeze the tests

- [x] 1.1 Require verified preserve-framework-baseline evidence. Use scripts/framework_baseline.py to compare original manifests, approved source mapping and rollback identities. Stop on missing proof or drift before any integration.
- [x] 1.2 Inventory persisted artifacts and readers under src/unity_coder/ against docs/engineering-requirements.md I1–I3. Map each format to real revision evidence or an explicit gap in docs/storage-compatibility.md.
- [x] 1.3 Author tests/fixtures/framework_compatibility/manifest.json with the unoptimized commit, synthetic feature, starting bytes, tests, settings, tokenizer, cache, budgets and expected results for all five J1 cases. Include old, current, future, truncated and archived synthetic records with expected ledger and evidence identities.
- [x] 1.4 Author tests/test_framework_compatibility.py for the five replays, audio case policies, core isolation, all H1 faults, read and resume gates, migration interruption and repetition, history and changed candidate or provider. Assert no external requests or unauthorized writes.
- [x] 1.5 Run uv run pytest -q tests/test_framework_compatibility.py. Record meaningful missing-behavior RED and freeze all tests and fixture hashes in openspec/changes/verify-framework-compatibility/verification.md before implementation. Return defective tests to planning.

## 2. Measure before integrating

- [x] 2.1 Implement minimal deterministic replay and isolation checks in scripts/framework_compatibility.py. Run uv run pytest -q tests/test_framework_compatibility.py -k replay and require the replay subset to pass.
- [x] 2.2 Use scripts/framework_compatibility.py on the untouched reference for clean, diagnostic repair, oversized, interrupted and visual revision inputs. Verify pinned imports. Preserve separate simulated usage, actual receipts and missing evidence before considering any optimization.
- [x] 2.3 Implement copy-only compatibility checks in scripts/framework_compatibility.py. Interrupt conversion, restore by hash, migrate twice and replay completed output. Compare normalized content, cycles, grants, usage, holds, receipt uniqueness and old and new evidence links.
- [x] 2.4 Run uv run pytest -q tests/test_framework_compatibility.py to GREEN. Refactor only the runner, repeat with frozen hashes and publish tested read, resume, migration, archival and rejection outcomes in docs/storage-compatibility.md. Escalate unsupported required behavior without relaxing assertions.
- [x] 2.5 Evaluate only authorized mapped deltas in an isolated candidate using scripts/framework_baseline.py. Account for each integrated or deferred item, exclude pending policy and private data and compare all five cases with the reference. Block unexplained accounting changes.

## 3. Review and reproduce

- [x] 3.1 Check each scenario in openspec/changes/verify-framework-compatibility/specs/framework-compatibility/spec.md against observed results. Check docs/README.md, QUICKSTART.md and HANDOFF.md for valid links, accurate setup, policy status and discovery. Correct stale instructions within scope.
- [x] 3.2 After compliance review, inspect scripts/framework_compatibility.py and tests/test_framework_compatibility.py for isolation, determinism and maintainability. Resolve findings without editing frozen tests. Require an explicitly authorized candidate commit for reproduction. Stop if unavailable.
- [ ] 3.3 In each of two independent clean checkouts verify git rev-parse HEAD and git status --porcelain, run uv sync --frozen from cached pins, uv run pytest -q offline without Unity or credentials and uv run langgraph dev --allow-blocking until unity_coder from langgraph.json is listed. Recheck docs, policy, fixtures and normalized accounting independently.
- [ ] 3.4 Recompare original manifests and rollback points with scripts/framework_baseline.py and run pnpm exec openspec validate verify-framework-compatibility --strict. Record exact revision, commands, statuses, findings and met or unmet ARC-001, ARC-003, ARC-004, G1–G4, H1, I1–I3 and J1 in openspec/changes/verify-framework-compatibility/verification.md. Withhold M01 acceptance for any missing required evidence.
