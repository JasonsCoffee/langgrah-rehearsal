# Tasks

## 1. Reproduce W1 and freeze the regression cases

- [x] 1.1 Capture HEAD, index and pending hashes across worktrees. Confirm the pending M07 inputs and archived W1 report in openspec/changes/archive/2026-12-23-index-production-assets/verify-report.md are present. Run `uv run pytest -q tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py tests/test_authority_disclosure.py` offline and record a passing baseline.
- [x] 1.2 In tests/test_asset_authorization.py reproduce revocation of model during variant ranking and during the last icon check on a warm sheet. Keep the inventory unchanged. Run `uv run pytest -q tests/test_asset_authorization.py --tb=short` against the current host and record both stale returns as behavioral RED before changing host wiring.
- [x] 1.3 Extend tests/test_asset_authorization.py with deterministic checks for metadata, required dependencies, revoke-then-restore, publication eligibility, rendering, native inspection and exact recipient checks. Assert no stale output, leaked diagnostics, repeated effects, unwanted packets or lost accounting.
- [x] 1.4 Prepare only the host setup in tests/asset_fixture.py for the revision reader, preserving all previous assertions. Add missing, invalid and raising reader cases, stable access, fresh alternative selection and unaffected warm reuse to tests/test_asset_authorization.py. Confirm each policy transition changes the test revision and the tests exercise the intended boundary.
- [x] 1.5 Run `uv run pytest -q tests/test_asset_authorization.py --tb=short` and distinguish expected missing support from fixture failures. Record both behavioral reproductions and freeze the sorted hashes of every tracked and nonignored untracked file in tests/ before production edits. Return fixture or contract defects to planning.

## 2. Enforce consistent authorization

- [x] 2.1 Add request-local authorization evidence and safe denial handling in src/unity_coder/production_assets.py. Run the reader failure cases in tests/test_asset_authorization.py and verify unavailable evidence prevents further work without private error details.
- [x] 2.2 Protect search, all selection outcomes and dependency checks in src/unity_coder/production_assets.py. Run the ranking and metadata regressions in tests/test_asset_authorization.py. Verify the original request withholds stale results and a fresh request selects the permitted alternative.
- [x] 2.3 Carry the same authorization decision through previews and review in src/unity_coder/production_assets.py and src/unity_coder/core/asset_previews.py. Run `uv run pytest -q tests/test_asset_authorization.py tests/test_asset_previews.py tests/test_production_assets.py` to GREEN. Check warm denials, exact recipient, interruption, render counts and resource release.
- [x] 2.4 Update docs/production-assets.md with the host migration, revision guarantees, denial behavior and safe rollback. Exercise the documented construction with the synthetic host and show a stable hit and a refused stale result.
- [x] 2.5 Refactor only within the assigned production files. Repeat the tests from 1.1 and 2.3, compare the frozen manifest and verify both W1 orderings without additional renders or external transfers.

## 3. Review and verify

- [x] 3.1 Map all six scenarios in openspec/changes/revalidate-asset-authorization/specs/production-assets/spec.md to evidence. Confirm the twelve existing production-assets scenarios, KNW-003, KNW-004 and E1 remain covered. Resolve specification findings before quality review.
- [x] 3.2 Review src/unity_coder/production_assets.py and src/unity_coder/core/asset_previews.py for revision reuse, concurrent calls, disclosure ordering, safe diagnostics, claim settlement and cache integrity. Record findings and rerun affected checks after corrections.
- [x] 3.3 Run `uv sync --frozen`, `uv run pytest -q` with a fresh short external temporary directory and `uv run langgraph dev --allow-blocking` offline. Require passing tests and unity_coder discovery. Close only the owned listener. Require `pnpm exec openspec validate revalidate-asset-authorization --strict` and `git diff --check` to pass.
- [x] 3.4 Write openspec/changes/revalidate-asset-authorization/verification.md with commands, exits, frozen hashes, before and after W1 traces, review findings, met and unmet criteria, host limitations and worktree preservation checks. Keep formal Verify, sync, archive and publication separate.
