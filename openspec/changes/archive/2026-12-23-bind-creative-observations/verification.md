# Apply verification for bind-creative-observations

M07 codex/index-production-assets. Private snapshot of 19 worktrees recorded HEAD, index and pending hashes. git status --short --untracked-files=all returned 62 entries here. Verified the original 184-file freeze against archive/2026-12-23-authorize-creative-tools/test-freeze.json. Saved 24 private file hashes including both frames and creative history. Do not migrate or overwrite those records.

| Scenario | Independent fact and verification |
| --- | --- |
| Distinguish modes | Compare the actual inspection, CLI batch or live log, or launched player against the operation before receipt creation. |
| Select operation | Retain CLI precedence and managed extension controls in tests/test_unity_creative_tools.py. |
| Foreign capture | Compare project, process, candidate and assigned session. Test mismatched session and replay. |
| Matching results | Check each mode, private output pin, reload and exact bytes through tests/test_creative_observations.py and the live harness. |
| Relabel frame | Present a player result to a live request before issue. |
| Substitute output | Replace frame contents with batch bytes and swap roles within an execution. |
| Substitute version | Change reported version or pinned environment independently. |
| Reopen incomplete evidence | Reject failed, missing, duplicate, stale and changed evidence. Preserve approved historical reads. |

Producer trace. scripts/verify_creative_tools.py observation currently calls adapters/unity/creative_tools.observe with the same session twice. It copies request facts and hashes submitted bytes. core/creative_tools.verify checks only internal consistency. The script's sourcing and review paths read receipts directly. Both must use trusted retrieval before consuming content.

## RED and freeze

uv run pytest --collect-only -q tests/test_creative_observations.py exited 0 with 12 tests. uv run pytest -q tests/test_creative_observations.py exited 1 twice, including after adding the process replay control before freeze. Five controls passed (four modes and foreign rejection). Mode, substituted bytes, nonempty wrong version and missing independent evidence all failed to raise. The other three failures involved new interfaces and are excluded from behavioral RED. Freeze includes all of tests/ and conftest.py.

## Implementation evidence

Base 3c270db32e198f52d49a4c8d12617d3011a51704 with the preserved pending M07 changes. SHA-256 of this correction is 92aa444190e9d50f296f8fe4251da40cf592f2d6214a752dd16105b82e613624. Hash the UTF-8 sequence of lowercase SHA-256, two spaces, relative path and LF for each of these files in order.

- docs/creative-tools.md
- scripts/creative_fixture/Editor/CreativeFixture.cs
- scripts/creative_fixture/Preview.cs
- scripts/verify_creative_tools.py
- src/unity_coder/adapters/unity/creative_tools.py
- src/unity_coder/core/creative_tools.py
- tests/test_creative_observations.py

Freeze SHA-256 aa77b8f5622b1d4657732f83eb3ce4acfe788da796ba557141f45c4db8d43469 over test-freeze.json. All 185 entries matched after implementation. Preserve previous assertions. Python 3.12.16, UV_OFFLINE=1 with fresh external short pytest bases, short tracebacks and cache provider disabled. The following exited 0.

- uv run pytest -q tests/test_creative_observations.py -k core passed 1.
- uv run pytest -q tests/test_creative_observations.py tests/test_unity_creative_tools.py passed 15 twice.
- uv run python scripts/verify_creative_tools.py --help listed replay and both frame options.
- uv run pytest -q -k "creative or asset or unity_cli" passed 93 after refactoring.

## Live TOL-004 evidence

The archived first-frame digest was computed after production. Reusing it alone could not prove execution. Used a fresh disposable project under the existing operator approval with no transfer or paid requests. Windows x64, Unity CLI 1.0.1 and Editor 6000.7.0f1. Local deterministic Python and Node variants only. Eligible original reuse required zero generation calls. Exploration used two local generators, zero model tokens. No new creative decisions were requested or recorded.

Ran uv run python scripts/verify_creative_tools.py observation, then replay and sourcing as separate invocations of the same command with the corresponding case. All exited 0. Candidate 6c8ec86e1010d0118c281404c3875a010eb7b5b16c9af3999d9d930d1bc8a806. Private execution record SHA-256 78eaf74651b41e0210da04ae00b2b14a8b81da5e5a25bfa930782b5962727557. Independent host records live outside the output tree. The caller must protect the operator directory. The program checks directory separation and does not configure OS access controls.

