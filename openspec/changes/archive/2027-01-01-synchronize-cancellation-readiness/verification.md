# Synchronize cancellation readiness — Apply evidence

## 1.1 Original inputs

OpenSpec list, status and Apply instructions returned exit 0 in the M11
worktree. The superpowers plan opened with 0/13 tasks. The private
inventory records HEAD, index and pending files for 24 checkouts plus
all tracked M11 files. All 14 pending files were untracked and backed
up byte for byte. Eight belong to qualification and six to this change.
No staged or modified tracked files. Commands included
`git status --porcelain -uall`, `git ls-files -s`,
`git worktree list --porcelain` and
`git show dfc81ee:tests/test_production_observation_cancel.py`.
The inventory and comparison script exited 0.

| Input | Identity |
|---|---|
| HEAD | dfc81ee6da0e73597e287ff80cd1406e1d630a47 |
| SHA-256 of Git index entries | f2f6a3ec20879c81e29ba5107672cff538d67592b84282efd4c96d1524ad2d37 |
| Private starting inventory | b982ffd9ba7046c3e726b71a7689dba1b9168b29e1f2de81a698768cca91a9aa |
| Observation test, identical to HEAD | c79a9dd8d9e009c5a0fca26398ef548ee7710f0da8976c9559a600cc3ced16aa |
| Sorted original IDs | efe7bfd9546001c9b99e22c9e64206ca6b4f3ef667f33a6f7545877366b91e3d |
| framework_test_inventory.json bytes | 55d7c9f0c86cf086575a19e640d90b5f9c32688f29d086462b4f1804c8d0f2eb |
| Canonical MANIFEST | 1f81f26d7ba8351838c3f94c81d67218cfca0d39fbfe7726936fdd1f34598662 |
| run_framework_tests.py bytes | fd35b8d775ad7e408d2b04c106653a8815d4d695a60bcc4f39909a6417973df3 |
| RETURN-6.md | f8da2b0df4f22e5207d7beac7404649dd25ecd7d1a0de937ae47511809585472 |
| RETURN-7.json | 221d6b85ea47718c34117afe914a52938558b7e41c76cd370c61d379af9332bf |

The test definitions match the pinned module ID digest.

- `tests/test_production_observation_cancel.py::test_cancel_during_coding_joins_workers_and_prevents_integration`
- `tests/test_production_observation_cancel.py::test_cancel_during_verification_preserves_evidence_without_new_coding`
- `tests/test_production_observation_cancel.py::test_progress_and_heartbeat_continue_during_blocking_verification`

RETURN-6 records the line 56 wait failure before cancellation. Its
22.800 s call includes the executor join. RETURN-7 measures wall time
from first progress to coding at 3.322 s, plan at 4.757 s and first
guard at 5.938 s. These records do not directly measure callback
entry or the wait origin. Four evidence files, no cancellation and
human review agree with the design. The prior controlled Asus delay
reproduced a premature timeout. It is separate from this cycle's RED.

## 1.2 Owner decision

The owner approved synchronization-only changes to the three tests in
tests/test_production_observation_cancel.py, the new test-only helper
and regression module, the reviewed inventory transition and refreeze.
Limits in seconds are 30 for readiness, 45 per parked callback, 30 for
completion and 120 per supervised case. Preserve original IDs, heartbeat
timing, evidence, join, unchanged integration, cancellation, no further
coding and the shared worker barrier. Only inventory pins may change in
scripts/framework_test_inventory.json and scripts/run_framework_tests.py.
No production change, new dependency, full run or network probe.

## 1.3 RED

Ran `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py -k delayed`
with fresh private basetemp and cache provider disabled. Exit 1, one
failure in 17.06 s. Delaying only first unit creation by 3.2 s caused
the original line 56 entered.wait(3) assertion to fail. No cancellation
record, outcome awaiting_human_review. The original fixture digest still
matched. Retained the original test driver, receipt and output privately.

## 1.4 Independent acceptance freeze

tests/test_cancellation_readiness.py SHA-256 D45375397DA1938A978C51C4BD81E75B274CA3D2F6F74D4871CEC7268F36FABE verified against its
private copy. The delayed case retains the 3.2 s fault and now invokes
the same scenario body in the supervised boundary. Additional controls
cover staggered and invalid arrivals, missing participants, early return,
exceptions, parked and completion timeout, cleanup, watchdog and drift.

## 1.5 Successor freeze

Observation module SHA-256 818F69996C87F433CCFE449CF5E68FAEF7E66E707A939D129C08DC975C21C6FE. Readback confirmed the same three
definition IDs and the independent test freeze. Manual comparison
preserves both cancelled outcomes, integration HEAD, green-only calls,
final executor outcome, no new coding on verifier cancellation, retained
evidence and the complete heartbeat checks. Requires both distinct green
calls. The five-second fixture barrier remains untouched. The helper
was absent when the private freeze was written.

