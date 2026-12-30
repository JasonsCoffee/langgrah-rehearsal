# Successor assessment verification

## Baseline

HEAD a24b9937db4e4bc7a541727f673dc7cf7f6b52ab and index listing SHA-256 bfeb7787eeb6c5521bf9892642afb78e9e35e2ff3b2aebd369c8f7058423c139. Private lineage-before.json contains 1089 tracked and untracked file hashes, inventory SHA-256 e7c4200e3d4658c6d2ed295a4113cdbca111b323b2a7bf72904339750222d901.
OpenSpec list returned parent 23/27. Its task 5.1 control raised Unreconciled restart because journey compared the interrupted greet3 run with delivered greet5 after two revisions. The equal-copy control demonstrates the guard only.

## RED

uv run pytest -q tests/test_successor_lineage.py tests/test_successor_assessment.py tests/test_rehearsal_journey.py --tb=short --basetemp ../slr1 exited 1 with 22 failures and 9 passes. The two-hop control failed at journey with Unreconciled restart. The operator lacks resolve_history. Existing journey tests passed.

## Frozen test inputs (SHA-256)

    43E86A765A01F3F50FAF4BB71653662A9FBD3C3889AEEEE1535DE9A0190DB9A6  ./tests/test_successor_lineage.py
    3788F1A5341D8EA98A7241DB329213E5A3E8B90480F372673D0188374F296579  ./tests/test_successor_assessment.py
    139EF7B1868D6E677BABB0D76352993A4EA012BC414CEB1275559663025895AF  ./tests/test_rehearsal_costs.py
    8203D31C17719B2FDC7DFF46B9B992C67AEF2AB6AD24A1A6C5064C9D20CFC5C3  ./tests/test_rehearsal_journey.py
    31EAEAE215E56CAC67F3C1FD34AFB8826DD8D06C4C1F17CC3AD4CB5B9793A136  ./tests/test_rehearsal_matrix.py
    306E2D12A0A2F337BDAB4072D7A1851A2A393D566BDBBDE349E84C7F93C463EA  ./tests/fixtures/production_rehearsal/protocol.json

## Focused checks

uv run pytest -q tests/test_successor_lineage.py tests/test_rehearsal_journey.py --basetemp ../slg1 --tb=short exited 0. Two-hop, single-run and rejection checks passed.

uv run pytest -q tests/test_successor_assessment.py tests/test_rehearsal_costs.py --basetemp ../slg2 --tb=short exited 0. Fresh synthetic host processes covered changed or unavailable history and accounting.

uv run python scripts/production_rehearsal.py pin exited 0. Compared the documented resolver and refresh keys with both operator entry points.

## Task 2.4 pending scope decision

The focused suites above passed 20 and 14 checks respectively. Operator pin f45027a0. Strict change validation exited 0. All six frozen inputs matched.

A read-only probe loaded the original execution ledger through execution_ledger._decode, generated ledger_report.report for greet5 and supplied the feature key computed by assess to reconcile. Result was Unknown acceptance. The 18-entry report uses feature/caption. The greet5 entries match the verified contract 1d843137. The Verify change is preview-greeting. The frozen contract links task preview-greeting:1 to criterion caption. Both the existing assess calculation and the new lineage comparison assume name equality. A verified binding between these separate identities needs design and regression coverage before proceeding. No runtime records were rewritten. Review, live acceptance and full regression remain open.

## Approved feature identity extension

uv run pytest -q tests/test_successor_feature_binding.py --basetemp ../slbindred --tb=short exited 1. Only the valid distinct-name case failed at the lineage guard. Additional frozen SHA-256 follows.

    EA4FA20779305ACF9A1A5EAC61F2C0419BC7222B09E52C234FEFE6B8AA739E55  ./tests/test_successor_feature_binding.py

uv run pytest -q tests/test_successor_feature_binding.py --basetemp ../slbindgreen --tb=short exited 0. Original and additional frozen files matched.

Task 2.4. uv run pytest -q tests/test_successor_lineage.py tests/test_successor_assessment.py tests/test_rehearsal_journey.py tests/test_successor_feature_binding.py tests/test_rehearsal_costs.py --basetemp ../slgreen3 --tb=short exited 0. All seven frozen hashes matched. Rechecked the original evidence after a positive decision as well as before it.

## Inline self-review

