# Tasks

## 1. Preserve the baseline and freeze independent checks

- [x] 1.1 Record HEAD, index and pending file digests in a private manifest. Check `git status --short --untracked-files=all`, `uv sync --frozen` and `uv run pytest -q -k asset` against the pending M07 tree. Preserve existing work and confirm the asset regressions pass.
- [x] 1.2 Map all scenarios in openspec/changes/authorize-creative-tools/specs/creative-tools/spec.md to offline, live and review evidence in openspec/changes/authorize-creative-tools/verification.md. Identify available containment, providers, limits, isolated project and permissions. Record missing prerequisites per ID and flag dependencies before adding any.
- [x] 1.3 Independently author tests/test_creative_baselines.py for inheritance, conflicts, exploration limits, placeholders, exact human decisions, failed comparator replacement, stale impact, restart and prior comparisons. Confirm `uv run pytest --collect-only -q tests/test_creative_baselines.py` lists positive and negative cases.
- [x] 1.4 Author tests/test_creative_tools.py and tests/test_creative_sourcing.py covering revision changes during callbacks, budget and destination stops, uncertain charges, reuse, adaptation, provider substitution and invalid outputs. Confirm `uv run pytest --collect-only -q -k creative` lists these cases.
- [x] 1.5 Author tests/test_creative_isolation.py and tests/test_unity_creative_tools.py with offline controls for unavailable containment, violations, mode and session mismatches, fallback and protected sessions. Confirm `uv run pytest --collect-only -q -k creative` requires no external tools.
- [x] 1.6 Pin independent live inputs, expected outputs, limits, positive controls, protected hashes, denial cases and human review prompts in tests/fixtures/creative_tools.json. Verify `uv run python -m json.tool tests/fixtures/creative_tools.json` parses and maps each live and review criterion without private data.
- [x] 1.7 Run `uv run pytest -q -k creative` before production work. Record meaningful failed behavior assertions and working controls in openspec/changes/authorize-creative-tools/verification.md. Resolve setup or collection errors before counting RED.
- [x] 1.8 Freeze all cycle tests, helpers and fixtures under tests/ with a relative-path SHA-256 manifest in openspec/changes/authorize-creative-tools/test-freeze.json. Verify byte-for-byte coverage before dispatch. Exclude implementers from test ownership. Return fixture or contract defects to planning for correction and refreeze.

## 2. Resolve direction and promotion after freeze

- [x] 2.1 Implement inheritance and bounded exploration in src/unity_coder/core/creative_baselines.py. Run `uv run pytest -q tests/test_creative_baselines.py -k inheritance` and confirm compatible reuse, conflict holds and independent placeholders.
- [x] 2.2 Add distinct revision histories and reviewed impact transitions in src/unity_coder/core/creative_baselines.py with persistence in src/unity_coder/creative_baselines.py. Run `uv run pytest -q tests/test_creative_baselines.py` and confirm restart, worker denial and selective invalidation pass.
- [x] 2.3 Document review inputs and recovery in docs/creative-tools.md. Trace one inherited decision and one superseded comparison against tests/test_creative_baselines.py without changing the original records.

## 3. Connect operation admission and sourcing

- [x] 3.1 Define requests and receipts in src/unity_coder/core/creative_tools.py and wire src/unity_coder/creative_tools.py to existing authority, scheduling, asset and ledger checks. Run `uv run pytest -q tests/test_creative_tools.py tests/test_asset_authorization.py` and confirm stale authority stops effects and preserves accounting.
- [x] 3.2 Add reuse and adaptation selection in src/unity_coder/creative_tools.py and replaceable generator and output checks in src/unity_coder/adapters/creative_sourcing.py. Run `uv run pytest -q tests/test_creative_sourcing.py` and confirm zero calls for reuse, equivalent limits and rejection of invalid variants.
- [x] 3.3 Document selection, disclosure, provider limits and reconciliation in docs/creative-tools.md. Check against tests/test_creative_sourcing.py that a provider change grants no extra permission.

## 4. Connect containment and observation

