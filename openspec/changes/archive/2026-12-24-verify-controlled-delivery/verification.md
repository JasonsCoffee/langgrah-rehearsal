# Controlled delivery — Apply record

## Baseline

Recorded all 21 worktrees with HEAD, index inventory, status and SHA-256 of pending files. M09 on codex/review-playable-candidates at fca8cb9014faaa6a04a8ec6b8799eccb179f36d3 had 55 pending paths and index inventory 312026557b341ce13e1d6189ccc4ddaba31334e232daffb208b3bdac1f5b8f02. Used UV_OFFLINE=1 and fresh short pytest roots with cache disabled.

- `uv sync --frozen` exited 0, 93 packages checked.
- `uv run pytest -q tests/test_final_review.py tests/test_production_review_delivery.py tests/test_playable_archive.py` exited 0, 37 passed in 325.80 s.

## Test ownership

Each of `uv run pytest --collect-only -q tests/test_delivery_verify.py`, `uv run pytest --collect-only -q tests/test_delivery_archive.py` and `uv run pytest --collect-only -q tests/test_delivery_transfer.py` exited 0 (3, 2, 2 collected). `uv run pytest -q -k delivery` exited 1 with 7 failed and 17 passed. Six real accepted-run fixtures reached the absent controlled host interface. Task reconciliation silently collapsed duplicate references across sources. A separate disposable probe removed the required code vote while preserving aggregate acceptance and Verify still accepted the completion. Added this regression before freeze. `uv run pytest -q tests/test_delivery_verify.py` exited 1 with three behavioral failures (duplicate task and missing vote in both schemas), no fixture errors. No earlier tests edited.

The full frozen inventory is test-freeze.json. Implementation ownership excludes every test path.

## DEL-002

Freeze generation and comparison matched 210 paths, manifest SHA-256 f349261d5490606f3e5d5f70d3934e4976b5fd034b26a4b71e3de8f79dc3a5d6. Shared accepted-pass validation now rechecks individual required votes and evidence hashes. Duplicate task references and duplicate source locations fail before coverage comparison.

- `uv run pytest -q tests/test_final_review.py` exited 0, 11 passed.
- `uv run pytest -q tests/test_delivery_verify.py -k reconciliation` exited 0, 3 passed.
- `uv run pytest -q tests/test_delivery_verify.py tests/test_final_review.py tests/test_delegated_apply.py` exited 0. Both schemas protected unrelated edits, refused incomplete approval and recovered before Verify receipt with no additional inference.
- Used the documented Python host commands delivery(config, "preview"), delivery(config, "reconcile") and delivery(config, "verify") twice in a dedicated synthetic queue-reorder run. Setup used the offline local graph, deterministic workers, a single simulated independent review and a simulated human code vote. No external calls. Task queue-reorder:1 changed on line 1 only. Contract a1bce7a5258efebca9998cef6548a7824f1e12a15e42cfa3ab4ec1f80b011d02, approved parent 9604a8f2a5f3cc2c202957fc85841d95bc3ae32b, completion 430bcb05b11b4d261c7a008aa02c1d19caa2deb3 and repeated proof 9e5ae08336aad465e6a38854f936c221baec01113ce9a78a9746dbbca0ae317f.

## Archive evidence

The combined planning suite passed 29 tests. Both `uv run pytest -q tests/test_delivery_archive.py -k sync` and `uv run pytest -q tests/test_delivery_archive.py` exited 0 with 2 passes each. The disposable failure controls held missing permission, destination collisions, stale designs and tampered historical inputs, resumed after sync and honored explicit skip. Checked v1, rejected zero, future and truncated plans unchanged. Existing records use their original readers. No migration or conversion occurs (I1, I2).

