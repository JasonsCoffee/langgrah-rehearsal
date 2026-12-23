# Apply evidence for authorize-creative-tools

M07 at 3c270db32e198f52d49a4c8d12617d3011a51704 plus pending work. Private starting manifest covers all worktrees, index entries and pending paths. The previous 177 test files matched the W1 freeze.

| Requirement and cases | Independent checks | Additional gate |
| --- | --- | --- |
| Inherit, explore, resolve | tests/test_creative_baselines.py | VER-002, E2 human preview |
| Reject replacement, promote, bound impact | tests/test_creative_baselines.py | VER-003, E2 human impact review |
| Reuse and adapt | tests/test_creative_sourcing.py and asset regressions | ART-001 live, KNW-003/004 and E1 offline |
| Missing variant, alternative provider, changed authority | tests/test_creative_tools.py and tests/test_creative_sourcing.py | ART-001 two actual outputs and target imports |
| Prefer supported operations, enforce limits | tests/test_creative_isolation.py | TOL-003 isolated transform and denials |
| Match mode, route and session | tests/test_unity_creative_tools.py | TOL-004 four live observations and wrong-session refusal |

The owner approved two deterministic local generators, a disposable Unity project and player, and a project-local managed extension for CLI gaps only. No paid or external generation. Unity CLI 1.0.1 and Node v24.22.3 are discoverable. Use the existing Node WebAssembly runtime with bounded guest memory, no ambient capabilities and a host deadline. No new package. Approvals of direction and comparator remain separate. Live checks pending.

## Test authoring

Offline uv sync --frozen exited 0. With PYTEST_ADDOPTS selecting a unique short forward-slash external base and disabling the cache, uv run pytest -q -k asset passed 49 tests (exit 0). The initial default temporary directory run was unresponsive. Collection of all creative files succeeded before implementation. uv run python -m json.tool tests/fixtures/creative_tools.json exited 0.

RED on uv run pytest -q -k creative (exit 1) showed that the existing candidate-only session check accepted another process on the same revision. Matching identity was the positive control. Inventory reuse, adaptation and missing selection passed. Sixteen other cases lacked proposed modules and do not constitute behavioral failure evidence. The freeze includes conftest.py and all tests and fixtures in test-freeze.json.

## Progress and regression results

All commands below exited 0 except where specified. The initial default-base asset run was stopped after the isolated rerun passed. All subsequent pytest runs used separate private short bases, no cache and short tracebacks.

- uv run pytest -q tests/test_creative_baselines.py -k inheritance passed 2, then the whole file passed 3.
- uv run pytest -q tests/test_creative_tools.py tests/test_asset_authorization.py initially failed 1 of 20 (exit 1). Replay was already deferred by the scheduler. The host now translates that deferral to a denial without dropping the original claim. Rerun passed 20.
- uv run pytest -q tests/test_creative_sourcing.py passed 4. uv run pytest -q tests/test_creative_isolation.py passed 6. uv run pytest -q tests/test_unity_creative_tools.py tests/test_unity_cli.py passed 14, repeated after the Windows launch correction.
- uv run pytest -q -k "creative or asset or unity_cli" passed 81. Freeze SHA-256 5b0b215584c0f8d9bf9cf05716e29d5d964609cc45ad8f36849091ae739e1d7b. uv sync --frozen checked 93 packages. uv run pytest -q passed 1,227 in 1478.34s before the live-only corrections. H1 and H2 include the existing interruption, lease, authority, budget and recovery tests.
- H3 discovery via uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port> returned HTTP 200 from the local assistants search with unity_coder. Stopped only the spawned verification tree.

## Live evidence

Run uv run python scripts/verify_creative_tools.py with each case below under CREATIVE_PRIVATE. Windows x64, Unity CLI 1.0.1, Editor 6000.7.0f1, local original synthetic inputs only. Preserve private logs and outputs. Local ledger recorded zero model tokens. Three separate observation attempts generated two bounded exploration variants each. No model calls or paid providers.

- isolation passed twice. Node v24.22.3 WebAssembly changed 41 to 42. Valid modules requesting write, process and network imports were denied at link policy before any host access. Memory growth failed at one page. The infinite loop was terminated at two seconds. Protected SHA-256 remained 4ccce59bc8ec6680263d9eb7275ef8697dc500ae362416108abccfeb98171c1e. TOL-003 applies to this restricted guest format only.
- observation attempt A exited 1 when Windows rejected the CLI wait option. B verified four modes but its startup frame was blank. Do not accept that image. C waits for splash completion, checks colors and produces two comparison frames. CLI run performs fixture-specific imports in batch, open invokes the dedicated non-batch scene edit, build targets StandaloneWindows64. No interactive fallback or external session was used.
- sourcing passed on B and C. Eligible original selected with zero calls and the restricted alternative excluded. Adaptation lacked rights for the larger target. Python mint SHA-256 968e730826b0812df6025d4a360f4bfc7316f1330a87ba113cd1c2402d1d5a0d and Node amber 8152cfa6682cc9e383b01dc01b39dc188cb31d8011643a563e07d27c9092bc21 passed independent PNG, color, RGBA8, 64 square, whole slice, source and actual sprite checks. Compared all imported alpha samples after converting bottom-first rows to PNG order.

