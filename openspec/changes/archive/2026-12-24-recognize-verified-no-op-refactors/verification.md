# M10 W1 verification

## Entry snapshot

The rehearsal remains at 16/27 with task 4.2 held. HEAD, index SHA-256 and initial changed paths with status and SHA-256 follow.

```json
{"head":"a24b9937db4e4bc7a541727f673dc7cf7f6b52ab","index":"df7149f5c03c5eeef50ae03d049fd0026cb7b905199a1dadadd76c26380e3149","files":{"docs/delegated-apply.md":[" M","118d8b359a77d5f2844545c91ada643ae3e7e6516e9bfcbfb7f77cf51cd93f90"],"docs/storage-compatibility.md":[" M","fb7862775e6e6d4ccc7c896185a8def7314e6714dad69d08727d790f7e602e62"],"openspec/specs/production-authority/spec.md":[" M","b539e17b4a547fc004d2dadb6b4dcc080941f5dca7a3e79908225126c42f4ee9"],"src/unity_coder/core/authority.py":[" M","69e02a79c35a71b741ef66bc43405e7ae26ba87e26a33d82eb786c6b3058a64b"],"src/unity_coder/core/effects.py":[" M","3103463ef0955b50006861a126b1359da4a696a20ab97d2b61be5ca315d5900b"],"src/unity_coder/core/execution_host.py":[" M","9e89da87bef610e1c46d54cd152b79961073a95720d0c839be6111e778697a0d"],"src/unity_coder/core/local_executor.py":[" M","e865ce598ef0a798581ea4e64a7509a17fd428709f7ae8acc2a8624956d75ef7"],"src/unity_coder/core/model_calls.py":[" M","aab17be146dd1c6d8f31208a598bb27a44bddaf347569f707a44dcc95dcd3d49"],"src/unity_coder/core/workspaces.py":[" M","f52981ff7347b55146bcd8539e1c689147e69d85abc6187e131fd6b7bf67ec8e"],"src/unity_coder/delegated_apply.py":[" M","aebfe1ac47a735a2f20c99cb331e77194c8e5094dbcd8e8bbb178aa4db2c4997"],"src/unity_coder/delivery_planning.py":[" M","cfbc1e69d1c83b4d378b64e871ec2d3eadde498e2a4575c90c4e28aba3f80b32"],"src/unity_coder/openspec_verify.py":[" M","da379fb752601f02c146bd33daa894402313e08266657a7871c1a1a76c1a5b7a"],"docs/production-rehearsal.md":["??","44999fcdad617da75abc8fe0c649301e282d0f66bec3e9230c9cc9b5abe96c22"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/.openspec.yaml":["??","13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/brainstorm.md":["??","061db4d9839551d736759b2834ca3c5f68d1f6790884f7cc27ab6d7e30a782f6"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/design.md":["??","be38ad9aaedaad7a976d33cae4bea382eaf3dcf1f8de9fc7e958b2a59f1ce355"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/proposal.md":["??","433765137cef04aba981b389b382baca4446c4a2394b17862a33412a5c5e2b87"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/specs/production-authority/spec.md":["??","b474b9889be66cc401efc975125ece030d39fe5f35f7c8ed429861b341d76cb4"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/tasks.md":["??","b511533019fb429f46567adf1b7a32004a299b53fd4fd75cd15aaa0be48d95b8"],"openspec/changes/archive/2026-12-24-authorize-verified-successor-writes/verification.md":["??","451d2339f7838775da200461821399a86da49c00392c51ec033bbab0955093a0"],"openspec/changes/recognize-verified-no-op-refactors/.openspec.yaml":["??","13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0"],"openspec/changes/recognize-verified-no-op-refactors/brainstorm.md":["??","e211a7459e93b08095697e30861be82a612205a268d297ee2960bab32000662b"],"openspec/changes/recognize-verified-no-op-refactors/design.md":["??","f785735cf5e86563228c5e060bd87a81b780ea035f0a84c025258e2ffaff772f"],"openspec/changes/recognize-verified-no-op-refactors/proposal.md":["??","87d18ead92a3bc14ea02bf7e76810ba01dfaa1f481d9567ea8ea0c3f8a90b4d2"],"openspec/changes/recognize-verified-no-op-refactors/specs/production-authority/spec.md":["??","2a569adf2a548cefe3f16cb7d800a44419f8cb1e51ccbceabb43b4d2c55b9e09"],"openspec/changes/recognize-verified-no-op-refactors/tasks.md":["??","4a8eececc13a203cd20a3ced4bf21f7f9fb8b7c5d369fe9aedc1b2f6ea0f9353"],"openspec/changes/rehearse-end-to-end-production/.openspec.yaml":["??","13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0"],"openspec/changes/rehearse-end-to-end-production/brainstorm.md":["??","b05573e9cfac4d2be871b3f94e5404190fc73aee3fa2e82008c4ca5a794c1b5c"],"openspec/changes/rehearse-end-to-end-production/design.md":["??","7487718afbbe6946eda881c0a71b257f9b931d1a431770cfb6ce55ab87d3af23"],"openspec/changes/rehearse-end-to-end-production/proposal.md":["??","18a3451b66cb9bcd3776c068a18c8b1e370311c4c965f6b3ed2327a6875c35a6"],"openspec/changes/rehearse-end-to-end-production/specs/production-rehearsal/spec.md":["??","7ee1697da31e667b4617e833db470623da9af65935a19364b4a574086626d275"],"openspec/changes/rehearse-end-to-end-production/tasks.md":["??","4be7d59c320f394aa8e2a2bd0ff736badf8756a49e2c36a5657094543c36ba79"],"openspec/changes/rehearse-end-to-end-production/verification.md":["??","af72407bac688a17cdc91d19bac4ce6696f26362cdf5b2aa4369b54933db9771"],"scripts/production_rehearsal.py":["??","7f1f7394e46512ecf9a49acbeb9b04b7f5f5aa36b1a164bad137644507f15f45"],"src/unity_coder/core/rehearsal.py":["??","56c7691a9232b562a5c6e33029109c4077f6fe0dd99de471ece420b5137676b6"],"src/unity_coder/core/successor_writes.py":["??","0b7138e9d57e1cf3339b30013b5349912e187e5a1601d73594ddaf09086090ef"],"tests/fixtures/production_rehearsal/protocol.json":["??","306e2d12a0a2f337bdab4072d7a1851a2a393d566bdbbde349e84c7f93c463ea"],"tests/test_rehearsal_costs.py":["??","139ef7b1868d6e677babb0d76352993a4ea012bc414ceb1275559663025895af"],"tests/test_rehearsal_journey.py":["??","8203d31c17719b2fdc7dff46b9b992c67aef2ab6ad24a1a6c5064c9d20cfc5c3"],"tests/test_rehearsal_matrix.py":["??","31eaeae215e56cac67f3c1fd34afb8826dd8d06c4c1f17cc3ad4cb5b9793a136"],"tests/test_successor_handoff.py":["??","b1776411ae24deea66da245a457efefe86aae7815e094f5df9b73720fc36e946"],"tests/test_successor_recovery.py":["??","efaa0c0da6c552101fc15d7c428f0cb3d019e4f7e03763074be531ff56b825b1"],"tests/test_successor_writes.py":["??","b0665c25e0d0e416ca12050a687a4d759b654016c5ef7f4b83ede810673d5b13"]}}
```


