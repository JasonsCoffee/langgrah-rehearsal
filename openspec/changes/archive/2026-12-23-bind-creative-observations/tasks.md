# Tasks

## 1. Preserve pending work and freeze regressions

- [x] 1.1 Snapshot HEAD, index and pending file hashes with git status --short --untracked-files=all and a private manifest. Verify the 184 entries in openspec/changes/archive/2026-12-23-authorize-creative-tools/test-freeze.json and record existing evidence hashes without modifying the original files.
- [x] 1.2 Trace receipt producers and consumers in src/unity_coder/core/creative_tools.py, src/unity_coder/adapters/unity/creative_tools.py and scripts/verify_creative_tools.py. Record the source of each execution fact and map all eight scenarios to checks in openspec/changes/bind-creative-observations/verification.md.
- [x] 1.3 Independently author tests/test_creative_observations.py using synthetic, disconnected fixtures. Change one value at a time before issuance for player-as-live, batch-as-frame and version mismatch. Include successful observations in all four modes and the foreign-session denial. Confirm collection with uv run pytest --collect-only -q tests/test_creative_observations.py.
- [x] 1.4 Cover missing and conflicting records, failed execution, alternate outputs, cross-run replay, changed bytes after issue and unchanged historical reads in tests/test_creative_observations.py. Run uv run pytest -q tests/test_creative_observations.py and record three distinct behavioral RED failures and passing controls in openspec/changes/bind-creative-observations/verification.md. Import failures do not count.
- [x] 1.5 Freeze conftest.py and all test files and fixtures under tests/ in openspec/changes/bind-creative-observations/test-freeze.json. Compare every relative path and SHA-256 before implementation. Exclude implementers from test ownership and return test or contract defects to planning.

## 2. Bind actual execution after freeze

- [x] 2.1 Add typed comparisons for expected operation, trusted execution facts and retrieved evidence in src/unity_coder/core/creative_tools.py. Run uv run pytest -q tests/test_creative_observations.py -k core and confirm matching controls pass and each missing or conflicting fact fails closed.
- [x] 2.2 Update src/unity_coder/adapters/unity/creative_tools.py to issue eligible receipts only from independently observed results. Run uv run pytest -q tests/test_creative_observations.py tests/test_unity_creative_tools.py and verify the three original W1 failures now pass alongside route and foreign-session controls.
- [x] 2.3 Update scripts/verify_creative_tools.py to bind all four producers to actual sessions or snapshots and validate loaded evidence before sourcing or review. Confirm both frames have distinct output identities and a substituted or incomplete record cannot create a review decision in tests/test_creative_observations.py.
- [x] 2.4 Document trusted host inputs, legacy history, failure recovery and exact replay commands in docs/creative-tools.md. Check the commands against uv run python scripts/verify_creative_tools.py --help and verify every current acceptance path uses the binding check.
- [x] 2.5 Refactor only within owned implementation files after GREEN. Run uv run pytest -q -k "creative or asset or unity_cli" and verify the manifest in openspec/changes/bind-creative-observations/test-freeze.json is unchanged.

## 3. Verify the M07 correction

- [x] 3.1 Exercise scripts/verify_creative_tools.py with actual inspection, batch, live and standalone evidence. Reuse only independently sufficient records. For missing facts obtain authorized fresh observations in a separate private folder. Record four successful matches or per-mode blockers in openspec/changes/bind-creative-observations/verification.md.
- [x] 3.2 Replay the three W1 substitutions, a foreign session and changed evidence at consumption against isolated copies. Confirm no qualifying receipts or new decisions. Reopen both accepted comparisons after restart and compare original bytes and approval history with task 1.1 in openspec/changes/bind-creative-observations/verification.md.
- [x] 3.3 Review compliance against openspec/changes/bind-creative-observations/specs/creative-tools/spec.md, then review code quality and adapter boundaries. Record findings and retest any corrections in openspec/changes/bind-creative-observations/verification.md.
- [x] 3.4 Run uv sync --frozen, uv run pytest -q offline without Unity or credentials, and uv run langgraph dev --allow-blocking. Verify unity_coder discovery against langgraph.json and stop only the owned listener.
- [x] 3.5 Run pnpm exec openspec validate bind-creative-observations --strict and git diff --check. Confirm existing work and test hashes. Complete openspec/changes/bind-creative-observations/verification.md with exact commands, exits, candidate, versions, evidence hashes, costs, H1–H3 and applicable I1–I3 results, retained M07 evidence and explicit W1 disposition. Keep M07 open for any failed, blocked or inconclusive mandatory check.

## Workflow follow-up

- Request separate OpenSpec Verify, sync and archive after Apply. No automatic commit, push, merge or cleanup.