- [x] 4.1 Implement supported-operation preference and enforced script execution in src/unity_coder/adapters/creative_isolation.py. Run `uv run pytest -q tests/test_creative_isolation.py` and confirm incomplete controls disable scripts and failed jobs publish nothing.
- [x] 4.2 Connect src/unity_coder/adapters/unity/creative_tools.py to src/unity_coder/adapters/unity/cli.py for four observation modes and import validation. Run `uv run pytest -q tests/test_unity_creative_tools.py tests/test_unity_cli.py` and confirm wrong sessions and unauthorized fallback fail.
- [x] 4.3 Add opt-in scripts/verify_creative_tools.py and document modes, authorized setup, private evidence and rollback in docs/creative-tools.md. Verify `uv run python scripts/verify_creative_tools.py --help` lists isolation, observation, review and sourcing cases without launching tools.
- [x] 4.4 Observe GREEN with `uv run pytest -q -k "creative or asset or unity_cli"`. Refactor only owned production files as needed, rerun and verify openspec/changes/authorize-creative-tools/test-freeze.json remains exact.

## 5. Prove live and human outcomes on the pinned candidate

Use an isolated synthetic project and private evidence store. Run only authorized cases. Record each receipt or blocker in openspec/changes/authorize-creative-tools/verification.md. Leave unmet mandatory checks open.

- [x] 5.1 Run `uv run python scripts/verify_creative_tools.py isolation` on a real isolated host for TOL-003. Verify a permitted transform, enforced file, process, controlled egress, resource and timeout denials, unchanged protected hashes and no partial export. Confirm missing isolation blocks execution.
- [x] 5.2 Run `uv run python scripts/verify_creative_tools.py observation` for TOL-004. Inspect separate snapshot, batch, live edit and standalone player receipts with actual CLI or authorized extension evidence. Reject a wrong-session capture and verify user sessions remain intact.
- [x] 5.3 Run `uv run python scripts/verify_creative_tools.py review` for VER-002 and E2. Show inherited reuse, conflicting alternatives, held final work and independent placeholders. Obtain and record a human decision on the exact representative in-engine preview, scope, constraints, permitted variation and revision. Require approval before affected production.
- [x] 5.4 Run `uv run python scripts/verify_creative_tools.py sourcing` for ART-001 under current grants. Prove eligible icon reuse with zero generation and exclusion of the restricted alternative. For a missing variant obtain two independently authorized provider results and verify dimensions, slicing, alpha, format, provenance, rights and actual import for both.
- [x] 5.5 Run `uv run python scripts/verify_creative_tools.py review --promotion` for VER-003 and E2. Show worker denial, obtain explicit human approval of the exact revision after impact review, then reopen the prior comparison after restart. Show distinct histories, affected stale checks and unaffected valid checks.

## 6. Verify integration and record the disposition

- [x] 6.1 Review compliance against openspec/changes/authorize-creative-tools/specs/creative-tools/spec.md and docs/implementation-roadmap.md, then review code quality, recovery, ownership and adapter boundaries. Record both reviews in openspec/changes/authorize-creative-tools/verification.md and rerun affected evidence after corrections.
- [x] 6.2 Run `uv sync --frozen` and `uv run pytest -q` offline without Unity or provider credentials. Recheck tests/test_production_assets.py, tests/test_asset_previews.py and tests/test_asset_authorization.py for KNW-003, KNW-004, E1 and W1. Confirm compatible model reuse, missing texture, restricted source denial and zero repeat renders.
- [x] 6.3 Run `uv run langgraph dev --allow-blocking` and observe graph discovery from langgraph.json. Stop only the verification listener. Check `pnpm exec openspec validate authorize-creative-tools --strict`, `git diff --check`, frozen hashes and preservation of pre-existing work.
- [x] 6.4 Finalize openspec/changes/authorize-creative-tools/verification.md with fresh per-ID results, candidate and input hashes, policies, versions, commands, diagnostics, evidence hashes, costs, decisions and blockers. Check H1–H3 and I1–I3 as applicable, and J1–J4 for any efficiency claims. Keep M07 open if any mandatory evidence fails, is blocked or is inconclusive.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately after the gates pass. No automatic commit, push, merge or cleanup.