Owner explicitly authorized sync and archive separately for plan 45df32d1b7d96eba310d0fa2c80a79341359bcfd5cac4632958e2eaa0bf2f2e0 and completion 430bcb05. Used delivery(config, "plan", sync=True) and delivery(config, "archive", plan=approved_pin) on the dedicated Superpowers project. Preview expected a single new queue requirement preserving identity on move. Only openspec/specs/queue/spec.md was added to the main specifications. Its bytes matched c0b182cdb9956f04e9265e4c02665b3cc2f90d12cd1e5e54dfad2879fb74f988. Pinned OpenSpec 2.0.0 validate --specs --strict exited 0 (1/1). The disposable active path was absent. From a new process delivery(config, "history", pin=approved_pin) verified the dated 2026-12-24-queue-reorder archive, task, decisions and proof with 34 retained entries, inventory 4c52bc359a3f534087127610b98cd8788aeb51e0bac567bc0667d68e79929bb6. The original M09 framework planning change is separate.

## Transfer controls

`uv run pytest -q tests/test_delivery_transfer.py -k authority` exited 0, one passed. Initial `uv run pytest -q tests/test_delivery_transfer.py` exited 1 (1 passed, 1 failed). A disposable empty Git transaction showed Python text mode emitted CRLF and update-ref rejected start (128). The same request with LF bytes exited 0. Switched only the host subprocess transport to bytes. Repeated transfer tests exited 0 with two passes. Exact permission only, staged edits, alias and wrong targets, absent witness, competing processes and repeat recovery exercised. A separate uninterrupted control using the same offline fixtures and documented host operations delivered 0785f8426cbac167c197e02fdc53a25f732deb8e once with operation bf3b33ccb8bb1d8158937f721305521a3b86c54981845e6cb39322da5f16977b. Like the interrupted test, tip and witness both matched the expected completion and a second call returned the identical single receipt with unchanged checkout.

## Inline specification review

- Reconcile accepted tasks (1–2). The trusted planning host checks the caller, contract chain, accepted graph outcome, unique task-to-source bindings and exact bytes. tests/test_delivery_verify.py checks both schemas, multiple source identities, refusal and replay.
- Verify complete evidence (3–4). openspec_verify.py and delivery_planning.py check the approved parent and completion, individual votes and full-suite and Judge coverage. Faults before the receipt and missing or altered evidence are covered in the same tests and tests/test_final_review.py.
- Archive and historical resolution (5–9). delivery_archive.py and tests/test_delivery_archive.py cover signed-off sync or explicit skip, withheld choices, stale plans, collisions, interrupted sync, missing active routes, restricted history and corrupt objects. The retained source and contract inventory is bound to the external plan pin.
- Transfer and restart (10–15). controlled_delivery.py and tests/test_delivery_transfer.py exercise the clean local feature, separate authority, protected index, wrong target, paired witness, competing fresh readers and ambiguous tip. Wider operations stop at the host before Git. User decisions on the operator demonstration are tracked separately.

## Inline quality review

Checked stale grants, case and link handling, attributable Git effects, locked replay, input scope, recovery and compatibility. Strengthened format checks, duplicate-vote rejection, revalidation of accepted work across marker writes, and comparison before sync and move. Require prior reconciliation intent when a pending marker has already changed. The host supplies contract ceilings for extended runs. Protected private records and cooperative host locking remain prerequisites. No credentials or raw private state belong in versioned evidence.

`uv run pytest -q -k "delivery or final_review or playable"` exited 0 after review, 83 passed, 1362 deselected in 516.06 s. Frozen hashes matched after review.

## DEL-003 decision

The owner accepted the demonstrated disposable archive after reviewing the exact sync, strict validation and independent reopen. This acceptance covers framework behavior. A separate decision authorized only operation ed69301c for local feature transfer and recovery.

## DEL-004 authorized restart

