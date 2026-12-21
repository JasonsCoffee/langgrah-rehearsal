# M01 compatibility verification

## Scope and freeze

The private preservation check (uv run python ../guard.py, exit 0) revalidated 11 original worktrees, 39 pending files, the start, pin and mapping digests recorded by preserve-framework-baseline, 484 matching clean files, bundles and restoration boundaries. Expected changes since capture are the authorized preservation worktree and published ref at 3aa5828, and the isolated compatibility worktree. No pending edits selected. Roll back by reconstructing d7a76f59ff0a8a84d456b3339efc1c82d923c9fd with the preserved design pin. Do not roll back usage.

uv run pytest -q tests/test_framework_compatibility.py --tb=short exited 1 before implementation. Three checks of existing behavior passed. Seven setup errors identified the missing framework_compatibility module. The complete new cycle freeze is SHA-256 over raw bytes.

- tests/test_framework_compatibility.py BC3AD9DCC0FA39264E5EE26272D414834F0ACB5758B674D4C9BB612348670905
- tests/fixtures/framework_compatibility/manifest.json 38b4844ce654a5a23b3a63c10cff80e1da14cbf15d280b14bd19e02abce112f5

Existing tests and fixtures remain pinned to the source preservation commit. No credential, live provider, engine or new package is required. The candidate commit is separately authorized for local reproduction only.

## Reference and candidate scope

uv run pytest -q tests/test_framework_compatibility.py -k replay passed one selected case. From the preserved clean checkout, run the pinned environment's python -I -B <runner> d7a76f59ff0a8a84d456b3339efc1c82d923c9fd <fresh-private-output>. Exit 0. The runner checks HEAD, source tree b508e5436008bb3d63af8e327bb7a7c57b5ba578 and the imported model_calls path. The reference stayed clean. No optimization preceded measurement.

| Synthetic case | Outcome | Calls | Repairs | Confirmed input/output | Held input/output |
| --- | --- | ---: | ---: | --- | --- |
| Clean | Pass | 1 | 0 | 66/6 | 0/0 |
| Local diagnostic | Pass | 2 | 1 | 148/13 | 0/0 |
| Oversized | Blocked before dispatch | 0 | 0 | 0/0 | 0/0 |
| Interrupted | Reconciliation required | 1 | 0 | 0/0 | 1090/32 |
| Visual revision | Pass | 2 | 1 | 161/22 | 0/0 |

Synthetic counts use UTF-8 bytes. The visual case compares a meter style token, without rendering. There are no actual provider receipts or savings claims. Same command against 3aa5828 with the new external runner produced identical JSON. The baseline classifier conservatively deferred the sole right-only commit 3aa5828 for review. Its ten paths are exclusively the authorized preservation tool, tests and OpenSpec records. Include that parent only. Preserve the prior dispositions of all 82 historical commits and pending layers. git diff --exit-code d7a76f5 HEAD -- src docs/decisions.md exited 0.

## Inline reviews

Specification self-review mapped the reference and changed pins to the five-case replay, portability and faults to the adapter, import scan, model failures, stale worker and historical hash checks, and I1–I3 to receipt rejection, native cache reuse, rollback, interrupted completion, repeated migration and history inspection. No runtime resume or delivery permission follows from this fixture. The independent checkout and missing-evidence gates remain pending until the final report.

Quality self-review found that the initial CLI relied on the injected transport for isolation and checked only the fixture pin. Added explicit network denial and a separate frozen test digest check. The rehearsal intentionally accepts only the two proven synthetic receipt shapes. Any broader conversion needs separate review. uv run pytest -q tests/test_framework_compatibility.py passed ten tests before and after refactoring. All existing files under src and prior tests were retained. No dependency added.
