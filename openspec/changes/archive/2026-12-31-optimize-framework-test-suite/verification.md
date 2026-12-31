# Test suite optimization — Apply evidence

## 1.1 Preservation

Read-only Git inventory of 24 checkouts, their HEADs, staged entries, pending bytes and all M11 tracked and untracked files before Apply. The private sorted JSON SHA-256 is f0b24e4721a78de453a11d733d0e1c112f56fb079763d0e99fd9a905ee7197c1. M11 HEAD 8a2a07f92d62d2195edf08932f41c441a5173f05, index listing 32d987422ae2aa2ee558cc2548e83159caaa7360e1eed4b25b6b4966a97aa365.

The verified v1 kit freeze fe0c6bbcb3a41d639c6bc81bebd9efb6b388e60f602992aa089c3839567199f4 binds frozen-inputs.json 740af0e1a303e9e207be65bb4f17510aad998eac2815aa6bbab244e3b6774192. All 249 input SHA-256 values matched in both the original clean Asus clone and M11, including conftest.py, pyproject.toml, uv.lock and original tests. Inventory check exited 0. Release qualification stays independent.

## 1.2 Clean reference profile

Ran `uv run --offline --no-sync pytest -q -vv --durations=0 -p m11_profile -p no:cacheprovider --basetemp=<fresh>` in the original clean clone with an external process observer. Exit 0, 1,848/1,848 exact IDs, 5,544 passing phase records. Private profile.jsonl SHA-256 ae2b803eeea61cf6b4f8b2e791fb47bd35bedb417cd721acf548dd9398cbaf4d. Wall 2,482.73 s, pytest 2,479.79 s. Setup 586.58 s, call 1,887.30 s, teardown 0.52 s. Observed 31,317 launches, 139.43 s summed Popen initialization, 39.27 s in explicit wait helpers. These timings overlap and exclude pipe reads and child execution. They cannot explain all I/O costs.

Top modules in seconds were review rollback 158.29, no-op refactors 140.58, final review 132.31, dependency reuse Apply 129.31 and production review delivery 110.57. Eighteen initial exclusive modules account for 185.31 s. Ideal four-worker floor 757.59 s before contention, collection or new tests. Treat as a feasibility estimate only.

## 1.3–1.4 Test freeze

Added only tests/test_framework_test_execution.py, 22 cases including miniature suites. Ran `uv run --offline --no-sync pytest -q tests/test_framework_test_execution.py -p no:cacheprovider --basetemp=<fresh>` with the M11 private environment. Exit 1, one exit-only counterexample passed and 21 setup errors identified the absent runner. Separately invoked test_phase_rejection with the missing case against an in-memory exit-only checker. Exit 1, DID NOT RAISE ValueError. This demonstrates the missing safeguard independently of the absent module.

Frozen before implementation at SHA-256 abd353d509b3d2cec76bfab629e3d622a8b598b45d4eca96deb3f7522063490a, including embedded fixtures and thresholds. Original 249 inputs remain under the 1.1 manifest. No test edits are allowed during implementation.

## 2.1 Inventory and phase checks

Generated scripts/framework_test_inventory.json from the retained frozen inputs and collection with per-module digests of sorted IDs. Canonical digest 1f81f26d7ba8351838c3f94c81d67218cfca0d39fbfe7726936fdd1f34598662. Additive modules participate through serial discovery. The 1.4 test command with `-k "inventory or selection or phase_rejection"` exited 0, 16 passed, six deselected for this focused check.

## 2.2 Private worker reporting

The 1.4 command with `-k "crash or timeout or worker_isolation"` passed 3/3, exit 0. The crash fixture called os._exit after a prior assertion. A fresh Python reader rejected the unfinished second case and recovered the first traceback. The timeout fixture retained its source and recorded timeout true.

## 2.3–2.4 Scheduling and pilot

The 1.4 command with `-k "schedule or worker_isolation"` passed 2/2 including reversed order. The pinned schedule assigns the 18 original timing, contention and deadline modules exclusively, including authority dispatch and observation cancellation. New modules run exclusively. Four groups each contain 48 known modules with estimated serial cost 572.27 s each. Isolated temporary Git repositories and per-process environment settings allow independent work. A fixture's internal rendezvous still runs live. The targeted local executor barrier test runs exclusively. Checked pilot exits and no surviving worker PIDs.

A private Python driver called execute and verify_worker over the nested human/Judge rollback, final full-suite review, dependency restart and missing no-op history cases. All 24 phase triplets passed. With one, two and four workers the same four cases took 51.032, 29.609 and 23.609 s. Git for Windows 2.56.0.windows.4 matched version, exec path, configuration and HEAD via both entry points. Two 40-call rev-parse batches averaged 43.39 and 44.68 ms through the launcher versus 27.09 and 26.96 ms directly. The direct pilot took 35.922, 22.641 and 18.437 s. Select four workers and the matching distribution's native executable only for this study. No global PATH or original qualification pin change. These small pilot times do not prove full-suite speed.

