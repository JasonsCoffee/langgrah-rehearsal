# Apply verification — revalidate-asset-authorization

M07 on codex/index-production-assets, base 3c270db32e198f52d49a4c8d12617d3011a51704 plus the pending index-production-assets change. This is the corrective Apply record for W1. Formal OpenSpec Verify, sync and archive remain separate.

## Test freeze and owner decision

The original 176-file test baseline matched the first M07 report. The corrective test author added tests/test_asset_authorization.py and migrated only the synthetic host setup in tests/asset_fixture.py before the new freeze. All existing assertions were retained. The revision reader reported successive values 0 through 4 on permission and publication withdrawal and restoration.

Build each manifest from sorted paths returned by `git ls-files --cached --others --exclude-standard -z tests`. Hash the UTF-8 concatenation of each lowercase file SHA-256, two spaces, relative path and LF.

| 177-file manifest | SHA-256 |
| --- | --- |
| Before production edits | `e3b45b98e047025b997c1a5261ed29320d6c735fb092806dd90a3de5c80eab0e` |
| Owner-authorized refreeze | `2d8513e54ddb0776453bcd798eb8a2d2d1b49a9a62e6d5b3f748f4272f58823d` |

The metadata fixture changed permission twice on both searches because variant has kind model. The first search advanced the sequence to 2 and the intended stable search advanced it to 4. Both denials were correct. A separate probe restored the original callback before the second query and returned model with the sequence still at 4.

The owner authorized only that setup correction. Inserted `a.permit = permit` immediately before the second search in test_search_restore_does_not_reuse_earlier_permission. Removing that line reproduced the exact prior bytes. Its file digest changed from `0ffd2951f7cb370c32de5d89d35649c0aaa9012f9f7ac44d6fbd7c8e38f1bac7` to `339e18aa37e5f9a57da84e4a149a9aee4739b8e37e1d6b47339149076e0b8bf5`. All other 176 entries matched. No assertion or production file changed during the correction or subsequent verification.

## Commands and results

Offline Python 3.12 with UV_OFFLINE=1 and PYTHONUTF8=1. Pytest used `-p no:cacheprovider --basetemp=<fresh-external-child>` via PYTEST_ADDOPTS, with a unique short path and forward slashes per run. Early diagnostic runs also used `--tb=short`.

| Command | Exit and observation |
| --- | --- |
| `uv run pytest -q tests/test_asset_index.py tests/test_asset_impact.py tests/test_asset_previews.py tests/test_production_assets.py tests/test_authority_disclosure.py` | 0, 27 passed before and after the change |
| `uv run pytest -q tests/test_asset_authorization.py --tb=short` | 1, two behavioral failures on the original host. After the fixture migration, 1 with 18 expected failures for missing authorization_revision support. First implementation gave 15 passes and three failures described below. |
| `uv run pytest -q tests/test_asset_authorization.py -k 'reader or revoke_leader or revoke_first' --tb=short` | 0, ten passed |
| `uv run pytest -q tests/test_asset_authorization.py tests/test_asset_previews.py tests/test_production_assets.py` | 1 before the fixture correction, 31 passed and only the metadata setup failed. After refreeze, 0 twice with 32 passes each. |
| `uv sync --frozen` | 0, 93 packages checked |
| `uv run pytest -q --tb=short` | 0, 1,209 passed in 1,317.93 seconds |
| `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` | Probe exit 0. POST /assistants/search returned HTTP 200 and unity_coder. Stopped the owned process tree and verified listener closure. |
| `pnpm exec openspec validate revalidate-asset-authorization --strict` and `git diff --check` | Both 0 |

## Specification review

Inline self-review against the six corrective scenarios. The named tests are in tests/test_asset_authorization.py.

| Scenario | Before and after evidence |
| --- | --- |
| Revoke the leading match | test_revoke_leader_during_ranking initially returned reuse for the revoked model. The same request now raises Denied and the fresh request selects variant. test_publication_changes_while_checking_alternative covers a publication hold. |
| Revoke an earlier sheet member | test_revoke_first_on_final_warm_sheet_check originally returned the identical cached sheet. Now neither labels nor bytes return. One initial render, no denied hit, no packet or transfer. After restoration the same sheet is a hit without another render. |
| Change during search or inspection | test_search_restore_does_not_reuse_earlier_permission and test_dependency_withdrawn_during_render cover revoke-then-restore on metadata, detail and native inspection. Stale results stay private, the completed render is counted once and the independent icon remains available. |
| Revoke recipient | test_recipient_revoked_during_packet_check changes authority during permission or local disclosure. Permission failure prevents the checker. A change inside the checker prevents return. Both paths avoid external transmission and private audit content. |
| Unreliable authorization evidence | test_reader_unavailable_at_entry and test_reader_fails_after_first_decision reject absent, malformed, failing and mid-request unavailable evidence with a safe denial. |
| Stable independent work | test_request_local_revision_survives_nested_call keeps the inner lookup independent. The documented host example made three renders and one warm hit. Revoking model during the next sheet check added one denial and no hit, render or transfer. |

The baseline also covers all twelve existing production-assets scenarios. tests/test_asset_index.py covers moves, conflicts and recovery. tests/test_asset_impact.py covers shared and uncertain dependencies. tests/test_production_assets.py covers mixed sourcing, adaptation, missing inputs and selected disclosure. tests/test_asset_previews.py covers progressive retrieval, current access, repeat searches, changed inputs and damaged cache recovery.

## Code quality review

- src/unity_coder/production_assets.py keeps the initial revision local to each operation, checks inventory generation separately and passes the same revision through nested member and recipient decisions. Errors from the revision reader are withheld. The cache key remains independent of grant changes.
- The two other first-pass failures were stranded claims after denial following a completed detail or native render. Before the pause, src/unity_coder/core/asset_previews.py was changed to settle known completion before checking publication and to release a known pre-dispatch refusal. test_renderer_interruption_keeps_claim preserves reconciliation for unknown interruption. No further production refactor was necessary after refreeze.
- A supplementary two-thread replay paused ranking during adaptation, revoked model and successfully searched for icon on the same host. The original ranking was denied and a fresh selection chose variant. Another probe revoked access after resource admission and before rendering. No claim, render or packet remained.

## Acceptance and limits

Both W1 interleavings pass in the synthetic host. KNW-003, KNW-004 and E1 retain their offline evidence. This requires a trusted, atomic, non-repeating authorization revision covering every relevant grant, expiry, publication, right and recipient change. A host that silently omits changes cannot provide that guarantee. Each later effect still needs independent authorization. No live creative tooling, provider or transport was used. The remaining M07 creative controls and live review criteria are outside this change.

All 18 other worktrees retained their HEAD, index and pending hashes. The M07 HEAD and index stayed fixed. The authorized setup correction, host documentation and OpenSpec checklist and report were the only changes after resumption. The original pending M07 implementation remains in place.
