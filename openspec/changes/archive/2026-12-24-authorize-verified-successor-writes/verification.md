# Successor write verification

## Entry snapshot

OpenSpec list --json confirmed the rehearsal at 16/27, held at 4.2 before grant or dispatch. Eight coder and four Judge calls remain. No live continuation under this change.

HEAD, index SHA-256 and Git status with initial file SHA-256 values follow.

```json
{
  "head": "a24b9937db4e4bc7a541727f673dc7cf7f6b52ab",
  "index": "df7149f5c03c5eeef50ae03d049fd0026cb7b905199a1dadadd76c26380e3149",
  "files": {
    "src/unity_coder/delegated_apply.py": [
      " M",
      "aebfe1ac47a735a2f20c99cb331e77194c8e5094dbcd8e8bbb178aa4db2c4997"
    ],
    "src/unity_coder/delivery_planning.py": [
      " M",
      "cfbc1e69d1c83b4d378b64e871ec2d3eadde498e2a4575c90c4e28aba3f80b32"
    ],
    "src/unity_coder/openspec_verify.py": [
      " M",
      "da379fb752601f02c146bd33daa894402313e08266657a7871c1a1a76c1a5b7a"
    ],
    "docs/production-rehearsal.md": [
      "??",
      "44999fcdad617da75abc8fe0c649301e282d0f66bec3e9230c9cc9b5abe96c22"
    ],
    "openspec/changes/authorize-verified-successor-writes/.openspec.yaml": [
      "??",
      "13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0"
    ],
    "openspec/changes/authorize-verified-successor-writes/brainstorm.md": [
      "??",
      "061db4d9839551d736759b2834ca3c5f68d1f6790884f7cc27ab6d7e30a782f6"
    ],
    "openspec/changes/authorize-verified-successor-writes/design.md": [
      "??",
      "be38ad9aaedaad7a976d33cae4bea382eaf3dcf1f8de9fc7e958b2a59f1ce355"
    ],
    "openspec/changes/authorize-verified-successor-writes/proposal.md": [
      "??",
      "433765137cef04aba981b389b382baca4446c4a2394b17862a33412a5c5e2b87"
    ],
    "openspec/changes/authorize-verified-successor-writes/specs/production-authority/spec.md": [
      "??",
      "b474b9889be66cc401efc975125ece030d39fe5f35f7c8ed429861b341d76cb4"
    ],
    "openspec/changes/authorize-verified-successor-writes/tasks.md": [
      "??",
      "f40c4d693428b29c2f129579969b453d4c00fe54c7354d4bb1621d6876e2fd35"
    ],
    "openspec/changes/rehearse-end-to-end-production/.openspec.yaml": [
      "??",
      "13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0"
    ],
    "openspec/changes/rehearse-end-to-end-production/brainstorm.md": [
      "??",
      "b05573e9cfac4d2be871b3f94e5404190fc73aee3fa2e82008c4ca5a794c1b5c"
    ],
    "openspec/changes/rehearse-end-to-end-production/design.md": [
      "??",
      "7487718afbbe6946eda881c0a71b257f9b931d1a431770cfb6ce55ab87d3af23"
    ],
    "openspec/changes/rehearse-end-to-end-production/proposal.md": [
      "??",
      "18a3451b66cb9bcd3776c068a18c8b1e370311c4c965f6b3ed2327a6875c35a6"
    ],
    "openspec/changes/rehearse-end-to-end-production/specs/production-rehearsal/spec.md": [
      "??",
      "7ee1697da31e667b4617e833db470623da9af65935a19364b4a574086626d275"
    ],
    "openspec/changes/rehearse-end-to-end-production/tasks.md": [
      "??",
      "4be7d59c320f394aa8e2a2bd0ff736badf8756a49e2c36a5657094543c36ba79"
    ],
    "openspec/changes/rehearse-end-to-end-production/verification.md": [
      "??",
      "af72407bac688a17cdc91d19bac4ce6696f26362cdf5b2aa4369b54933db9771"
    ],
    "scripts/production_rehearsal.py": [
      "??",
      "7f1f7394e46512ecf9a49acbeb9b04b7f5f5aa36b1a164bad137644507f15f45"
    ],
    "src/unity_coder/core/rehearsal.py": [
      "??",
      "56c7691a9232b562a5c6e33029109c4077f6fe0dd99de471ece420b5137676b6"
    ],
    "tests/fixtures/production_rehearsal/protocol.json": [
      "??",
      "306e2d12a0a2f337bdab4072d7a1851a2a393d566bdbbde349e84c7f93c463ea"
    ],
    "tests/test_rehearsal_costs.py": [
      "??",
      "139ef7b1868d6e677babb0d76352993a4ea012bc414ceb1275559663025895af"
    ],
    "tests/test_rehearsal_journey.py": [
      "??",
      "8203d31c17719b2fdc7dff46b9b992c67aef2ab6ad24a1a6c5064c9d20cfc5c3"
    ],
    "tests/test_rehearsal_matrix.py": [
      "??",
      "31eaeae215e56cac67f3c1fd34afb8826dd8d06c4c1f17cc3ad4cb5b9793a136"
    ]
  }
}
```


