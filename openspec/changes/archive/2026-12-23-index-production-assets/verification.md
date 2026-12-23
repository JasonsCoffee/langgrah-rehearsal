# Apply verification — index-production-assets

M07 first change on codex/index-production-assets, based on 3c270db32e198f52d49a4c8d12617d3011a51704. This record covers the offline implementation. OpenSpec Verify, sync, archive and publication are separate.

## Freeze and commands

The test-authoring pass added tests/asset_fixture.py, tests/test_asset_index.py, tests/test_asset_impact.py, tests/test_asset_previews.py and tests/test_production_assets.py. Freeze covered all 176 files from `git ls-files --cached --others --exclude-standard -z tests`. Sort the paths and concatenate each lowercase file SHA-256, two spaces, path and LF. The SHA-256 of that UTF-8 manifest was `c2e3c588ffc29438e79659c6aa4358b16d173035a29cd598350a4c1de3549894` before production work and after verification. Tests stayed frozen.

Use Python 3.12 with UV_OFFLINE=1 and PYTHONUTF8=1. For pytest use a fresh, absent child of the short external milestone directory for each invocation. Set PYTEST_ADDOPTS to `-p no:cacheprovider --basetemp=<fresh-child>` with forward slashes, or pass those options as separate arguments. The full run also used `--tb=short`.

| Command | Exit and evidence |
| --- | --- |
| `uv run pytest -q tests/test_encoded_asset_identity.py tests/test_production_artifacts.py tests/test_presentation_preparation.py tests/test_presentation.py tests/test_authority_disclosure.py tests/test_worker_knowledge.py` | 1 on first attempt, 3 Windows path errors. 0 after correcting the temporary directory argument, 46 passed |
| `uv run pytest -q tests/asset_fixture.py` | 0, 1 passed. Zero initial callbacks |
| `uv run pytest -q tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py --tb=short` | 1, 23 expected missing API failures. 0 after implementation and on final repeat, 23 passed |
| `uv run pytest -q tests/test_encoded_asset_identity.py tests/test_asset_index.py::test_native_evidence` | 0, 2 passed |
| `uv run pytest -q tests/test_asset_index.py tests/test_worker_knowledge.py tests/test_asset_impact.py tests/test_production_artifacts.py` | 1 on impact reason format, then 0 with 19 passed |
| `uv run pytest -q tests/test_asset_previews.py tests/test_production_assets.py tests/test_authority_disclosure.py --tb=short` | 0, 18 passed |
| `uv sync --frozen` | 0, 93 packages checked |
| `uv run pytest -q` | First launch stopped before collection (exit 1). Explicit external base rerun exited 0, 1,191 passed in 1,432.53 seconds |
| `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` | Probe exit 0. POST /assistants/search returned HTTP 200 with unity_coder. Shut down the owned process tree and verified listener closure |
| `pnpm exec openspec validate index-production-assets --strict` and `git diff --check` | Both 0 |

The first baseline attempt lost backslashes during environment option parsing. Its disposable files were moved out of the checkout. The default Windows session directory refused creation during full-suite setup. Only the owned stalled pytest process was stopped. No system setting or source workaround was needed.

## Specification review

Inline self-review against the five requirements and twelve scenarios. Paths for implementation start at src/unity_coder/. Test names refer to tests/.

