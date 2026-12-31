# M11.1 Apply verification

## 1.1–1.2 Preflight

On 2026-12-30 git rev-parse HEAD HEAD^ HEAD^^ and git diff --name-status HEAD^ HEAD exited 0. bc44c7a → 334460f → a24b993, only docs/post-m10-readiness-audit.md added. Private pre-Apply snapshot b7cace1ed1729eb6b0bc95507c2c251c728492eff642752d193b01131e588c58 covers 24 worktrees, heads, index entries, status and pending hashes. No pending work imported.

uv run --frozen --offline pytest -q tests/test_framework_baseline.py tests/test_framework_compatibility.py --basetemp ../ref --tb=short exited 0, 16 passed. The initial default-temp invocation was slow. Subsequent suites use unique short private temp roots. M01 reference d7a76f5 and M10 assessment 28692516 remain historical. Private captures, receipts, credentials and user edits stay outside the baseline.

## 1.3–1.6 RED and test freeze

uv run --frozen --offline pytest -q tests/test_release_baseline.py tests/test_release_identity.py --basetemp ../red -x --tb=short exited 1. Both modules collected. test_refs_custody_round_trip reached the first capture and expected success. The absent scripts/release_baseline.py returned 2 (missing file). Before any production edit, freeze both files including all synthetic fixture builders.

- tests/test_release_baseline.py SHA-256 cb0f2a2dfa393243eb621cf2f7a31b3355683579c43ce541732391383974bcad
- tests/test_release_identity.py SHA-256 9be7b12d9ec030ca348255640b231cfe3b0b88c980dfb6ebc6277554ab10635b

Scenario map in spec order. Related tips and separate work use refs_custody_round_trip. Remote uncertainty uses refs_stale_missing_and_divergent. Unresolved checkout uses custody_missing_and_drift and custody_change_during_collection. Complete source uses location_independent_source and verified_inventory_and_tamper. Invalid inventory adds private_file_even_under_reviewed_tree. Historical identity uses verified_inventory_and_tamper and wrong_sources. Restart and interruption use round trip, tamper and custody_redirect_and_partial.

## 2.1–2.3 Implementation and GREEN

Integrated ref, custody, source and readback paths in scripts/release_baseline.py before exercising their shared CLI round trip. All commands used uv run --frozen --offline pytest -q with --tb=short -x and exited 0.

- tests/test_release_baseline.py -k refs --basetemp ../g-refs (2 passed)
- tests/test_release_baseline.py -k custody --basetemp ../g-custody (4 passed)
- tests/test_release_identity.py --basetemp ../g-identity (4 passed)
- tests/test_release_baseline.py tests/test_release_identity.py --basetemp ../g-both (9 passed)

The initial slow default-temp reference run was stopped after the isolated rerun passed. No claim of success for the stopped process. Inspection of the new layer reader identified that a status refresh can invoke filters. Refactor inside the script to use raw working bytes and read-only index inspection.

## 2.4 Refactor

uv run --frozen --offline pytest -q tests/test_release_baseline.py tests/test_release_identity.py --basetemp ../refactor --tb=short exited 0. All 9 passed again. Get-FileHash confirmed both frozen files unchanged. Raw records now include staged deltas, per-file working hashes and untracked hashes separately. No status refresh is used for capture.

## 2.5 Operator walkthrough

uv run --frozen --offline python scripts/release_baseline.py --help exited 0. Used a local bare origin populated from the four reviewed commit IDs and a new clone on the audit branch. First capture returned 2 with private-output-required. The supplied parent path retained two dots after absolute conversion and differed from the resolved location. Confirmed no output. Resolved the external directory first and clarified docs/release-baseline.md. Both commands below exited 0 on the disposable profile.

- uv run --frozen --offline python scripts/release_baseline.py capture --repo <sample> --policy <policy> --out <manifest>
- uv run --frozen --offline python scripts/release_baseline.py check --repo <sample> --policy <policy> --out <manifest> --pin <retained-pin>