## Candidate and inline reviews

Framework candidate SHA-256 55406ba1ad261e9fd7645af2a3a27f829598ae644f13e3606a26e00e8ffa6114 covers the 17 new creative files under src, scripts, tests and docs. Hash the sorted repository-relative paths containing creative from the untracked inventory at Apply, concatenating each lowercase SHA-256, two spaces, path and LF. The separate Unity candidate is 812d46909b69228dcc41fbf3d82a90a080a75643f6829e0699f2319b6576d68d. Pin it together with the input snapshot and capture hashes below.

### Specification compliance (self-review)

The six requirements map to the frozen cases above. Reuse and adaptation carry the original Library selection, including ambiguous decisions and exclusion reasons. Unstable authorization stops later effects. Revision-specific direction and promotion use separate human decisions. Human verification is recorded separately below. Isolation uses no ambient guest imports. Four distinct modes passed on C with CLI launch and private fixture-specific Editor and player observations. Foreign identity on the same candidate was rejected.

| Mode | Process or input | SHA-256 |
| --- | --- | --- |
| Offline | snapshot | 3bdc4af7756c3fbe2e4c2f287e5a0658998e8623777224c0be73b1e746035177 |
| Batch | 15380 | ca9c0fa12bb50ecd79b5c7c2f13582c09ec04f11d309a9de7149260d981c41ed |
| Editor | 23444 | 0ae633aca8744a3548d0e5b439edf8cc469228a16ca8adf88b0eddd88535267f |
| Player | 7260 | 5b28153da847daaf34073f3441d8be7bfc4aac59e229dde9854bfa82c704d112 |
| Initial frame | 7260 | 60e05f5d8c775fd197b317627920167195d45a3fa45aa380edfd82ac86d97d4e |

### Code quality (self-review)

Windows launch now uses the fixture completion report and lock release. The player waits for splash completion and checks expected colors. The review helper gained explicit initial-frame support during C, so its initial-frame digest was recorded separately immediately after capture. Rechecked mode and project against Editor logs, all receipts against bytes, and foreign session rejection in a separate process. Unity reported JobTempAlloc warnings on Editor shutdown and an ignored LicensingClient validation diagnostic during a successful build. No licensing or system settings changed. No performance or efficiency claim.

The private host supplies authentic grants, complete policy revisions, current dependency edges and an isolated review channel. The fixture operator passes decision pins only after owner review. Pins alone do not authenticate a person. History v1 preserves comparisons independently of current permission (I1, I3). No predecessor schema or migration exists (I2). The restricted transform format and original RGBA examples do not establish general script safety or arbitrary media support.

Final focused rerun after live corrections passed 81 with identical freeze. KNW-003, KNW-004, W1 and E1 retain current selection, missing texture, access changes and cached-preview evidence. git diff --check and pnpm exec openspec validate authorize-creative-tools --strict passed. Strict all validation passed 17 of 17. All other 18 worktrees, M07 HEAD and index and all prior pending files except the tracked Apply checklist remained unchanged.

## Owner review and Apply disposition

The owner approved both directions in sequence on candidate 812d4690 and separately authorized establishing the mint reference then promoting the mint and amber render after worker denial. This is scoped to the synthetic icon family. Mint inherited game1, module1, feature1 and family1. Amber lacked inherited approval. Independent placeholder work remained eligible while final work was held.

Ran uv run python scripts/verify_creative_tools.py review with --prior for the first direction and without for the second. For each, ran the corresponding --promotion case first without a decision to demonstrate denial, then with the exact operator decision. All exited 0.

| Variation | Approved direction | Approved promotion |
| --- | --- | --- |
| Mint | d56cf9f7b5049b4cd2a6b074db263c051b83ba1f0870d08ed1c1ff45ff985ec6 | 5d3a94c2a7a42d4672b570e58d3e858363858e9e7fb594e975ff32c538e8f251 |
| Mint and amber | 9378ad994b36d486db4009f2e531ef2bca3b5ed577a73be1f25078fd2893301d | 668106fb6ca09ae9f6c97c7c917b187b71293a9ecc68441b8e906de12a9bbc97 |

A fresh Python process reopened History.comparison for icon indices 0 and 1. Both original inputs and rendered outputs matched byte for byte. Four worker refusals, two owner approvals and both promotions survived. Only hud and menu were stale. Audio remained current. VER-002, VER-003 and E2 passed.

M07 Apply evidence covers KNW-003, KNW-004, VER-002, VER-003, TOL-003, TOL-004, ART-001, E1 and E2 within the stated scope. Formal OpenSpec Verify, sync and archive remain separate. No game delivery or publication authority.
