# Release baseline operations

Use this procedure for the M11.1 handoff. It compares a fixed Git tree with original evidence and separately checks the current repository. An eligible observation grants no rights to release, spend, transfer, change refs or clean a checkout.

## Trust and prerequisites

Use a reviewed copy of scripts/release_baseline.py, Python 3.12, Git and a trusted local repository with all required objects. Use the locked framework setup for tool version evidence. Keep a private directory outside every checkout with restricted access and hard link support. Do not use a shared temporary directory for evidence. Set the current directory to the framework worktree. Close writers during collection. The code uses read-only Git queries and does not fetch missing objects. Use trusted operator configuration, PATH, Git helpers and an authenticated read-only origin connection. No credentials belong in the origin URL.

The operator supplies a UTF-8 JSON policy independently of the manifest. Review the pins against a separate handoff record. Do not derive approval from the manifest being checked. Changing the policy, including formatting, requires a new capture. Keep the exact policy bytes, returned manifest pin and reviewed tool identity separately.

| Field | Trusted input |
|---|---|
| origin | Exact credential-free HTTPS origin or absolute path to an operator-controlled local bare repository for offline use |
| default | Remote symbolic HEAD branch name without the refs/heads prefix |
| tips | Map of main, the default branch, codex/rehearse-end-to-end-production and codex/post-m10-readiness to full commit IDs |
| parent, reference | Original study parent and original M01 reference, respectively |
| inventory | SHA-256 of the exact binary output of git ls-tree -rz on the approved audit commit, including final NUL |
| report | Tracked relative path of the M10 verification report |
| assessment, measured, committed | Full original assessment, original measurement and committed M10 source digests |
| count | Number of measured files |
| owners | One entry per registered checkout. Each key is its resolved absolute path in forward-slash form, each value is a two-item array of responsible operator identifier and the literal string preserve. Include clean, detached and current checkouts. |

The owners map is private. For example, map each resolved path to ["workspace-owner", "preserve"] only after that declaration is confirmed. Use explicit declarations, never infer responsibility from Git authorship. Keep a record of the chosen disposition even for inactive checkouts. Version one allows preservation only. Unknown ownership blocks capture. To obtain the inventory digest without shell text conversion, run the following command with a separately reviewed audit ID.

```powershell
python -c "import hashlib,subprocess,sys; print(hashlib.sha256(subprocess.check_output(['git','ls-tree','-rz',sys.argv[1]])).hexdigest())" $auditId
```

For this handoff, the audit is bc44c7a6c065b667cddfe7cf43e6cdd11980acbc and the reviewed inventory is c78037af4b27c9e500d39c063c50bdc5271d51f8ad02da39a9e006a6071dde03. Its direct parent is 334460fee6fc660bfb4dce37f236108f4908d0f5. The [M10 record](../openspec/changes/archive/2026-12-30-rehearse-end-to-end-production/verification.md) supplies the original parent and assessment. The [audit](post-m10-readiness-audit.md) supplies both measurements over 396 inputs. Keep d7a76f59ff0a8a84d456b3339efc1c82d923c9fd as the M01 reference. Review all entries before accepting a new inventory pin. Tracked synthetic fixtures and approved archived previews are part of this tree. A filename screen alone cannot classify arbitrary content.

## Capture and independent readback

First rehearse against a disposable clone with a local bare origin. Keep the reviewed audit and study refs, set the policy origin and owners to the disposable configuration and confirm the bare repository has the expected default and main tips. Use a new policy and output for the real repository. A local observation cannot establish the state of GitHub.

Use canonical absolute file paths without parent traversal or links. Resolve the existing private directory first and append the new filename. Supply the policy and output paths in the variables below. Run the second command in a fresh process with the independently retained pin. Both commands need a current observation of the selected origin. Neither command requires a model or game engine.

```powershell
uv run --frozen --offline python scripts/release_baseline.py capture --repo . --policy $policy --out $manifest
uv run --frozen --offline python scripts/release_baseline.py check --repo . --policy $policy --out $manifest --pin $pin
```

Success returns exit 0 with scope baseline-only, the manifest pin, source inventory digest and counts. Share only the redacted summary and documented evidence limits. The private version-one record contains paths, custody identifiers, exact source entries and locks, change fingerprints, environment, observation time, ancestry and evidence references. It contains no pending file bodies. A new observation time changes the manifest pin, even when source is identical. The source digest remains stable across locations.

### Optional private probe journal

