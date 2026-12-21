# Preservation verification

## Starting evidence

The isolated codex/preserve-framework-baseline worktree starts at d7a76f59ff0a8a84d456b3339efc1c82d923c9fd. Git inventory and backup preceded any source writes. The original planning files remain in their original checkout. Only the copied task list tracks this execution.

- Exit 0 for git worktree list --porcelain, git branch -avv, git --no-optional-locks status --porcelain=v1 -uall per checkout, git bundle create <private>/start.bundle --all and git bundle verify <private>/start.bundle. The bundle contains complete history. The restricted private folder holds index copies, pending bytes and the independently hashed manifest 674ab205eeb90b15bf6867485d510072e0120a0706dc31c2ec2aece6335360ce.
- git merge-base HEAD <tip>, git log --left-right --cherry-mark --format=%m%H HEAD...<tip> and git rev-list <tip> --not HEAD succeeded across 27 local and remote-tracking refs including the symbolic remote HEAD. All 12 local tips are ancestors or identical. Three remote-tracking tips outside HEAD have 72, 1 and 10 right-side commits respectively, 82 distinct. The private map indexes their paths and dispositions. Defer the full set pending review of mixed historical source and target content. No remote fetch or integration.
- The 24 tracked recovery edits comprise three docs, thirteen implementation files and eight tests. Retain them with src/unity_coder/core/compact_edits.py and tests/test_compact_edits.py as separate recovery material. docs/decisions.md contains pending D-33, which has no new authority. Retain the unrelated user handoff separately. The twelve M01 planning files stay outside the reference.

## Test freeze

The initial default Windows temporary directory stalled in conftest.py during temporary directory creation. Interrupted diagnostic attempts have no evidentiary weight. Use UV_OFFLINE=1 and PYTEST_ADDOPTS=--basetemp=<fresh-private-child> with a unique, previously nonexistent directory per run.

uv run pytest -q tests/test_framework_baseline.py exited 1 before implementation. Six setup errors identified the absent framework_baseline module. Frozen cycle set consists of tests/test_framework_baseline.py only, SHA-256 04104E3BBD611E0D711BF55BF3B57FDB1E8663DD5EF01283E83675670624DBFB.
## Recovery rehearsal and inline specification review

After correcting Windows path separators in PYTEST_ADDOPTS, uv run pytest -q tests/test_framework_baseline.py exited 0 with six passes, then passed again after refactoring. The frozen digest matched. With the private kit as the parent directory, uv run python ../capture.py, uv run python ../restore.py and uv run python ../check.py exited 0. These local drivers use the public functions in scripts/framework_baseline.py. The recovery procedure is as follows.

1. Verify the independent start.json digest above and pins.json SHA-256 7cdb376fc97c3f16116790be122630b03389a7f981c84165a79fe9423968aa09 before trusting the per-checkout manifest digests. Use the logical branch suffix as the private directory for this inventory. The private start.bundle and individual source bundles are rollback material. Never overwrite an original.
2. Compare capture outputs with the independently recorded heads, logical index hashes and per-path status and raw digests. All eleven matched. The tool rejected missing ownership and links in fixtures. Git trust for older checkouts was scoped to each known path for this process.
3. Call restore(store, fresh_destination, digest) with each pending checkout's pin. The recovery base 3dc7c91af37b85cf0050c698535d25d460ddeeb7 recovered 26 paths, the original base 1c16015 recovered one and the planning base d7a76f5 recovered twelve. Stage identities and raw hashes matched. Synthetic tests also recovered different working and staged bytes, deletion, empty and binary files and rejected corrupted material and existing destinations.
4. Call restore with clean=True twice using the design pin. Both independent copies have no object alternates and returned tree 1f2490b121a5805b9cf8a0d92f42eac6ad680adb at the full design revision above. No pending layer is selected. This is the unoptimized input to J1. The ordered integration list is empty until measurement and authorization.
5. Recheck originals. The initial manifest still matches, excluding only the newly authorized worktree and its branch. Synthetic tests reject unexpected private receipts, target assets and duplicate patch application by classification. The real deferred counts match the independent map.