## 2.5 Timing and repeat checks

The unfiltered 1.4 module command passed 22/22, exit 0 in 11.52 s. Equality at 900 s, averaging, changed configuration and duplicate runs are rejected. Refactored run identity to use fresh UUIDs, bound Git executable bytes, checked warning identity and unexpected worker logs. The same frozen tests passed 22/22 in 11.56 s, exit 0.

## 2.6 Operator instructions

Documented the three commands in docs/framework-test-execution.md and added one link to QUICKSTART.md. Exercised --serial, --pair and --review on a private three-case copy with synthetic source, cost and Git bindings, one exclusive case and two independent cases. All commands exited 0 and the fresh review verified both runs. This is a wiring check only.

## 3.1 Inline review

Self-reviewed specification compliance against the four requirements first. The benchmark still requires full live evidence. Code quality review then identified unbound attempt times and insufficient checking between the parent and child summaries. Added pair digest, checked child input and file receipts, and bound worker assignment records. Repeated frozen tests passed 22/22, exit 0 in 11.45 s. A fresh miniature pair passed and reopening it with a one-nanosecond in-memory change rejected timing drift. Runner SHA-256 3a5ec39974899b4b23e1639ba99cc0fa786dee027514b0406b7154f05334ace8. Input fingerprint 99f4c938fad1362be74acef076746dab7f350c18be8b8dc240bd242d6b62c564 includes the matching native Git binary and the implementation overlay on the M11 HEAD. No release candidate was repinned.

## 3.2 Complete serial reference

The first --serial command stopped with exit 1 after 794 completed cases. The M01 compatibility fixture rejected the observer opening its report during an audited phase. Preserved original log cca25e32c6a98d1179a6b219bea214f55a1b7b7a92a067e9474988dc743b76b2. Changed only the runner to open session reporting streams before fixtures and flush each result, retaining the audit and all test bytes. Rechecked phase completeness, discovery and error handling. Focused worker passed all ten compatibility and 22 runner tests with no warnings. Final runner SHA-256 254b278199453649c4dea3eff7ad89b5cda61d78833f0d07bd65d48c836014e2.

Fresh `uv run --offline --no-sync python scripts/run_framework_tests.py --serial --output <study>/s` invoked unfiltered `uv run --offline --no-sync pytest -q -vv -p scripts.run_framework_tests -p no:cacheprovider --basetemp <fresh>`. Exit 0, 1,870 passes, no warnings, 5,610 phase events, 1,946.81 pytest seconds and 1,951.153 wall seconds. Pinned content f1cb46a272d9780519f3a0b41f4e0211393b0a2908f0bf779ef0c524340c7e64. Reference files digest d084cd98fe83931cdc0502b5361cc8d336977c949b1dbc30c91a385b73a3b0c6. No pooling of attempts.

## 3.3 Initial attempts and owner revision

The first pair stopped on four WinError 3 failures in real Git authority fixtures. The deepest observed target was 265 characters. Reproduced all four cases with the same worker and inputs under a 38-character base, passing 4/4. Retained the failed run. The new short-parent four-worker pair recorded 891.6721091 and 921.7212021 s. Both complete, 1,870 tests and 5,610 phases each, but pair and fresh review exited 1 at the old time limit. Independently reopened both records against serial files and each meets the revised 20-minute timing criterion. Original verdict retained.

A new balanced scaling study used 12 cases from different independent modules. Four workers took 49.438 s versus 47.890 s for six. CPU utilization was 58% versus 76% over the samples on 12 logical processors. Kept the exclusive set and assigned the same independent modules to six groups by mean observed cost. No changed assertions or waits. Repeated frozen tests 22/22, repeated miniature pair and review passed. Repeated serial command on 1a8cc0fc5e66fb2b815bff0c7182d810b9130198b4119f0776a5be639f76dca2 passed in 2,007.621 s. The documented --pair and --review commands exited 0, 857.7820909 and 831.7697882 s, 1,870 tests on each. Pair digest 803dfcdf3074fd0352b73dac7c01165d015a9efae11f7c778bacbb0797108dc3. Runs retained under original rule.

The owner revised timing during Apply. Freeze the three new cases in tests/test_framework_test_budget.py at eda76a4d46515a163644e50f3feeb94f487b98754edfa08c23c0d4f7083f0098 before changing the runner. The 1.4 command selecting only this new file exited 1, three failures including rejection of exactly 20 minutes and acceptance of mixed policies. Previous 22 tests and all original inputs remain frozen.