Compliance first. The legacy test and new single-run fixture preserve one-run results. Changed or duplicate checkpoint entries fail. Two-hop and multi-source fixtures isolate the reviewed parent. Missing, ambiguous and cyclic paths fail. Fresh operator processes reject altered receipts, destinations and unavailable history. Omitted or duplicated accounting and stale decisions fail, and unresolved usage withholds readiness. A repeated read at decision time detects drift. Verification depends on authenticated input readers. Synthetic evidence alone cannot establish the live case.

Quality review second. Core remains stack-neutral and performs structural checks only. The operator uses existing read and ledger boundaries. Removed the incorrect name inference for distinct names by binding the task criterion and its exact units. Guarded the decision window by comparing the original digest after acceptance. Re-ran all 44 focused tests including the 10 trace tests, with seven unchanged frozen inputs. No dependency or runtime authority changes. Strict validation exited 0. Private history inspection authorized through 2026-12-30 04:00 UTC only. Live evidence and full checks follow.

## Live inspection

The authorized read-only operator probe ran through Python -B - from the private host with the input retained privately as lineage-inspection.py. Exit 0. The step 1–6 receipts, invocation and pending step 7 reproduced checkpoint a784e959deadd6b7da426d6580f12cf73e28ddd20c104f8e746c469428491337. The resumed executor history independently reproduced the same digest from its retained six-step prefix and seventh operation. The original mutable executor file has advanced. No copied observation. Both readings identified the same three settled calls, no holds and matching candidate at the step 6 to 7 boundary.

Reopened 24 snapshot entries, two owner requests, both handoffs and all 18 settled receipts. Verified authorized seed diffs and implementation paths. The native archive reader, operator reopen and journey returned ff8da2b709edb426d56a9a62326716cf3b2315a9. The verified task preview-greeting:1 and trace linked criterion caption to feature/caption. Reconciliation returned 212333 input, 21590 output and 18 calls. Normalized record digest fd8235340a12bacbde8861b26affd594c9d2d391b1dad9f0b373cd1049323589. Ledger c8bd4d40, receipt 72c9491c and all 16 refs matched before and after. Inspection only, no model calls or delivery. The full parent assessment remains separate.

## Final verification

- Private inspection script SHA-256 670636f20c86647b1b66db0207017d16d3724f789b526d78f7e772e41955e065. Run from the private host with the M10 interpreter using python -B ../lineage-inspection.py during authorized inspection only.
- UV_OFFLINE=1 and UV_FROZEN=1. uv run pytest -q --basetemp ../slfull4 --tb=short exited 0 with 1642 passed in 1871.10 seconds.
- uv run langgraph dev --allow-blocking --no-browser --port 20783 initially failed during startup with Windows GBK decoding of the bundled OpenAPI schema. Discovery probe exited 1. Used the documented process-local PYTHONUTF8=1 and uv run langgraph dev --allow-blocking --no-browser --port 20784. Discovery probe exited 0. POST /assistants/search listed unity_coder and GET /assistants/unity_coder/graph returned 13 nodes. Stopped the test servers.
- pnpm exec openspec validate validate-production-successor-lineage --strict exited 0. Final operator source pin b5c79ccedb854905f6088f8f436aa36501067ac1e1f482eb6380cebc022c216d.
- All seven frozen files matched. Compared against the original inventory. HEAD, index and unrelated tracked and untracked files were unchanged. Differences limited to this design, tasks, verification, core assessment, operator, guidance and three new test files.
- All corrective Apply criteria met. Separate OpenSpec Verify and the parent readiness assessment remain pending. No authority for additional production actions follows from this evidence.

## OpenSpec Verify, 2026-12-29

| Dimension | Result | Evidence |
| --- | --- | --- |
| Completeness | 14/14 tasks, 3 requirements, 6 scenarios | All five planning artifacts present, all seven test inputs matched their seals. |
| Correctness | Passed | Single-run and restart checks in tests/test_successor_lineage.py:30–72, operator refusal and refresh tests in tests/test_successor_assessment.py, criterion checks in tests/test_successor_feature_binding.py:74–92. |
| Coherence | Passed | Core validates normalized history, the operator reopens live proof under inspection rights and the verified task trace retains the original accounting key. |

Fresh offline pytest run of the five focused modules (the task 2.4 set) passed 44/44. Source pin b5c79cce still matches the full regression run. Fresh private inspection reproduced both independent checkpoint readings, 24 snapshot entries, 18 calls, completion ff8da2b7 and normalized digest fd8235340a12bacbde8861b26affd594c9d2d391b1dad9f0b373cd1049323589. Strict validation passed. No critical issues, warnings or skipped checks. This closes the correction only.
