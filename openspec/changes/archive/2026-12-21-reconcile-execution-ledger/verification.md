
# M03 execution ledger verification

## Baseline

git rev-parse HEAD returned 127afdf6934f40d5b81981029e439fa24fda2357 on codex/reconcile-execution-ledger. git status --porcelain -uall showed exactly six untracked planning files. All 15 private worktree snapshots matched, including logical indexes, HEADs and SHA-256 of 39 pending paths outside M03. Rollback reference is 127afdf for isolated inspection after quiescing workers and preserving newer history.

uv sync --frozen and uv run pytest -q tests/test_budget.py tests/test_governor.py tests/test_recovery.py tests/test_token_recovery.py tests/test_cycle_transition.py tests/test_review_accounting.py tests/test_production_effect_recovery.py tests/test_repair_reviews.py --tb=short exited 0. All 59 passed in 42.16s. Used offline dependencies, scrubbed credentials and a unique short sibling basetemp via PYTEST_ADDOPTS for each run. Prior totals probe reported 270,000 input without distinguishing the two holds.


## RED and freeze

uv run pytest -q tests/test_ledger_admission.py tests/test_ledger_settlement.py tests/test_ledger_grants.py tests/test_ledger_reporting.py tests/test_ledger_restart.py --tb=short exited 1 before implementation. First 25 collected, 24 failed and one passed. Added a concrete transport regression before freezing. Final 26 collected, 25 failed and one passed. A pre-existing reservation without a dispatch receipt sent one fake request where zero was required. The guard checked this mismatch only with an authority object. Shared enrollment, independent reports and compatibility inspection were missing. Single-extension replay passed.

Frozen SHA-256 values before any production edit follow.
- tests/test_ledger_admission.py 003F57AD6858AA3ED215ED036EF2D5CAF7A682FCC62FB63AB405265F4D6AE4A1
- tests/test_ledger_settlement.py 270664232EB0C4BC69BCBD367580A1ABAC6894D368528B302442AABD1CD9C69A
- tests/test_ledger_grants.py BB9C812BF511C186A246B1FE8F29CC7B33877E0324F3B5E139C5BA0DCF475600
- tests/test_ledger_reporting.py 365CE3321E0CD1CEC87746CAE9487A2EF12CC87DF4E6DF14830B2358DDA5BAD4
- tests/test_ledger_restart.py CCF1B8C26997F352B7907B36D95E7A435C9366D7C6AD59534CB545F60BE969DD
- tests/fixtures/execution_ledger/outcomes.json 919430A2C818DE91746A87DB189CF74CFF949EC6F2018630AB68215959B255EA

## Targeted checks

Each command used uv run pytest -q with --tb=short and the same isolated settings as RED. Results below follow the groups in tasks.md.

- 2.1 `tests/test_ledger_admission.py tests/test_budget.py tests/test_repair_reviews.py` — exit 1 with 25 passes and two pending transfer cases, covered in 3.2.
- 2.2 `tests/test_ledger_settlement.py tests/test_model_calls.py tests/test_authority_dispatch.py tests/test_review_accounting.py` — exit 0 with 24 passes.
- 2.3 `tests/test_ledger_restart.py tests/test_production_effect_recovery.py` — exit 1 with seven passes and grant publication pending, covered in 3.1.
- 3.1 `tests/test_ledger_grants.py tests/test_ledger_restart.py tests/test_ledger_settlement.py tests/test_coder_extension.py tests/test_cycle_transition.py tests/test_token_recovery.py tests/test_abandoned_recovery.py` — exit 0 with 68 passes.
- 3.2 `tests/test_ledger_admission.py tests/test_governor.py` — exit 0 with 14 passes.
- 3.3 `tests/test_ledger_reporting.py tests/test_direct_usage_breakdown.py` — exit 0 with five passes.
- 3.5 repeated the exact five-module RED command. Both runs exited 0, 26 passed in 12.99s and 12.31s. All six pins matched. No changes to frozen inputs.

## Scenario review

| Scenario | Requirement and observed result |
| --- | --- |
| Last shared capacity | RES-001 F4/H2. Two processes requested 70 each against 100. One obtained 70, the other retained zero. All seven scopes independently refused 61 against 60. |
| Downstream protection | RES-001 / EXE-004 F3. A competing run could not take 41 input or 31 output against 100/80 with 60/50 protected. One final Judge converted the hold once. |
| Replay or identity conflict | EXE-002 F1. Same request produced one fake send. Changed binding and missing transport record prevented resend. |
| Failed or unused request | RES-001 F2. Authenticated absence released 100/40. Rejected output consumed 500001/9 and stopped further work. |
| Interrupted dispatch | EXE-004 F2/F3. One simulated transport interruption retained full input and 64 output. Neither retry nor new identity sent again. |
| Late receipt crosses a revision | RES-001 F2/F4. Version 1 retained its charge through version 2. Duplicate proof left 11/3 in both cumulative and inherited views. |
| Conflicting evidence | EXE-004 F2. Changed input of 12 left 11/3 intact and denied a new operation after reconnect. |
| Successive grants | RES-001 F4. 100 to 110 to 130, with 20 held and 110 remaining. Replays preserved 130. Forgery, fork and 150 against parent 140 failed. |
| No implicit reset | RES-001 F4. Reopening and beginning a cycle kept 8 actual and 4 unresolved. Explicit token and cycle recovery regression cases passed. |
| Conditional successor | RES-001 F4. Offline calculation only. A simulated 100 window showed 96 available with 4 held, 8 cumulative and a 50,000 Coder ceiling. Duplicate evaluation was identical. |
| Current policy | EXE-004 F3/F4. No production renewal entry point. Invalid reason, skipped revision and excessive simulated window failed. No new D-33 authority. |
| Balance without quota telemetry | RES-004 F5. 500000 less 180000 actual, 40000 active and 50000 unknown gave 230000 (46%). Protection reduced spendable to 200000. Quota unavailable. |
| Shortfall and transfer | RES-004 F4/F5. Forecast gaps 0/20000/50000. Sibling transfer of 20 succeeded once, 21 and cross-resource refused. Concurrent race conserved 200. |
| Cost attribution | RES-006 J2. Three charged outcomes including rejection, retry and replacement contributed 30/12 for one accepted feature. Missing metrics and cost without successes remained unavailable. Reads preserved JSON bytes. |
| Crash and restart | EXE-002 F1/H2. Conflicting live lease refused. Two new processes agreed after each cut. Reserve, dispatch and interrupted grant retained 60/5, receipt and settled paths retained actual 11/2. Grant published 120 once. |
| Historical or damaged state | EXE-002 F1. Inspected legacy, truncated and future copies without mutation. Unknown legacy attribution stays unavailable. |