## RED

Each pytest invocation below uses uv run pytest -q --basetemp <fresh-private-child> followed by the listed paths and --tb=short. All transports are local doubles.

- tests/test_successor_writes.py exited 1 with 5 failed and 4 passed. Original Green wrote, raw successor request and replaced grant were denied. The authorized refactor failed at ExecutionHost._approve. Missing evidence, stale receipt, wrong owner and foreign commit each reached a second send instead of stopping at one.


- tests/test_successor_handoff.py exited 1 with 6 failed and 1 passed. Registered graph and disjoint sibling flows reached late write refusal on refactor. The same refusal prevented downstream cases reaching their intended checkpoints. Alias remained blocked. The transport records each request, expecting four sends on success and two before dependent admission.


- tests/test_successor_recovery.py exited 1 with 8 failed and 2 passed. Legacy and exhausted grants charged 10/4 instead of 5/2. Expiry left an unnecessary reservation. Refusal prevented the restart fixtures reaching the intended interruption. Existing unknown and post-send charge controls passed.


## Freeze

git ls-files --cached --others --exclude-standard -z tests conftest.py, sorted by path. Python hashlib.sha256 and PowerShell Get-FileHash matched independently (exit 0). The original 214 files match the rehearsal manifest. The private sorted JSON manifest of all 217 path and byte hashes has SHA-256 1fa61ad70e73831693850a970ddbf1be9f9bb4e5a08b24df817fe1be957d5988.

- tests/test_successor_handoff.py 0fef156084ad9c014c5d592d0f82742dadf77b447ee1c8c32da4b233641f195c
- tests/test_successor_recovery.py efaa0c0da6c552101fc15d7c428f0cb3d019e4f7e03763074be531ff56b825b1
- tests/test_successor_writes.py b0665c25e0d0e416ca12050a687a4d759b654016c5ef7f4b83ede810673d5b13


## Initial implementation checks

- tests/test_successor_writes.py tests/test_production_authority.py --tb=short -k authority exited 0 with 10 passed, 8 deselected.
- tests/test_successor_writes.py --tb=short -k lineage exited 0 with 8 passed, 1 deselected.
- tests/test_successor_writes.py tests/test_workspaces.py exited 0 with 22 passed. The denied file remained unchanged.
- tests/test_successor_writes.py tests/test_successor_handoff.py tests/test_successor_recovery.py --tb=short -x exited 1 after 9 passes. Registered Apply produced awaiting_human_review and four offline calls totaling 20 input and 8 output. The new test read outcome at the top level. ArchitectBoundary.observe and the established delegated Apply tests put it under result. Frozen test returned to planning. No production API change.
- tests/test_successor_recovery.py tests/test_ledger_restart.py tests/test_resume_authority.py exited 0 with 19 passed including both fresh-process boundaries. These independent checks do not close the blocked handoff tasks.
- uv sync --frozen (offline) checked 93 packages. git diff --check exited 0. No live requests.


## Owner-authorized test correction

