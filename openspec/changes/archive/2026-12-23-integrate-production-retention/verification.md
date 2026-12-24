# Apply evidence for integrate-production-retention

## Baseline and ownership

M08 codex/produce-character-preview at 018468d47af251d80926545ab2e0fc9f7da18433. git status --short --untracked-files=all listed 47 pending paths. Private snapshot records their digests and index 44c3a513f7120fb2ffcf7d3c2653afcc4395eb3d6f4797fdbcf5ffe0ad968935. Available space 173097230336 bytes. Retain all pending changes. Only extend the runner and production controls, add retention components, tests and documentation and update this change. Original Pip study is read-only. Confirmed review ec034511, replacement 79ea7d67, candidate deb52751 and handoff 81f5d8c1. uv sync --frozen checked 93 packages. uv run pytest -q -k "worker_knowledge or production_controls or calibration" passed 24 with 1272 deselected. Both exited 0 offline.

## Offline RED and freeze

uv run pytest --collect-only -q -k retention listed 22 checks. Initial output truncation closed the pytest pipe, so the command was repeated with full output capture. uv run pytest -q -k retention exited 1 with 21 failures and one passing M04 control. test_normal_publication_registers_handoff confirmed a real handoff was written with no automatic catalog registration. The other 20 failures were missing implementation imports, excluded from behavioral evidence. Froze conftest.py and tests/ (195 files) before implementation. SHA-256 of test-freeze.json is 9f993c19187fed365f7604965541d0d3d81226e86d112033e379c4a09d13f314. Implementation units cannot edit tests.

## Focused verification and original fixture

Catalog subset 3 passed. Publication with calibration checks passed 22 after correcting the missing persisted tier projection. Recovery passed 8 and cleanup passed 9. Operator --help passed. Reviewed docs against these transitions. uv run pytest -q -k "retention or worker_knowledge or calibration" passed 41 with 1276 deselected both before and after checking publication payload against disk, narrowing eligibility to the selected run and tidying imports. Frozen 195 inputs matched. All final commands exited 0.

With the original private PREVIEW_PRIVATE, PIP_STAGE=calibration2, PIP_RUN=r4 and trusted PIP_APPROVED, PIP_REPLACEMENT and PIP_HANDOFF, uv run python scripts/verify_character_preview.py audit exited 0 read-only. Verified candidate deb527519c995e57f5986c832ef7580ab19cc7dd20f3689db8741f720673b449, handoff 81f5d8c1a5cdd645885c3b954697cfaeb2498584d78b611ed1022c6d9f6be992 and build 2809cfbd57559e9d5827eced62b97b73db081de8e8e010d14261a4f92e2e25f1 with nested conversion pins. Archived produce-character-preview verification SHA-256 868ea101c1c17e076c12f4276d1ec63aa65966cc045100c8dc80d541547bca35 records rejection of r3 and approval of this r4 composition only. Initial private inventory contains 7515 original file digests.

## Pip rehearsal

Private commands ran from M08 with the frozen environment. Used .venv/Scripts/python.exe -B - for host calls. Copied both historical handoffs and their pinned inputs after verifying source hashes. Called verify_character_preview.register_preview on each using the original trusted handoff pins. The separate synthetic fresh publication test exercised automatic registration without import. Pip used historical registration to avoid fabricating new observations. Store.register linked r4 to its handoff, 60 supplemental files (including settings and supporting inputs, first pinned in this rehearsal), approval and scope. retain_decision projected the archived rejection and acceptance only after checking the archived evidence digest and exact host bindings. Repeating the import and decisions left catalog SHA-256 d8f159e12a90f3461324472a9949cc3a276190e8e22a8e6ed0faeee290ac4c10 unchanged. The verify-integrated-media hold references r4. Only Store.scratch created disposable output.

With RETENTION_PROJECT=character-preview, RETENTION_RUN=r4, RETENTION_ACTOR=operator and RETENTION_UNUSED=scratch/one.png, used distinct private staging, vault and restore roots. Each write grant was limited to its operation and subject. Commands in order, exit 0.

- uv run python scripts/production_retention.py preserve --pin deb527519c995e57f5986c832ef7580ab19cc7dd20f3689db8741f720673b449
- uv run python scripts/production_retention.py report --summary
- uv run python scripts/production_retention.py preview
- uv run python scripts/production_retention.py execute --pin 732fcc94cec0f0e0e47a1566996ce1b8d18d45cdd42f7f547e306b556ae97b61
- scripts/production_retention.py restore --pin 6ed8a44b8ec1086015d7818895cdcdd7924fecb61796f65b3e103d16c4b44e36 via runpy.run_path under a Python audit hook denying original and staging file reads and enumeration. Both negative controls raised PermissionError. Recovery and comparison made no further blocked attempts. This checks process reads, without changing OS permissions.