## RED evidence

All pytest commands use UV_OFFLINE=1 and uv run pytest -q --basetemp <fresh-private-child> followed by the listed paths and --tb=short. Only disposable Git fixtures and offline transports are used.

- tests/test_no_op_refactors.py exited 1 with one failure in 16.01 seconds. Assignment._lineage refused the registered dependent as incompatible concurrent integration. Both checks passed at 18a50d61d678d09ebdebe8effc5d3aa7d145f2c3. Two producer requests, 10 input and 4 output tokens. SHA-256 of producer ba4788b226aa8dc2e6dc74248bb9f618cfa8c959e0c26c147be48f6839a0b088 and untouched dependent 8ba8496a2525ae171ffd104d632dede6ef418d9b95962a9d88e2fcdbc8d48d24.


- Expanded tests/test_no_op_refactors.py exited 1 with 2 failures and 7 passes in 131.67 seconds. test_registered_unchanged_producer and test_fresh_restart both hit the same denial before the third request. All six invalid variants kept the two original calls, 10/4 totals and file hashes. Current parallel peers completed. An earlier completed receipt at the new base was entering the current-operation branch solely because the cursor equaled the base.


## Freeze

git ls-files --cached --others --exclude-standard -z tests conftest.py supplied the sorted path set. All original 217 files matched archived manifest 0e72f9f7a29113b03236a6858c4e4c786e5ec727174d06f13c4afec1806f49ad. Only tests/test_no_op_refactors.py was added (345fdde8a895ca3945835ca0b21b687a3fcf30e24937fbde0794101316a3ac9f). SHA-256 of expanded 218-entry sorted JSON manifest e6aa51d52add48f74192a116ee026bea4ef2acc2881fbd78e80b07c2e7bddac7. Python and PowerShell Get-FileHash comparisons exited 0 before production edits.


## Focused results

- tests/test_no_op_refactors.py --tb=short -x passed 9 in 151.72 seconds (exit 0). The registered workflow made four simulated sends for 20/8 tokens, created three Git commits and reached awaiting_human_review. The first two history rows, including the no-change receipt, were bound to the dependent proof.
- tests/test_no_op_refactors.py tests/test_successor_recovery.py tests/test_authority_dispatch.py passed 28 in 270.02 seconds (exit 0). The interrupted dependent had three total sends. Two fresh processes recovered with exactly two commits, three history entries and 15/6 cumulative usage.
- tests/test_no_op_refactors.py tests/test_successor_writes.py tests/test_successor_handoff.py tests/test_successor_recovery.py passed 35 in 566.02 seconds after refactoring (exit 0).