## 2.1 Readiness

Ran `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py -k "delayed or arrival"`.
Exit 0, six passed, six intentionally deselected. Both expected green
workers reached the gate despite delayed startup. Staggered entry and
invalid or absent participants exercised the condition and failure paths.
All three private freeze hashes matched.

## 2.2 GREEN

Ran `uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py`.
Exit 0, 15 passed in 38.93 s. This covers the original three cases and
12 acceptance cases including the delayed regression and short watchdog
termination. The three test hashes passed fresh readback.

## Approved test authoring correction

Git diff --check reported a trailing carriage return. With explicit owner approval, removed only the final CR in each frozen test. Both originals and the first freeze are retained. Python AST dumps including source positions matched before and after. New SHA-256 values follow.

- tests/test_cancellation_readiness.py fc8a04065d6ec89bf015e8b70126d42562f0ab21e95a13ab59f69e892566a34d
- tests/test_production_observation_cancel.py 9091d82a7d4c95eab58d67147cf1b62fb904b5de65337b267e441e5a16c8a50c

## 2.3 Inventory transition

After refreeze the two-module check passed 15/15 in 31.27 s, exit 0.
Added a child completion marker to detect early zero exits before pinning.
Helper SHA-256 12ea0eed5d18db17b51e392578d78be79b81aee825676bd9fbd06a9326897a71.
Canonical inventory da369c72ef80f1b784034f805bbc755e4ec6a98eae956926f0bda86905d30a6f.
The new 251-file inventory retains 248 original file pins and all 210
module ID digests. Only the three affected inventory entries use LF in
the historical CRLF file, avoiding unrelated line changes. The runner
diff changes MANIFEST alone. Independent runner.inputs checks exited
0 before and after disposable controls. Rejected the old manifest,
old observation fixture and each corrupt addition. No cost change.

## 2.4 Focused workflow

Updated docs/framework-test-execution.md with the freeze transition,
test commands, exact bounds and failure handling. Verified the first
command again after the final helper marker, exit 0, 15 passed in
31.37 s. The extended command names the four modules reviewed below.
The runner still uses six workers and the asus-20m-v2 two-run limit of
1,200 seconds per complete invocation. No performance claim.

## 3.1 Specification self-review

This is a test tooling change. No graph discovery, live services, Unity
or full execution are required for this correction. No milestone claim.
Ran `uv run --offline --no-sync pytest --collect-only -q` with a new
private basetemp. Exit 0, 1,885 distinct IDs in 4.10 s. Compared to
the v2 collection digest 87e06f47305dc3a31d3a566cc22795bbc9353b82d3b2fa72b3e745caa4b5b775.

| Scenario | Observation |
|---|---|
| New case | All 1,873 retained, exactly 12 new. Original 1,848 still match all 210 module pins. |
| Counts conceal loss | Runner rejected an omitted ID and an equal-count duplicate replacement. |
| Concurrent work | Runner schedule identified 21 exclusive modules and 192 costed modules across six groups. |
| Cancellation and admission | Both observation modules and test_authority_dispatch.py are exclusive. Barrier and admission unchanged. |
| Reviewed replacement | Owner-approved fixture freeze, old and corrupted files rejected in copies. |
| Slow preparation | Delayed and staggered tests pass. Exact pair, cancellation and integration checks preserved. |
| Verification interruption | Cancellation, no coding and retained verifier evidence passed on Asus. |
| Heartbeat | Stage, HEAD, attempts, increasing sequence and cessation passed. |
| Invalid readiness | Missing, foreign, duplicate and wrong-stage controls rejected with release. |
| Failure or stall | Premature return, original exception, secondary cleanup, parked timeout, completion timeout and watchdog exercised. |

No spec deviation found. Scheduling and identity checks do not establish
full execution or a new performance result. See section 3.3 for B evidence.

## 3.2 Quality self-review

Reviewed the condition lock, failure notification before pool join,
finally release, secondary error notes, worker and verifier checks and
outer deadline. The child uses an owned Windows job or a separate POSIX
session. The real coding pool joins before returning. No observation
Python processes remained after the supervised check. The four successful
case logs contained the completion marker. A private empty child exiting
zero was rejected for a missing marker. The marker addresses a potential
false pass on premature process exit. The approved LF correction resolved
the test whitespace finding.

The isolated child calls three pytest fixture factories directly.
Confirmed their signatures and lack of yield or teardown hooks. Revisit
this binding if the shared fixtures grow finalizers. Preserve short
private basetemp paths and keep raw logs on each host. No outstanding
blocking issue in this inline review. Source, shared fixtures and
scheduling cost table showed no Git diff. No third-party dependency,
runtime state, model request or network configuration change.

## 3.3 Independent focused evidence

Asus ran the following under uv 0.13.9, CPython 3.12.16 and pytest 9.2.0
in the pinned M11 environment. Each test invocation in this record used
a fresh private basetemp and PYTEST_ADDOPTS=-p no:cacheprovider.