For a new investigation, choose a fresh file for each command. Use an existing operator-controlled private directory outside every checkout. Keep that directory stable throughout the command. Protect it from concurrent writers and retain the file with the private command record, including UTC start, exit and end. Supply canonical absolute paths without links, device aliases or alternate streams. An existing destination is never reused.

```powershell
uv run --offline --no-sync python scripts/release_baseline.py capture --repo $repo --policy $policy --out $manifest --diagnostics $captureLog
uv run --offline --no-sync python scripts/release_baseline.py check --repo $repo --policy $policy --out $manifest --pin $pin --diagnostics $checkLog
```

Use the independently saved capture pin in a fresh process. The optional file contains version 1 JSON lines. Match start and end by seq within that file. Offsets and elapsed times are monotonic seconds. Nested durations overlap. An unmatched start means incomplete evidence. Early registration and unsafe location failures can occur before any file exists. Recording ends before publication. A ready-to-publish observation still needs the actual exit and manifest checks. Timings never enter the manifest.

| Example reason | Interpretation |
|---|---|
| version-pnpm-timeout | Python reported a timeout on the pnpm version command. The limit remains 15 seconds for uv, node and pnpm and 90 seconds for Git. A Windows child can keep an output pipe open after the launcher times out, so elapsed time can exceed the limit. |
| version-uv-launch or version-node-access | A resolved tool could not start or access was denied. An optional tool absent during discovery still records null in the manifest. |
| git-exit or version-git-invalid | A Git command returned a failing status or the Git version response was invalid. More specific checkout and ref reasons retain precedence. |
| policy-access or policy-invalid | Inspect policy readability or encoding privately. |
| diagnostics-location or diagnostics-write | Creation was unsafe or failed, or recording could not finish. Preserve partial data and stop. |

The journal carries safe categories and available numeric status only. Keep paths, raw commands and streams private. Neither a slow operation nor a historical check-inputs-access-and-git response establishes a timeout. Never retry automatically or use diagnostic success as qualification evidence.

## Interpretation and recovery

- Exit 2 means blocked. Check the reason, selected origin, complete local ancestry, declared owners, path safety, access and pin provenance. A checkout identifier is the first 16 hex digits of SHA-256 of its resolved forward-slash path in UTF-8. Resolve it privately.
- Any changed checkout, tool environment, remote tip or policy requires review and a fresh observation. Preserve older records with their original timestamps. No check spans an atomic transaction across Git repositories. Writes that change and revert between samples can escape detection.
- Stop on a partial file or unexpected version. Use a new external destination after investigation. Version one supports read and compare only, with no resume or migration. Roll back by using the last reviewed tool and complete evidence in isolation. Never restore over local work.
- The check compares the published assessment and input digests. Private study receipts are outside its scope. It cannot renew historical decisions. Qualification in two environments and an actual rollback drill remain M11.3 work.

### Locating a blocked baseline

Use the exit status and JSON `state` to decide whether to stop. Exit 2 and `blocked` still require investigation. Some `reason` strings now carry a suffix, so consumers comparing the entire older string must handle both forms. Never treat an unfamiliar reason as permission to continue.

| Example reason | What to check privately |
|---|---|
| `remote-ref-drift-head` | The symbolic HEAD target or its observed commit disagrees with the approved mapping. |
| `remote-ref-drift-main` | Compare the main branch tip with the trusted policy. |
| `remote-ref-drift-default` | Check the distinct default branch tip. If HEAD mirrors that changed tip, the branch is the affected object. |
| `divergent-ref-main` | Review main's ancestry against the pinned audit commit. A missing local object can instead produce `inspect-ref-main`. |
| `unavailable-checkout-<id>` | Match the checkout ID to the private custody map. Verify registration and access without pruning the checkout. |
| `checkout-drift-<id>` or `manifest-drift-<id>` | Inspect the identified checkout for changes during collection or since the pinned observation. Preserve the earlier record. |

For simultaneous remote mismatches, the role order is head, main, default, m10, audit. The named main, M10 and audit branches retain their labels if also the default. The reference role identifies the original compatibility anchor during ancestry checks. No raw branch names from untrusted observations are echoed.

At a failing checkout stage the first affected ID in lexical order takes priority. Use the 16-character identifier described above. For example, `resolve-owner-<id>` calls for a custody declaration and `inspect-checkout-<id>` calls for an access or local-state check. Fix one issue under the appropriate authority and recheck for others.

If the failure cannot be reliably assigned, the reason remains at stage level. For example, `remote-ref-drift` can indicate malformed observations. `manifest-pin` means the supplied pin does not match the record. Verify its provenance before investigating individual checkouts. Never share the private policy, paths, owner declarations or raw Git errors.