Inline self-review against framework-source-preservation found the inventory, disposition, reconstruction, drift, contamination and no-promotion scenarios covered. ARC-003 and G1, G2 and G4 pass for this preservation rehearsal. Recheck them against any future integrated candidate. G3, H1 and full M01 remain open. No change to runtime authority, contracts, budgets or delivery.
## Inline quality review

Self-review covered independent object storage, explicit ownership, read-only Git operations, link and output boundaries, tamper checks and failure behavior. The initial implementation needed stronger isolation of output destinations. The refactor rejects destinations beneath existing checkouts, verifies payloads before writing a recovery checkout and checks even ignored extras in a clean candidate. Repeated focused tests passed with the same frozen hash. No new package or runtime dependency.

uv run python ../audit.py exited 0. It verified all independent pending payloads, all eleven manifest pins, bundles and staged and working payload digests. It compared all 484 tracked working files byte-for-byte between the two clean copies and confirmed two nested restore destinations were refused before creation. The private mapping digest is 950eeb7224825376af7f52916f0471142704924eb1cc909d8b8c8579238f77a4. Reviewed scripts/framework_baseline.py SHA-256 is 15461E367612DFD1656429AED19D0180F180018C2BE29C6BA5D6875F99F8B5EC.

Use only trusted local repositories and a restricted parent directory. This run used a user-only Windows ACL. Caller review supplies owners and reference selection. Ignored runtime state is outside recovery scope. Unsupported links, conflicts, hidden index entries and ambiguous layers stop capture. The kit is local to this machine and contains private history. Only redacted evidence belongs in source control.

## Final checks

- uv sync --frozen with UV_OFFLINE=1 exited 0, checking 93 packages. uv run pytest -q exited 0 with 726 passed and 16 skipped in 744.19 seconds. One existing PytestCollectionWarning concerns the TestResult dataclass imported by tests/test_human_review.py.
- The pinned CLI was unavailable to pytest at initial collection. After installation from cached pins, uv run pytest -q tests/test_delegated_apply.py -rs exited 0 with 14 passes. uv run pytest -q tests/test_final_review.py::test_verify_reuses_judgement_and_requires_exact_human_pass -rs exited 0 with two passes. uv run pytest --collect-only -q listed 742 cases. All 742 passed across these runs. No live engine or provider was used.
- With PYTHONUTF8=1, uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> served the graph. A local POST to /assistants/search returned HTTP 200 with unity_coder. The probe exited 0 after intentionally stopping its server process tree. No natural server exit is claimed.
- pnpm exec openspec validate preserve-framework-baseline --strict exited 0. The final uv run python ../check.py exited 0 with the original start digest unchanged. No integration, cleanup, promotion or push was performed.

## OpenSpec Verify

| Dimension | Status |
| --- | --- |
| Completeness | Five artifacts and 10/10 tracked tasks complete. All three added requirements have evidence. |
| Correctness | Three requirements mapped, seven scenarios verified through tests and the private recovery rehearsal. |
| Coherence | The offline tool and frozen tests follow the design. Reference selection and policy review remain with the operator. No graph or runtime behavior changed. |

- Inventory before consolidation. scripts/framework_baseline.py lines 68–152 and tests/test_framework_baseline.py lines 43–68 and 83–111 cover mixed layers, missing owners, invalid paths and original integrity. The private inventory supplies the branch ancestry and reviewed dispositions.
- Reconcile every source delta. scripts/framework_baseline.py lines 42–50, 140–152 and 162–170 and tests/test_framework_baseline.py lines 71–80 and 113 onward cover equivalent patches, unique commits and contaminated candidates. The historical mapping and pending policy dispositions are recorded above.
- Reversible reconstruction. scripts/framework_baseline.py lines 155–210 and tests/test_framework_baseline.py lines 43–98 cover recovery, drift and tampering. The two-copy audit and original manifest comparison confirm the successful path without promotion.

Fresh uv run pytest -q tests/test_framework_baseline.py passed six cases. Both uv run python ../audit.py and uv run python ../check.py succeeded with the recorded digests and 484 matching files. Strict change validation passed. No critical findings, warnings or skipped Verify checks. Ready for archive within the preservation scope.
