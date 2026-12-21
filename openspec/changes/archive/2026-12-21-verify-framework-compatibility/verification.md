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

## Candidate reproduction and M01 decision

Authorized local commit b37fd49ccc3466ab216b536b9ef113c50be6bbce was reproduced from git bundle create <private-bundle> HEAD. Each git clone --no-checkout -q <private-bundle> <fresh-checkout> followed by git checkout -q --detach <candidate> used independent objects, no alternates. git rev-parse HEAD gave that exact commit and git status --porcelain was empty before and after both runs. The final two task records and this report follow the candidate.

Both checkouts returned exit 0 for each of the following checks.

- UV_OFFLINE=1, UV_LINK_MODE=copy, uv sync --frozen and pnpm install --offline --frozen-lockfile --package-import-method=copy. OpenSpec 2.0.0 installed before test collection.
- pnpm exec openspec validate --all --strict passed five specs and one change. uv run python ../docs.py checked 66 local links and anchors, policy D-30 through D-32, absence of pending D-33, frozen hashes and graph registration. The private checker resolves relative links in HANDOFF.md, QUICKSTART.md, docs/README.md and docs/storage-compatibility.md.
- python -I -B scripts/framework_compatibility.py <candidate> <fresh-private-output> returned no gaps. Both results and the final runner against the preserved reference matched the original simulation, SHA-256 f584e0f3555e1b8fff00ff28adc081b2205b491daecf88ea498105815b40fcd5 over captured JSON output.
- python -I -B ../extra.py <fresh-private-output> reopened five synthetic evidence files, checked changed candidate and missing capability, restored an interrupted copy and compared two conversions and completed-output replay. Both completion records hashed to f1603de1aacb050d7b4650b14d817b4bfae608df6a8fd909a0d6afa836342879. Confirmed and pending totals stayed 1033/38.
- uv run pytest -q passed 752 tests in each checkout with zero skips, in 1056.10 and 1056.09 seconds. Each emitted the existing collection warning for the TestResult dataclass from src/unity_coder/core/evidence.py line 24 imported by tests/test_human_review.py. The runs used fresh private pytest roots with credentials removed, synthetic transports and no live engine.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> served unity_coder on both local servers. POST /assistants/search returned HTTP 200 in each. Both probe drivers exited 0 after deliberately stopping their own server trees.

The final uv run python ../guard.py and git bundle verify ../start.bundle succeeded. The private guard rehashes the three preservation records, all payloads and both clean trees, and rechecks the original heads, logical indexes, raw pending files and branch map excluding the explicitly created branches. pnpm exec openspec validate verify-framework-compatibility --strict passed.

| Criteria | Assessment |
| --- | --- |
| ARC-001 | Met. Synthetic audio adapter, case-sensitive distinction, insensitive collision, generated exemption, protected path and core import checks passed. |
| ARC-003, G1, G2, G4 | Met. Reviewed mapping retained, no pending source integrated, original manifests matched, rollback verified. Private evidence stayed external. |
| G3 | Met. The same candidate reproduced all checks in two independent clean checkouts. |
| ARC-004, I1 | Met for the published matrix. Legacy and current native cache records worked. Future, truncated and corrupt fixtures were rejected without conversion. No general live migration is claimed. |
| I2 | Met. Hash-verified restoration and repeatable conversion preserved the cycle, ledger, grants, links and unresolved hold with no dispatch. |
| I3 | Met. Archived synthetic identities resolved while altered evidence or incompatible current state could not authorize resume or delivery. |
| H1 | Met. The offline suites exercised the failure matrix including malformed, interrupted, over-budget, corrupt, stale, forged and overlapping inputs. The focused gate detected no unauthorized writes or external calls. |
| J1 | Met. Five pinned synthetic cases matched before and after, including expected stops. No real provider usage is inferred. |

M01 engineering checks are complete for this candidate. Canonical promotion, live migration, further policy changes and delivery are outside this decision.

## OpenSpec Verify

| Dimension | Result |
| --- | --- |
| Completeness | All five artifacts readable, 14/14 tasks complete, six added requirements accounted for. |
| Correctness | All six requirements mapped and 12 scenarios checked using the focused suite and reproduction records. |
| Coherence | The offline runner, frozen fixtures, adapter boundary and copy-only migration match the design. No production changes or new authority. |

The implementation and test line references below refer to scripts/framework_compatibility.py and tests/test_framework_compatibility.py at candidate b37fd49.

- Frozen reference and missing inputs. Runner lines 21–145, tests 70–78. All five simulated outcomes matched the preserved reference. A deliberate CLI request for the reference commit from the candidate checkout exited 1 with missing evidence before creating output.
- Portability and faults. Runner lines 41–103 and 127–130, tests 26–62 and 80–165. Audio path policies, protected output, network and write checks, malformed responses, budget stops, stale results and altered evidence were exercised.
- Storage compatibility. docs/storage-compatibility.md, runner lines 164–224 and tests 158–192. The two documented fixture shapes passed native reuse. Damaged and future inputs were rejected.
- Reversible migration. Runner lines 186–224, tests 167–192. Interrupted recovery and repeated conversion preserved the original and accounting. The independent completion record digests matched.
- Historical authority. Runner lines 147–157, tests 142–155 and the recorded archive reopening drill. History remained inspectable without enabling resume or delivery.
- Reproduction and withholding acceptance. Runner lines 105–145 and the candidate reproduction section above. Both clean checkout heads matched the candidate, both saved suite logs showed 752 passes, and both accounting files matched the reference. Final acceptance is a workflow decision requiring the independent checks, not a permission issued by the runner.

Fresh uv run pytest -q tests/test_framework_compatibility.py passed all ten tests. The private documentation and preservation checks, Git rollback bundle verification and strict change validation passed. The two full suites were reviewed from the recorded candidate runs. Their existing TestResult collection warning remains outside this change. No critical findings, warnings or skipped checks in this OpenSpec review. Ready for archive within the stated offline scope.