## Inline self-review

### Specification compliance

Requirement “Authorize writes on verified successors” maps to src/unity_coder/core/successor_writes.py, especially _evidence, _completed_refactor, _lineage and validate. The grant, dispatcher, scheduler, TDD and storage protocols remain unchanged.

| Scenario | Result and evidence |
| --- | --- |
| Verified dependent writer | Pass. test_registered_handoff retains the authorized nonempty path. |
| Refactor after passing work | Pass. test_authority_original_and_successor charges the original allowance. |
| Absent authorization or invalid lineage | Pass. test_lineage_hold and test_dependency_holds preserve the dependent bytes. |
| Parallel integration | Pass. test_parallel_disjoint and test_parallel_current_peer keep same-operation behavior. |
| Authority changes during execution | Pass. test_recovery_limits covers revocation, expiry, late charge and unresolved use. |
| Restart with unchanged or conflicting evidence | Pass. test_restart covers interruptions before and after integration and changed evidence. |
| Preserve historical policy | Pass. test_recovery_limits legacy reopens without extending permission. |
| Verified producer finishes without a change | Pass. test_registered_unchanged_producer checks commit count, retained history digest, files and human review. |
| Same revision without valid completion | Pass. test_unproven_history refuses missing checkpoint, changed evidence, pending operation, foreign commit, changed worker and missing final seal before another reservation. |
| Reopen a verified no-change handoff | Pass. test_fresh_restart reconciles twice with no worker available to repeat the call. |

### Code quality

Matching revisions cannot establish order. Only a prior operation with no effective change at the dependent base enters the new check. The journal binds the worker and integration bytes. The saved plan, proof, reason, Green and accepted revisions, service checkpoints and final seal must agree. Missing or ambiguous evidence remains a hold. Current peers still use their original ownership checks. B3, F1–F2 and H1–H2 are covered by the focused tests above within this correction.

The first implementation combined operation, effect and TDD validation. After GREEN these were separated for clearer refusals. Both saved checkpoints now explicitly match the Green snapshot. The 35-test rerun passed. No unresolved review findings within W1. No migration or new dependencies. Reversing just the owned changes in memory reproduced the original source SHA-256 0b7138e9d57e1cf3339b30013b5349912e187e5a1601d73594ddaf09086090ef. Revised SHA-256 a491d21c5c51b8ecb137c9fa02beb47c20d703c3b4892e049df6e0677d65bd1c.


## Final offline verification

- UV_OFFLINE=1 uv sync --frozen exited 0 and checked 93 packages.
- UV_OFFLINE=1 uv run pytest -q --basetemp <fresh-private-child> --tb=short exited 0 with 1,492 passed in 2,141.49 seconds. No Unity or live providers required.
- uv run langgraph dev --allow-blocking --no-reload --no-browser --port <unused-loopback-port> returned HTTP 200 for POST /assistants/search with unity_coder listed. The discovery wrapper stopped its own process tree and exited 0.
- git diff --check and pnpm exec openspec validate recognize-verified-no-op-refactors --strict passed. The 218 frozen paths and hashes matched the expanded manifest after the full suite.
- Across 22 worktrees the other 21 matched exactly. M10 HEAD and index matched. Only the owned successor code and task checkboxes changed among existing files. New files are this log and tests/test_no_op_refactors.py. No live reservation, dispatch, framework commit or publication. H3 offline checks passed. Live M10 remains held at 16/27 and requires separate admission.


## OpenSpec Verify — 2026-12-24

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers 5/5 artifacts and 9/9 tasks. One modified requirement mapped. |
| Correctness | All ten scenarios covered as detailed above. W1 resolved in the registered offline path. |
| Coherence | The implementation preserves the original grant, saved evidence, blocking checks, adapter boundaries, current sibling checks and accounting protocol. No policy or storage migration. |

Inline review traced src/unity_coder/core/successor_writes.py:84–194 and :228–338 through local_executor.py:544, :668 and :1239–1249 and model_calls.py:130 and :171. Completed no-change operations retain their ordered proof. Current peers still require compatible ownership. A matching commit alone cannot authorize a handoff.

Fresh UV_OFFLINE=1 uv run pytest -q --basetemp <fresh-private-child> tests/test_no_op_refactors.py --tb=short exited 0 with 9 passed in 157.93 seconds. The registered handoff reached human review, six invalid histories stopped before new spending, the current sibling case passed and two fresh readers reconciled the interrupted handoff. Source SHA-256 and all 218 frozen file hashes matched the Apply evidence. The 1,492-test run above is Apply evidence. Strict change validation and git diff --check passed.

No critical findings, warnings, suggestions or skipped checks. Ready for sync and archive. The separate M10 live rehearsal remains held at task 4.2.
