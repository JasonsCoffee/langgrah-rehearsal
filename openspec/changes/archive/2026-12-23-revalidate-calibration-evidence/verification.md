# Apply evidence for revalidate-calibration-evidence

## 1.1 Baseline

HEAD 018468d47af251d80926545ab2e0fc9f7da18433 on codex/produce-character-preview. git status --short --untracked-files=all returned 37 untracked files and no tracked edits. SHA-256 of git ls-files -s -z was 44c3a513f7120fb2ffcf7d3c2653afcc4395eb3d6f4797fdbcf5ffe0ad968935. The private baseline covers HEAD, index and pending path hashes across 20 worktrees. Initial scripts/verify_character_preview.py digest 9ae4975426ff9ca48b00463694b4660b9e446381a3ba640bc16a480d73b7062e. uv sync --frozen checked 93 packages. uv run pytest -q -k character passed 39 with 1239 deselected. Both exited 0 with offline package resolution and a private short test root.

## 1.2–1.5 Independent controls

A synthetic Resources directory was missing on the first staging attempt. Added it before freeze and separated the intact replay control. uv run pytest --collect-only -q tests/test_calibration_evidence.py exited 0 with 18 cases. uv run pytest -q tests/test_calibration_evidence.py exited 1 with 16 behavioral failures and two passes. Intact replay and initial staging rejection passed. Candidate and historical audit accepted missing nested evidence with the original outer hashes. Fake effects observed staging and exercise attempts, a player launch after build-time drift and a fresh handoff after late mutation. No creative tool ran. Test ownership ends at the freeze.

## Implementation and checks

The 192-file freeze in test-freeze.json has SHA-256 50dc03a67285b72da543604f7500998aaa417537bf7530d1f6909b030e7e9a13. All paths were rehashed before dispatch and after the runner refactor. No frozen test edits followed.

Only the runner and operator guide changed outside tests and change records. The runner reads the authorized report bytes, validates the review and successful conversion, checks the entire set of stage-relative references, then reopens each file. Staging rechecks under the writer claim. Exercise rechecks between building and launching. Audit rechecks before success or handoff creation. No new dependency, approval, runtime contract, migration or paid call.

| Command | Exit | Result |
| --- | --- | --- |
| uv run pytest -q tests/test_calibration_evidence.py -k candidate | 0 | 10 passed |
| uv run pytest -q tests/test_calibration_evidence.py | 0 | 18 passed |
| uv run pytest -q -k "character or calibration or creative" | 0 | 87 passed |
| uv run python scripts/verify_character_preview.py --help | 0 | audit and prior operations available |
| uv run python scripts/verify_character_preview.py audit | 0 | Retained r4 observations verified |
| uv run langgraph dev --allow-blocking | 0 for discovery harness | Isolated listener, no browser or reload. HTTP 200 from assistants/search listed unity_coder. Only its process tree was stopped |

## 3.1 Accepted history

Read-only replay used the original host pins for r4. Candidate deb527519c995e57f5986c832ef7580ab19cc7dd20f3689db8741f720673b449, full build 2809cfbd57559e9d5827eced62b97b73db081de8e8e010d14261a4f92e2e25f1 and handoff 81f5d8c1a5cdd645885c3b954697cfaeb2498584d78b611ed1022c6d9f6be992 matched. An in-memory FileNotFoundError for wave4.png caused both candidate and audit to raise ValueError naming wave4.png. Restoring normal reads immediately allowed replay. The sorted relative-path SHA-256 map of 338 retained files hashed to 4e454d81961af53ebb805760b4e1cc6406bbea9bc753e90e7b4b084e8ffa053a before and after the fault and recovery. No live launch or regenerated receipt.

## 3.2 Inline review

Specification compliance first. All six scenarios have evidence.

| Scenario | Evidence |
| --- | --- |
| Reopen a character | Portable stage-relative checks in fresh temporary studies and accepted r4 replay. Original Blender relocation evidence remains in the preceding archive |
| Change a retained input | Existing source drift tests and rejection before staging and under the claim |
| Replay complete evidence | Synthetic intact and restored replay preserved byte snapshots. Original package audit also passed |
| Reject nested calibration drift | Missing PNG, changed JSON and denied reads produced relative diagnostics. Neither live nor build invocation reached a tool |
| Reject an invalid calibration record | Tests reject malformed, empty, omitted, escaping, unapproved, unpinned and failed conversion records. Outside read sentinel stayed silent |
| Detect drift between operations | Completed fake build survived with no player launch. Late mutation blocked the fresh handoff |

Quality review second. The runner owns orchestration and reuses confined_path and reopen. Report parsing uses the authenticated bytes. Reviewed path confinement, failure diagnostics, old build replay, scene ownership and historical authority. Refactoring confined the stage, removed the second read of the review and standardized invalid report errors. Tests remained frozen. No remaining blocking finding. Checks occur at operation boundaries and cannot guarantee atomicity against concurrent filesystem writes. Host-specific captures still require their original host directory. M08 visual comparison, performance and independent assessment remain separate.

## 3.3–3.4 Final evidence

uv sync --frozen exited 0 with 93 packages checked. uv run pytest -q exited 0 with 1,296 passed in 1328.11 s. Graph discovery is recorded above. pnpm exec openspec validate revalidate-calibration-evidence --strict, git diff --check and git diff --cached --check exited 0. The complete 192-file freeze matched again. Final runner SHA-256 f24a6dfc01d9c3f330d92d84d4528905db21415f35430f82b11ae6ba8d6ab968. Test module SHA-256 94104eb94182eab5262206b4571224e0c0b5687694b8049b25e79952fef73ab4.

All 19 other worktree snapshots matched. In M08 the index and HEAD are unchanged, no prior files disappeared and only the runner, operator guide, regression module and this change's tasks, freeze and evidence records differ. W1 reproduced and resolved for the retained study and offline controls. Original approval history remains unchanged. No commit, push, archive or production run. OpenSpec Verify and verify-integrated-media remain separate.