| Mode | Session | Output SHA-256 |
| --- | --- | --- |
| Offline inspection | db89b8e32c6e44fca8095a0e8683d710 | 65d4889169a2090f9276b881c16023c4071a2e6d600f79ef40fbc2229741cc5a |
| Batch PID 9728 | 2dd1f64a30934c9b9cc3e8117ce776ac | 8708e7656c168ee33c9ebb4b0c42a49079618726a8d7b435fcca8bb03873f932 |
| Live Editor PID 28256 | 1bff7d43f4aa40e2b1faad05835608fd | e8602976dd50c1874ed197e0d437ff309829c3904759b2b5d709b16f93537348 |
| Player PID 7284 initial | b54af6bc8d5c4cd5a47dd015e0de33ce | 60e05f5d8c775fd197b317627920167195d45a3fa45aa380edfd82ac86d97d4e |
| Player PID 7284 replacement | b54af6bc8d5c4cd5a47dd015e0de33ce | 5b28153da847daaf34073f3441d8be7bfc4aac59e229dde9854bfa82c704d112 |

All eight outputs replayed, including the saved scene and two distinct alpha outputs. Unrelated identities were rejected for each. The Unity CLI build succeeded despite an ignored licensing diagnostic. Live Editor shutdown logged JobTempAlloc warnings as in the original run. No system or licensing changes. The live process started before the final removal of a duplicate snapshot write and confinement of the host record path. Final code replayed the resulting records and reran focused tests.

## Inline specification review

All eight scenarios above were checked. On isolated copies, a valid player frame passed. Changing only the request mode to live, submitting batch report bytes as the frame, changing the claimed version, using a foreign identity or swapping the prior frame each failed before issue. A rewritten output failed at consumption even with a newly matching receipt hash. No new review history appeared. Fresh-process comparison reads preserved the two original decisions, four worker refusals and HUD and Menu stale status. All 24 original private file hashes matched. Byte-identical frames from this run confer no new approval.

## Inline code quality review

Core keeps consistency checks separate from authority to consume. The Unity adapter requires exactly one trusted execution result and compares both session and process. The host uses a unique preassigned launch per mode, validates the reported project, candidate, version, observed mode and launch, and checks CLI logs or the launched player PID. The player supplies two separate frame hashes. Consumption verifies the same bytes it returns. The trusted host remains responsible for selecting the current run and protecting source records.

An additional isolated review probe denied a missing book, different root, duplicate row, missing row, unknown schema, stale launch, changed version, unsuccessful diagnostics and rewritten frame plus receipt for either role. No history was created. I1 and I3 preserve legacy inspection while denying unbound eligibility. No history migration was introduced for I2. New schema 1 records are required for new evidence. No change to CLI preference, scheduling, budget limits or authorization. No blocking findings in self-review.

## Final Apply disposition

- H1 and H2. uv sync --frozen exited 0 with 93 packages checked. uv run pytest -q exited 0 with 1,239 passed in 1375.19 seconds. Tests run offline independently of the live harness. Existing lease, interruption, recovery, historical and asset regressions passed. The focused rerun covered the final helper refactor.
- H3. uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port> listed unity_coder via local assistants search (HTTP 200). Stopped only the verification process tree. See the separate actual observation and negative probes above.
- pnpm exec openspec validate bind-creative-observations --strict, strict validation of all 18 items and git diff --check passed. Post-run freeze, seven-file correction digest and old evidence hashes matched. Checked all 19 worktrees. The other 18 retained HEAD, index and pending hashes. M07 retained HEAD, index and every unrelated pending file. Updated only the correction checklist, report, freeze, focused test and listed creative tool files in place.
- W1 resolved at Apply. TOL-004 now rejects the pre-issuance substitutions and revalidates retrieved outputs. E3 and E4 coverage is limited to this observation boundary. KNW-003, KNW-004, VER-002, VER-003, ART-001, TOL-003 and E1/E2 retain their prior M07 evidence. No replacement approvals, release authority, commit or push. Separate formal Verify, sync and archive remain pending.