```powershell
uv run --offline --no-sync pytest -q tests/test_cancellation_readiness.py tests/test_production_observation_cancel.py tests/test_framework_test_execution.py tests/test_framework_test_budget.py --basetemp "$base"
```

Asus exited 0 with 40 passes in 42.90 s, no warnings or stderr, four
child completion markers and the intended watchdog termination marker.
The private Asus command and observation index has SHA-256
`d5119119a140f90c15a3bd52dcbc2a22d7a4aa23b564cd6be656ee3de3edcd24`.
The redacted handoff uses six reviewed files over dfc81ee. Its extracted
base and overlay checks passed in a separate disposable detached clone
with 1,164 and 1,166 files. This local packaging check cannot count as B.

- ZIP SHA-256 `67a91e69c2a41001924fd3c429dbc8b5c9728550be6bea0c909a5d4dde4f6e03`
- SHA256.json digest `95c83e4a1bc03871f6590da25a1073922858bac2c8425cb2c196799e22ec606a`

OptiPlex reported one independent offline attempt on 2027-01-01 UTC.
The test and supervisor exits were 0, with empty stderr, no failures,
skips, errors, warnings, retries or surviving jobs. Pytest took 81.94 s
and the supervisor took 85.56 s. B disabled external plugin autoload.
This comparison covers focused outcomes only.

| Module | Asus passes | OptiPlex passes |
|---|---:|---:|
| test_cancellation_readiness.py | 12 | 12 |
| test_production_observation_cancel.py | 3 | 3 |
| test_framework_test_execution.py | 22 | 22 |
| test_framework_test_budget.py | 3 | 3 |
| Total | 40 | 40 |

B verified 1,164 base files and 1,166 overlay files before and after.
Both cancellation scenarios reached their postconditions. Both hosts
recorded four observation completions and watchdog termination. Each
reported the intended crash (17), timeout (124) and two isolated worker
successes (0). No prior failure was removed or counted toward a pass.

Local readback matched the report's base commit and both package hashes,
all nine manifest entries, all six current payload files, the refrozen
test hashes, module totals and 58 retained Asus inventory entries.
OptiPlex evidence is report-based. Its 883 private files were retained
on B and were not independently reopened on A.

- RETURN-8.md SHA-256 `dbfd9ef3023e7325f2dad76eea03d9916653b4f1fa80bb62f53bbfe086d55b46`
- Reported OptiPlex inventory SHA-256 `48830eb69cce18b4f217171068ba7a48df7cd146b70de93d2f470682d5a9d3a2`

## 3.4 Interim checks before B

The pinned local OpenSpec CLI validated synchronize-cancellation-readiness
with --strict and validate --all --strict passed 31/31. Both exited 0.
git diff --check and the independent pending-file scan passed. The 24
worktrees retained their original HEAD and index inventories. Outside the
six payload files only this record and completion marks changed. Recheck
after B. No complete suite, hardening, qualification or release decision.

## Final Apply checks after RETURN-8

On 2027-01-01 the following commands exited 0 in the M11 worktree
using the installed project CLI with offline mode and dependency
reinstallation disabled.

- `pnpm exec openspec validate synchronize-cancellation-readiness --strict` passed.
- `pnpm exec openspec validate --all --strict` passed 31/31.
- `git diff --check` found no whitespace errors.

Reviewed tracked and untracked paths and compared all 24 checkout
inventories with the saved baseline. All heads and index entries match.
Only this change's tasks and verification records were updated for the
return review. The six tested files remain byte-identical to the kit.
The separate qualification change and all earlier evidence are preserved.

The correction meets its focused acceptance criteria. No outstanding
Apply findings. This review used retained results and ran no tests,
network probes or graph services. It grants no full-run, qualification,
hardening, promotion or delivery authority. OpenSpec Verify remains
a separate step.

## OpenSpec Verify 2027-01-01

| Dimension | Result |
|---|---|
| Completeness | 13/13 tasks, five planning artifacts and three delta requirements |
| Correctness | Two modified and one added requirement, all ten scenarios covered |
| Coherence | Design and code patterns reviewed, no deviations identified |

Full-suite equivalence and independent offline execution map to
scripts/run_framework_tests.py lines 49-75 and 225-250, the reviewed
manifest, and tests/test_cancellation_readiness.py line 143. In-flight
synchronization maps to tests/cancellation_readiness.py lines 17-166
and tests/test_production_observation_cancel.py lines 10-78. The
scenario table in section 3.1 covers the original and added cases.
Rechecked the six files against the independently tested package, all
58 indexed Asus records, both freezes and RETURN-8. Reused focused
evidence for the unchanged payload. B raw logs remain private on B.

No critical findings, warnings or suggestions. All change checks
passed. Ready for archive. These results cover the correction only.
A new commit requires separate qualification evidence.