Independent Get-FileHash matched 9bc155904fdbbd3858c83449147c6d0e50a1600e6c344c22c5c5277121112604. One checkout, 1124 tracked entries, source c78037af. This covers only the local fixture.

## 3.1 Spec compliance self-review

Reviewed in spec order against both new suites. Ref identities are observed twice with ancestry and deltas. Detached and edited checkout custody is separate from the tree. Inventory binds modes, paths, hashes, locks and exclusion reasons. Independent measurement reconstruction distinguishes historical identities and published references. Fresh readback compares the complete canonical record with no operational authority. The ten scenarios mapped above passed offline. The disposable audit-tree check also reproduced the measured and committed digests. F1 and the F2 inventory path require current observation for 3.4. No general release claim.

## 3.2 Code quality self-review

Reviewed read-only Git invocations, object and path handling, non-overwriting hard-link publication, redaction, drift detection and failure paths. Filter risk addressed in 2.4. Rejected parent traversal documented in 2.5. Assumes trusted Git configuration, operator policy and private output directory. Cannot detect write-and-revert between samples or classify arbitrary secrets by filename. Reviewed tree pin is essential. git diff --exit-code -- scripts/framework_baseline.py scripts/production_rehearsal.py exited 0. Both frozen hashes still match. No independent reviewer used.

## 3.3 Full offline regression and discovery

uv run --frozen --offline pytest -q --basetemp ../all --tb=short exited 0, 1837 passed in 2477.10 seconds. Private full.log retained. uv run --frozen --offline langgraph dev --allow-blocking --no-browser --no-reload --port 63191 ran on loopback. POST /assistants/search returned 200 and listed unity_coder. GET /assistants/unity_coder/graph returned 200 and 13 nodes. Probe exited 0 and stopped only its test server tree. Private graph.log retained.

The operator explicitly confirmed workspace-owner responsibility and preserve-in-place disposition for each of the 24 registered checkouts. Policy 7768ace9 was generated against the private pre-Apply path set and matching HEADs. No rights to clean, promote, publish or change refs.

## 3.4 Live handoff comparison

At 2026-12-30 09:14:53 UTC, the fixed audit handoff bc44c7a6c065b667cddfe7cf43e6cdd11980acbc matched tree 919fd4060df2ef44fdae38a552e926535f3a7fb1. Fresh origin observations resolved symbolic HEAD to codex/framework-implementation at bc01d51 (33 commits behind the audit), main at 1183f78 (39 behind), M10 at 334460f (one behind) and audit at bc44c7a. All are ancestors. The retained M01 reference d7a76f5 is 15 commits behind. Full identities and deltas are private. Offline flags apply to package resolution. The tool explicitly queried origin without fetching.

- uv run --frozen --offline python scripts/release_baseline.py capture --repo . --policy <private-policy> --out <new-private-manifest> exited 0.
- Get-FileHash independently matched the returned pin. Stored the pin separately. uv run --frozen --offline python scripts/release_baseline.py check --repo . --policy <private-policy> --out <private-manifest> --pin <retained-pin> exited 0 in a fresh process.
- Both returned eligible for baseline only. Manifest 88cc4ed9a3465dedfc2d9bb7eb9478fcac3dd9c6fc321b3b9ab90192fb2b09b1 and source inventory c78037af4b27c9e500d39c063c50bdc5271d51f8ad02da39a9e006a6071dde03. All 1124 tracked entries, five required dependency and version inputs and 24 owner dispositions accounted for. Windows, Git 2.44.0.windows.1, Python 3.12.16, uv 0.13.9, Node 24.22.3, pnpm 11.25.0, OpenSpec 2.0.0.
- Private pre/post comparison via git --no-optional-locks and Python SHA-256 exited 0. All 23 earlier worktrees matched, including the three with pending changes. M11 HEAD and index matched. Only the task list, this log, two frozen suites, maintainer script and operator guide differed. No user files were imported or cleaned.
- The check applies to that observation window. Recording these final task and evidence edits changes the M11 working layer. A new current check requires a fresh observation with a new external output. No historical record was changed.

## 3.5 Acceptance summary