The owner authorized one remote-free transfer in the dedicated disposable queue repository. Recomputed the operator preview and matched destination 93107f4f56ba9833e6c20e5a7de3f4157988198587ca8ee574b37f25763bd433 and operation ed69301ca692ff5731b6093bb212f506fee797875ad772c7c6c9a9b33ab5b0a8. Used delivery(config, "offer", **target), enrolled a one-use, one-hour local mandate and invoked delivery(config, "transfer", **target). The test process deliberately called os._exit(73) after the ref transaction (outer shell returned 1). At that point refs/heads/feature/queue and its private witness both resolved to 430bcb05b11b4d261c7a008aa02c1d19caa2deb3 and transfer.json did not exist.

Two independent fresh Python processes reopened the same mandate and repeated the documented transfer command, both exit 0. One admission, one feature advance from cae69546c00578cd52a61ddd4b4f7cd2a4d88e2f and one matching receipt SHA-256 9041b492f42d70eed014623aaef7f41e9b06c64f7402771d69288f1513429200 on both reads. Merge, push, release and cleanup requests were denied twice. Protected inventory (status, staged entries, checked-out HEAD and unrelated refs) stayed 139dc29a5932df00eefedf10a0a3f3ca062af869e52fe36589045fab348ddca3. No remote was configured. No existing game or framework ref was a destination.

## Final evidence and acceptance limits

- H1 and H2 met. Before and after the full run, all 210 frozen hashes matched. Offline `uv run pytest -q` exited 0, 1,445 passed in 1,733.21 seconds. Includes real temporary Git repositories, pinned local CLI, deterministic providers, denied effects, concurrency and fresh-process recovery.
- H3 met for this change. Frozen dependency sync passed. `uv run langgraph dev --allow-blocking --no-reload --no-browser --port <private-port>` returned HTTP 200 from assistants/search listing unity_coder. Discovery probe exited 0 after stopping only its own listener tree. No fresh Unity, live Judge or hosted provider run for this change. No subscription or paid calls.
- DEL-002 met offline. Architect-only reconciliation and full evidence binding passed. A4 and B3 negative cases rejected stale inputs, incomplete decisions and wrong operation scope. The synthetic code run has no visual claim.
- DEL-003 met by operator review. The approved queue delta and archive reopened with the original evidence and independent pin. I1 and I3 checked compatibility and historical access without active execution rights. I2 introduced no migration. Unsupported data remains held.
- DEL-004 met offline with local Git and separately authorized operator transfer. A4, F1 and G4 checks preserved unrelated work and reconciled the interrupted effect. The adapter requires a local dedicated repository with pre-positioned objects and a clean existing unoccupied feature branch. It does not publish to remotes. Private records depend on trusted host storage, current permission callbacks and cooperative locking. No automatic rollback, branch retirement or cleanup.
- DEV-004, DEV-005 and E5 carried forward from openspec/changes/archive/2026-12-24-review-playable-candidates/verification.md and the subsequent playable-review corrections. Reviewed candidate 965046519b1d3d9cafc1bde79f8e8856bae18f680b26175eff9a338a95bcc1d7, Windows player fc85b1425bcde9c3a94292902eb3b982a473affcd4ef721cf077c3d74a8df0c9, final evidence 1075bac089a74213ea43fdb990f7a9a10bac77e7816a659b5ac0fc6cb7111de3. The existing two-resolution review, fixed-foot revision, Editor and player journeys, timing, independent Judge and separate human choices apply only to that study. Rechecked 1,576 retained file hashes, excluding Library, Temp and Logs, with zero differences. No Pip delivery was authorized or performed.
- `pnpm exec openspec validate verify-controlled-delivery --strict` and `git diff --check` exited 0. All 21 worktrees retained HEAD and index, all other worktrees matched exactly and no original pending path disappeared. M09 changes limited to the three delivery modules, delegated entry point and verifier, three new tests, two operator documents and this change's task tracker, verification and freeze.
- Apply acceptance criteria met. Formal Verify, sync and archive of this framework change are separate follow-up operations before M09 closure. No commit or push of framework work.