Changed only the lookup in test_registered_handoff to report["result"]["outcome"]. The expected awaiting_human_review outcome is unchanged. A byte-level replacement required the original SHA-256 and exactly one match. Comparing the complete manifest found just this one changed path, tests/test_successor_handoff.py, now b1776411ae24deea66da245a457efefe86aae7815e094f5df9b73720fc36e946. Independent PowerShell comparison confirmed all 217 entries. Refrozen sorted manifest SHA-256 0e72f9f7a29113b03236a6858c4e4c786e5ec727174d06f13c4afec1806f49ad. No change to ArchitectBoundary or the dispatch API.

- tests/test_successor_handoff.py tests/test_authority_dispatch.py tests/test_scheduled_execution.py --tb=short -k "not registered_handoff" exited 0 with 19 passed, 1 deselected.


## GREEN and inline review

All following commands exited 0. The pytest command prefix and short private temporary-directory convention above apply throughout.

- tests/test_successor_handoff.py tests/test_authority_dispatch.py --tb=short passed 16.
- tests/test_successor_handoff.py tests/test_scheduled_execution.py --tb=short passed 11.
- tests/test_successor_writes.py tests/test_successor_handoff.py tests/test_successor_recovery.py --tb=short passed 26 after refactoring. Independent comparison confirmed 217 hashes against the corrected freeze.
- UV_OFFLINE=1 uv sync --frozen checked 93 packages.
- uv run langgraph dev --allow-blocking --no-reload --no-browser --port <unused-loopback-port> served POST /assistants/search with HTTP 200 and unity_coder. The discovery wrapper exited 0 after stopping its own process tree.
- git diff --check and pnpm exec openspec validate authorize-verified-successor-writes --strict passed.

### Specification compliance, inline self-review

| Scenario | Result and evidence |
| --- | --- |
| Verified dependent writer | Pass. test_registered_handoff used installed-host discovery, the graph and real Git. Four simulated calls charged 20/8. Five distinct verification snapshots ended at pending human review. |
| Refactor after passing work | Pass. test_authority_original_and_successor showed two write admissions on one grant and denied a third. Both refactors in the registered path changed files and required new checks. |
| Absent authorization or invalid lineage | Pass. test_lineage_hold, test_dependency_holds, test_alias_never_integrates and test_recovery_limits held changed inputs, wrong actors, inactive permissions and stale evidence. The injected post-send race retained its third charge. |
| Parallel integration | Pass. test_parallel_disjoint began each pair on a shared snapshot and required integrated checks. Intervening foreign commits and path aliases failed. |
| Authority changes | Pass. test_recovery_limits distinguishes expiry before reservation, revocation after reservation, confirmed late charge and unresolved usage. A changed proof did not authorize another write. |
| Restart | Pass. test_restart interrupted immediately before and after the Git effect and opened two fresh processes per boundary. Duplicate writes were fatal in each child. Exactly two commits and 10/4 cumulative simulated usage survived. A changed evidence file prevented recovery. |
| Preserve historical policy | Pass. Legacy reopening kept the exact original permission. Replacing a grant failed integrity checks. No extension is inferred on reopening. |

### Code quality, inline self-review

- An early implementation only compared ownership and admission at capture. Bound the actual response files, checked existing worker changes against admitted content, verified exact call IDs and checked live work and integration authority again. Moved dispatch intent under the same authority guard, releasing it before transport. The focused suite above passed on the revised code.
- Verified blocking behavioral selection on sealed checks including a no-change refactor. Keep completion, disclosure and human decisions separate. The coordinator stores hashes and operation identities under the original run. Reopening uses the same trusted host and actual repository, with no grant replacement.
- The authority source had CRLF bytes. Kept unchanged lines byte-identical. Only the approved test lookup changed after the initial freeze.

### Engineering evidence for this correction