## Separate private snapshots

Synthetic operator probes used uv run python with the frozen helpers and private sibling directories. SHA-256 below covers sorted JSON report bytes. Counts are input/output tokens and requests.

| Snapshot | Actual | Unknown | SHA-256 |
| --- | --- | --- | --- |
| Before | 0/0/0 | 0/0/0 | 41e5fcd6d987a4d1999ad32a04b0fe4dca7d0e69bcce8a89ef7dfe9582e65f7d |
| Waiting after successor | 0/0/0 | 100/40/1 | 17156026b4cb6309443ea98606e5da258ded56284edbefb39993d52a72794ea9 |
| After receipt and duplicate, two copies | 11/3/1 | 0/0/0 | 9ac03c3b99f24775bca088c5ae483a34733802e16fd7d8473bb90f1e10c07342 |
| Control and cut after durable reply before reconciliation, two reads each | 8/2/1 | 0/0/0 | 1d3f2fdfb7452429099e04912f2f1cac35dacceb79ece473297ed6784ffa0ad3 |

The control and cut each invoked fake transport once. No prompt appeared in the shared ledger. The baseline budget and inspected copy retained 4de8acc93cf28014f774bab46f0b7ed42bd146e84bafb4b1f063e41fc8a3294f. A synthetic Antigravity stop chain advanced 1 to 2 to 3. Replaying both and reconnecting returned 3 without changing the budget or first grant (63113c37bb0e818cff9919b6ea38ecaeb4be291b33878adc6345f3f97af77bf0).

## Implementation review

Inline review followed the scenario check. ModelCalls and the existing effect journal already share operation IDs. The governor and cycle handlers already enter BudgetLedger. Kept those boundaries and the existing blocking verification sequence. The recovery writer now uses the shared guard before the run guard. Proof and feature-grant callbacks run outside the ledger guards. The second grant check detects intervening changes. Publication stores before and after hashes. A pending transition blocks ordinary access. Reports exclude prompt, raw proof and response bodies.

Review found several boundaries worth tightening. Recovery now recognizes identity-matched durable replies before classifying missing evidence as unknown. The dispatch check rechecks exposure after intervening charges. Descendants share their ancestor allocation. Workers supply real stages, count attempts and flag invalid structured output without losing usage. Claim extensions use the same claims guard as the backend. Repeated the union of the six targeted groups above with uv run pytest -q and --tb=short. Exit 0, 125 passed in 101.53s with the same six frozen hashes.

Scope limits remain. The trusted host must enroll every shared run on one private accounting root, authenticate proof and grants, and provide any external telemetry. The ledger cannot infer relationships across independent roots. Historical runs are not migrated. No subscription query, paid replacement, production renewal or game change occurred. The successor illustration is a pure calculation. It grants no rights.

The separate resume-authorized-work change still owns full restart across host and worktree boundaries, repair routing, replacement authority and subscription selection (EXE-002 through EXE-005, RES-002, F1, F3, F6 and H2). RES-006 here covers J2 accounting only. Later matched J1/J3/J4 efficiency comparisons remain open. This change alone cannot close M03.

## Final Apply checks

- Python 3.12.16, offline uv sync --frozen and uv run pytest -q exited 0. 846 passed in 882.56s. One existing PytestCollectionWarning concerns TestResult imported by tests/test_human_review.py.
- uv run langgraph dev --allow-blocking with browser and reload disabled on loopback returned HTTP 200 for assistants/search and listed unity_coder. The probe stopped its own server and confirmed the listener closed.
- pnpm exec openspec validate reconcile-execution-ledger --strict and git diff --check exited 0. All six frozen SHA-256 pins matched after the full run.
- Protected worktrees matched the starting snapshot for HEAD, logical index and pending paths including file contents. M03 HEAD and index remained unchanged. Only tasks.md changed among the six pre-existing planning files.
- Working implementation fingerprint df4dd3ebb7228b74e389498947a12ac98cfb9f1414ba21b136e589afb681fc5b covers 15 modified or untracked source, test and documentation files. Hash the sorted repository-relative paths as lines of lowercase SHA-256, two spaces, path and LF. OpenSpec records are excluded.

Apply complete for reconcile-execution-ledger. Formal OpenSpec Verify, sync and archive are separate steps.