## 3.2a Owner-approved 20-minute rule

Implemented asus-20m-v2, at most 1,200,000,000,000 nanoseconds per attempt. No rounding or averaging. Legacy unversioned trials still apply the original strict rule. Rechecked the four specification requirements then reviewed configuration binding, timing units, unknown/mixed policy refusal, isolation and preservation. No outstanding review findings. Runner SHA-256 fd35b8d775ad7e408d2b04c106653a8815d4d695a60bcc4f39909a6417973df3. The 1.4 command with both new modules exited 0, 25/25 in 11.84 s. Included equality and one nanosecond over in both positions. Original frozen files unchanged.

Re-ran the documented --serial command at pin abfa191fbc7317b9c63e26e688191b522b71a0a58b3c20e5fb090d2bea60d909. Serial reference exited 0, 1,873 passes, 2,016.16 pytest seconds and 2,024.652 wall seconds. File digest bbcba9a9a817454ef2929dee42b129b044172600ca705e1d29751631869ce04f.

## 3.3 Final Asus pair

Ran `uv run --offline --no-sync python scripts/run_framework_tests.py --pair --reference <serial> --output <pair>` with new short private outputs. Exit 0. Reopened with the same command replacing --pair by --review, exit 0. Config afa1bbfa7bd6f39bca9790dbac862dc9247517147fba2cde67373b02ac87b624. Pair digest 2b84dfdb4ae8817d2a3fd143b9189b4db89cc002670ae3e49842d79e866a372d.

| Attempt | Wall seconds | Passed | Phases | Warnings |
|---|---:|---:|---:|---:|
| 1 | 889.0601113 | 1873 | 5619 | 0 |
| 2 | 866.3060470 | 1873 | 5619 | 0 |

Independent record readback checked all original 1,848 IDs, 25 additions, three successful phases per ID, worker and run identity, receipt bytes, configuration and elapsed time. Both pass the revised target. Original qualification evidence, including the OptiPlex failures and incomplete network verification, remains separate.

## 3.4 Final integration checks

Verified source and config bytes in a private discovery copy to preserve existing ignored LangGraph state. Ran `uv run --offline --no-sync langgraph dev --allow-blocking --no-browser --host 127.0.0.1 --port 2097`. Proxy-free POST /assistants/search returned unity_coder. Stopped only the launched tree and checked that its port was released. Supervisor exited 0.

Pinned local OpenSpec CLI `validate optimize-framework-test-suite --strict`, `validate --all --strict` (30/30), `git diff --check` and independent inventory checks all exited 0. Verified 24 checkout heads and indexes, prior pending bytes outside intended edits, unchanged qualification records and all 249 original inputs. Only the new optimization files, requested policy revisions and Quickstart link changed. No original test was removed or consolidated. The full-run evidence covers this Asus host and pinned configuration only. No claim of OptiPlex resolution, effective network isolation, promotion or completed M11 qualification.

## OpenSpec Verify — 2026-12-31

| Dimension | Result |
|---|---|
| Completeness | 5/5 planning artifacts, 15/15 tasks, 4 added requirements |
| Correctness | 4/4 requirements and 7/7 scenarios covered |
| Coherence | Reviewed design, policy revision and project conventions. Runner remains opt-in and separate from production code. |

- Full-suite equivalence — scripts/run_framework_tests.py:44–86 and 353–399 check selection, source, collection and phases. The frozen inventory and phase tests exercise missing, duplicate and changed cases. Independent readback matched all 1,848 original cases plus 25 new ones in each full run.
- Independent execution — scripts/run_framework_tests.py:128–253 bounds workers and isolates resources. Both recorded plans assigned 20 modules exclusively, including authority admission and observation cancellation, and partitioned the other 192 across six workers. Reordered scheduling, timeout and isolation tests passed.
- Durable outcomes — scripts/run_framework_tests.py:90–125 and 206–223 record and check phase evidence. The crash test retained the initial traceback and detected the unfinished case.
- Performance — scripts/run_framework_tests.py:255–269 and 402–443 check both trials. The frozen policy tests covered equality, overflow and mismatched policy. Fresh --review of the pinned pair exited 0. Independent readback confirmed 5,619 passing phases per run and elapsed times 889.0601113 and 866.3060470 seconds.

Re-ran the two runner test modules with the M11 interpreter and a fresh private base. All 25 passed in 14.48 s. Reused the original timed evidence without initiating additional benchmarks. Strict change validation and git diff --check passed. No critical issues, warnings or skipped checks for this change. Ready for sync and archive. This review does not establish network isolation, OptiPlex acceptance or release readiness.