| ID | Scope and evidence |
| --- | --- |
| AUT-002 | Exact actor, operation, original grant and cumulative limits in test_authority_original_and_successor and test_recovery_limits |
| PLN-002 | Stage and producer dependencies in test_registered_handoff |
| A2 | Real schedule and shared snapshot in test_parallel_disjoint and test_scheduled_execution |
| A4 | Independent permission holds and unchanged human gate in test_lineage_hold and test_registered_handoff |
| B2 | Stale producer, frozen data and commit comparisons in test_dependency_holds and test_lineage_hold |
| B3 | Missing or changed verification in test_lineage_hold and test_restart |
| F1 | Two fresh readers per interruption in test_restart |
| F2 | Zero, known and uncertain usage in test_recovery_limits and test_ledger_restart |
| F3 | No replay or budget extension in test_restart and test_resume_authority |
| H1 | Offline doubles and independently frozen files |
| H2 | Real Git, disjoint parallel work and process restart in the focused suite |
| H3 | Dependency sync, graph discovery and regression gate below. Live M10 remains separate. |
| I1 | Legacy policy and extended journal matrix in docs/storage-compatibility.md |
| I2 | No migration or in-place enrollment. Legacy reopening in test_recovery_limits |
| I3 | Historical state retained without new rights in test_restart and test_recovery_limits |

No new dependency. No cost saving or live acceptance inferred from deterministic doubles. These rows address the corrective scope only.


## Final offline gate

- UV_OFFLINE=1 uv run pytest -q --basetemp <fresh-private-child> --tb=short exited 0 with 1,483 passed in 2,064.91 seconds. The earlier Superpowers control-interface failure did not recur. Its original cause remains unconfirmed.
- PowerShell Get-FileHash and the Python comparison matched all 217 frozen entries after the full suite. git diff --check and pnpm exec openspec validate --changes --strict exited 0 for both active changes.
- Repeated the initial HEAD, index, status and byte-hash comparison across 22 worktrees. All 21 other worktrees matched. In M10, HEAD and index matched. Among pre-existing changed paths only this correction's task checkboxes changed. All original rehearsal files were preserved.
- No model dispatch, live reservation, target changes, framework commits or publication. The rehearsal stays at 16/27 with task 4.2 held. Revalidate source pins, grants and admission separately after corrective Verify, sync and archive. No automatic replay.


## OpenSpec Verify — 2026-12-24

| Dimension | Assessment |
| --- | --- |
| Completeness | Superpowers 5/5 artifacts, 16/16 tasks, 1/1 added requirement mapped. |
| Correctness | All seven scenarios have code and test evidence in the Apply table. The verified dependent writer has an additional failing variant, W1 below. |
| Coherence | Owner opt-in, sealed checks, cumulative accounting, effect locking and restart follow the design. The history classification needs correction. No material pattern mismatch. |

Implementation mapping in src/unity_coder/core covers authority.py (Successor and successor_scope), successor_writes.py:37–152 (checks and lineage), :168–251 (assignment), :264–318 (write and integration), :333 onward and model_calls.py:128–181 (dispatch), local_executor.py:527–670 and :1238–1251 (coordinator and TDD). The three frozen successor suites exercise the seven scenarios. Apply recorded 1,483 passes. Verify independently matched 217 frozen hashes and reran uv run pytest -q --basetemp <fresh-private-child> tests/test_successor_handoff.py::test_registered_handoff tests/test_successor_recovery.py::test_recovery_limits[legacy] --tb=short (2 passed, exit 0). Strict change validation passed.

### W1 — A completed no-change refactor blocks the dependent writer

In a disposable offline copy of the sequential fixture from tests/test_successor_writes.py, run green(case), then return WorkerPatch({}, "no improvement needed") after the producer's normal simulated refactor call. Run refactor, final_verify and dependent code. The producer was complete, both checks referred to commit 66fcd7593e3767970975580eb41ba5e065db987b and the scheduler selected U2-system. Assignment._lineage rejected it with "Incompatible concurrent integration". There were two simulated sends, 10/4 tokens and unchanged dependent bytes. This was a safe refusal of legitimate work.

At successor_writes.py:126–130, cursor == base also matches a preceding completed receipt with identical before and after commits. Distinguish verified historical no-change receipts from current siblings using the operation and verification history. Preserve evidence checks and reject unrelated commits. Freeze a paired regression alongside tests/test_successor_handoff.py:11 before changing implementation.

Advisory result from inline review was zero critical findings, one warning, no suggestions and no skipped checks. Archive with W1 recorded. The live rehearsal remains held at task 4.2. No live approval or replay is implied.