| Scenario | Implementation and evidence |
| --- | --- |
| Move an asset | core/asset_index.py Asset.revision excludes the locator. test_asset_index.py test_move_identical_bytes_and_rebuild preserved model identity, lineage and exact links. |
| Distinguish conflicting observations | AssetIndex.update and adapters/unity/asset_inventory.py observed_key. test_reject_conflict_without_replacing_snapshot and test_native_evidence rejected conflicting keys, aliases, escapes, changed bytes and unsupported encoded mappings. Identical bytes retained separate rights. |
| Recover the selected inventory | AssetIndex.read and require_current. Rebuild in reverse order matched the incremental generation. Withdrawal invalidated the previous query. Sibling and accepted views stayed fixed. |
| Replace a shared dependency | core/asset_index.py impact. test_asset_impact.py test_impact reported old and new pins along texture, material, prefab, scene and reference paths, excluding icon. |
| Incomplete reference information | closure and problems. test_uncertain_missing_and_cycle distinguished a missing required dependency from uncertain runtime-slot use and bounded cyclic traversal. |
| Choose among mixed sources | production_assets.py Library.select. test_production_assets.py test_reuse_and_missing selected the approved model and identified the incomplete asset without revealing the restricted alternative. The trusted host can inspect missing keys through problems. |
| No direct match | test_reuse_and_missing and test_held_dependency_and_ties covered adaptation, unmet need, stale transitive pins and equal eligible alternatives. No automatic generation. |
| Narrow the review | Library.search, preview and review. test_progressive_previews_and_reopen and test_review_selection_and_recipient showed metadata first, a labeled sheet and selected model detail without icon bytes in the review packet. |
| Recheck disclosure | Library._members and review. test_cached_access_is_current and test_no_disclosure_without_evidence denied revoked access, missing provenance, inadequate rights and unapproved inputs. A changed recipient failed before disclosure. |
| Repeat a library search | core/asset_previews.py Previews.get. test_asset_previews.py and the host replay below recorded warm hits with no renders. |
| Change a render input | test_selective_refresh varied camera, renderer, content, import and dependency pins. An unrelated detailed icon remained a hit. |
| Reject damaged output | test_damage_and_interrupt rejected corrupt bytes and interrupted output. A separate successful regeneration restored identical data. Approval records and source bytes were untouched. |

## Integrated replay

Two in-process passes over eleven synthetic inputs used tests/asset_fixture.py and the example in docs/production-assets.md. The first pass selected model revision b0f5ea25ca1f196782bcac6d9a9eddd9ecf78e6decdd5e094d982d47a1217891 and reused it after reopening. The synthetic sheet included model and icon. Only model detail reached the local packet checker for judge. Both attempts to use an unknown recipient were denied. The missing texture is the fixture's missing dependency key on broken. The separate restricted asset shares model bytes.

| Pass | Actual render callbacks | Hits | Denied recipient | External transfers |
| --- | --- | --- | --- | --- |
| Cold | 3 | 0 | 1 | 0 |
| Reopened | 0 | 3 | 1 | 0 |

Two local packet checks, no generator, provider or transport invocations, no claims left after successful replay. All eleven source hashes matched. The fixture supplies trusted approval metadata and synthetic labeled bytes, not live media.

## Code quality review

Inline review checked adapter-only path normalization, confined private paths, exact dependency pins, isolated SQLite namespaces, guarded cache publication, host authorization and the existing scheduler. No new dependency or authority to integrate content.

- The first impact implementation exposed tuples of explanations. The frozen membership check expected searchable cause text. Joining the explanations by line preserved all chains and passed the unchanged test.
- A supplementary probe withdrew the model during a permission callback. The initial implementation returned an old selection because it checked the generation only on entry. The final read fence now refuses that exact replay with Stale manifest. A withdrawal during rendering also stopped before publishing stale bytes.
- A verified Registry pin was eligible before replacement and refused afterwards. A denied preview job caused zero renders. Two concurrent identical requests shared one render. A different worktree missed the cache. Lighting, dimensions and environment changes produced distinct keys. The exact packet checker could withhold a cached result.
- Private storage, native observations, current compatibility evidence and the disclosure callback are trusted host inputs. Cache checksums detect damage. Unexpected renderer interruption retains the existing scheduler's reconciliation obligations. The host still needs Registry.use for published integration and separate authorization for any send.

## Acceptance and limits

KNW-003 and KNW-004 meet their offline criteria. The synthetic E1 case demonstrates compatible reuse, a missing required dependency and exclusion of the restricted alternative without spending or sending. All twelve planned scenarios have offline evidence. The selective impact check supports B2, selected retrieval supports D2, native identity supports E3 and measured callback counts support J2. These checks do not establish complete downstream engineering criteria, live rendering, real asset quality or provider savings.

The initial and closing comparisons covered nineteen worktrees. The other eighteen retained their HEAD, index, pending paths and file hashes. M07 retained its HEAD and index. Its original proposal files remain intact except for the intended checklist updates. Implementation, tests, host guidance and this report belong to M07 alone.

Remaining M07 obligations are VER-002, VER-003, TOL-003, TOL-004, ART-001 and E2. No live editor, generated art, external provider, baseline promotion or human creative acceptance was exercised.