Report and preview agreed on 740 entries, 377004411 logical bytes, 310342197 unique physical, 66662214 repeated, 310341797 protected, 400 eligible and zero unknown. Logical breakdown in bytes was r3 historical 182937345, permanent handoff 182978629 and accepted supplements 11088006, operational hold 31, disposable 400. All 1132 stage hashes matched before and after preview. Owner allowed only one generated unreferenced scratch file. Rechecked plan and scratch/one.png SHA-256 7f5b2be60797be54f5b66c9ed52fc11ccb2079c0c4fbe737331b4636ec5464ae. Receipt confirmed 400 bytes removed and no failures or skips. Only catalog and that file changed.

Recovery verified all 400 files, 14 review pins, 27 replacement pins, 55 calibration pins, 216 handoff files, 32 candidate pins, three scene reference GUIDs against restored metadata, all 36 original receipt digests, historical capture origins, owner scope and full build. No regenerated receipts, new execution or release authority. Storage in file bytes after execution was 406212348 staging including unregistered audio-study caches, 157270355 separate vault including records and 194066635 restored. Excluded generated caches from the package and left them untouched. All 7515 original file hashes matched (inventory aa936394560724b48282ef9b3bffb83f5f95ade4be1b23860205e7b44ac96fc4). Rollback uses the original unchanged study and archived pins. Independent recovery protects against workspace loss on this device only.

## Scenario review

Reviewed the eleven delta scenarios against behavior before the code quality pass.

- Track active work, apply a decision, reconcile existing or uncertain outputs — normal fresh publication, tier/restart and unknown provenance checks plus Pip repeat registration. Holds, reservations and checkpoints remain operational. Shared accepted inputs remain protected. Earlier rejection remains visible.
- Recover after workspace loss, interrupt preservation, detect damage — source rename and independent Pip recovery, interrupted retry, object corruption, unsupported version, escape, authority and pin checks. Originals remain protected by the accepted dependency closure even before manifest publication.
- Preview selection and resolve conflicting references — identical snapshots and plan, physical and repeated totals, explicit references, unresolved consumers and active holds. Unknown files never gain engine ownership.
- Execute approved plan, stop stale actions, reconcile interruptions — one authorized removal, synthetic replay, stale content, authority, links, writer and changed reference checks. Partial interruption leaves a persistent hold. Reconciliation checks confirmed absence and surviving bytes. Unknown loss cannot produce credit. The frozen interruption test exercises the hold after restart, not a live interruption of Pip.

Quality review found two areas to tighten. Bound the producer payload to the actual handoff and trusted review and replacement pins. Restricted disposable selection to the current run. The focused rerun above covers the changed components. Host guards serialize managed publishers and cleanup. The M04 guard is acquired by reclaim itself, with current permission and reference callbacks. This assumes cooperating private writers. Uncoordinated activity must be held externally. Exclusive scratch creation, adapter path comparisons and per-file checks avoid adopting imported content. Interrupted attempts can leave private partial copies for diagnosis. No bulk cleanup or inferred permission. Historical import requires verified host pins. Raw evidence remains intact. No new dependency or core stack coupling.

KNW-006 demonstrated. F6 covers isolated retention and restart here, G4 covers preserved sources and authority boundaries. I1 covers version 1 catalog and package records and rejected invalid inputs. I2 covers repeatable copy and recovery with original pins. I3 covers inspection of earlier history without granting resume or delivery. These are scoped contributions, with broader migration and delivery checks outside this change.

## Offline regression and discovery

uv sync --frozen and uv run pytest -q offline exited 0. All 1317 tests passed in 1392.02 seconds. The full run overlapped review refinements. The separate 41-test rerun used the final code. No creative tool launch or paid call. uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port> returned HTTP 200 with unity_coder from POST /assistants/search. Stopped only the spawned process tree and confirmed the local port closed. Discovery check exited 0.

## Final scope

pnpm exec openspec validate integrate-production-retention --strict, git diff --check, git diff --cached --check and the 195-file freeze comparison exited 0. Final original inventory matched all 7515 hashes. HEAD and index remained unchanged. Of 47 pre-existing pending paths only this checklist and the untracked preview runner changed. Removing the added registration block in memory reproduced the original runner SHA-256 f24a6dfc01d9c3f330d92d84d4528905db21415f35430f82b11ae6ba8d6ab968. The production controls diff is additive. No unrelated edits, staging, commits or publication.

No outstanding Apply blocker. Request independent OpenSpec Verify, sync and archive separately. M08 still requires verify-integrated-media. M09 delivery remains separate.