- ARC-001 and ARC-003, G1 and G2 — M11.1 inventory and boundaries met. Reviewed source, unique ancestry deltas, exclusions and preserve-only custody are separate from private pending contents.
- ARC-004, G3 and G4 — version-one readback, fail-closed drift checks and rollback identities met for baseline scope. No migration or action authority. Qualification in two environments and actual rollback drill remain M11.3.
- I1–I3 and J1 — preserved original compatibility, historical and workload references. The 396 measured inputs explain the original 51b19321 and committed 312379ed identities against the published report. No new assessment or inspection of private study receipts. No models, spending, delivery or release.
- pnpm exec openspec validate establish-release-baseline --strict, pnpm exec openspec validate --all --strict and git diff --check exited 0. 28 items passed. git status --short -uall and private hash comparison accounted for the planned untracked files as well. Frozen tests unchanged. Private full.log digest 813da5b1 and graph.log digest 75ade03a retained.

M11.1 Apply complete only. Independent OpenSpec Verify, sync and archive remain separate. No M11 milestone completion claim.

## OpenSpec Verify — 2026-12-30

**Ready for archive with one warning.** Zero critical issues, one warning and zero suggestions. This review covers M11.1 only. The baseline decision remains limited to the original observation window.

### Completeness

All five Superpowers artifacts and 16 tasks are complete. Reviewed all five requirements and ten scenarios. The read-only source tool, operator procedure and two frozen test modules are present. Strict validation passed for the active change and all 28 pre-sync items.

### Correctness and coherence

| Requirement | Scenario evidence and result |
| --- | --- |
| Pin the handoff and observed branches | observe and lineage compare fresh remote state, ancestor relationships and changes. test_refs_custody_round_trip and test_refs_stale_missing_and_divergent cover related, missing and divergent tips. Blocking works. See W1 for identification. |
| Account for every checkout | registered, layer and custody separate staged, working and untracked state. The detached round trip and custody tests exercise missing declarations and concurrent drift. See W1 for unresolved checkout diagnostics. |
| Prove complete and portable source coverage | source binds the Git inventory, raw blobs, modes, locks and environment. Location, inventory tampering and private-file tests passed. An approved inventory remains necessary for content classification. |
| Preserve historical evidence identity | source and lineage check the original parent, measured subset and published assessment. Wrong-source and tamper controls passed. The approved handoff still matches 1124 entries and 396 measured inputs. |
| Bound baseline verification | execute and publish compare the caller-held pin, independently reconstructed record and fresh observations. Restart, partial record, redirected output and altered data tests passed. Verification grants no action rights. |

The four design decisions remain consistent with the maintainer-only implementation. No runtime or migration changes. Fresh command `uv run --frozen --offline pytest -q tests/test_release_baseline.py tests/test_release_identity.py tests/test_framework_baseline.py tests/test_framework_compatibility.py --basetemp ../verify-baseline/tmp --tb=short` exited 0 with 25 passes. Frozen hashes matched. Rechecked the private manifest and policy digests, the source inventory against Git, full suite and graph log hashes, and M11 input bytes excluding the later checklist and log edits. The 1837-pass suite and graph discovery are Apply evidence. No new remote observation or claim of present release authority.

### W1 — Identify the failing ref or checkout

A disposable Verify probe supplied a mismatched main tip and then a mismatched stable tip separately. Each exited 2 with the same remote-ref-drift reason. A simulated unavailable registered checkout returned unavailable-checkout with no identifier. No positive record was created. The two scenarios “Remote uncertainty or divergence” and “Unresolved checkout” require the affected object to be identified. The earlier Apply review confirmed denial but missed this part of the reporting contract.

In scripts/release_baseline.py, update observe and lineage to distinguish the affected approved ref or symbolic HEAD. Carry the existing safe checkout identifier through registration and drift failures in registered and execute. Add negative controls in tests/test_release_baseline.py for distinct ref and checkout diagnostics without exposing paths or credentials. The current assertion at line 108 requires only a nonempty reason. Keep all denial and preservation checks. Track this correction separately.
