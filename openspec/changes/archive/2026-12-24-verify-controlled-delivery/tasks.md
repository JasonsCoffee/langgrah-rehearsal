# Tasks

## 1. Establish the boundary and freeze offline regressions

- [x] 1.1 Snapshot all worktrees, HEAD, index and pending hashes. Record the baseline in openspec/changes/verify-controlled-delivery/verification.md. Run uv sync --frozen and uv run pytest -q tests/test_final_review.py tests/test_production_review_delivery.py tests/test_playable_archive.py and explain any failures.
- [x] 1.2 Author tests/test_delivery_verify.py with deterministic accepted runs for both configured schemas, multiple task sources, Architect authority and replay. Exercise omitted and duplicate tasks, drift, forged or incomplete reviews, changed revisions and green-only results. Check collection with uv run pytest --collect-only -q tests/test_delivery_verify.py.
- [x] 1.3 Author tests/test_delivery_archive.py using disposable planning roots. Cover approved sync, allowed skip, missing decisions, stale preview, collisions, interrupted writes, missing dependencies, history disclosure and compatibility. Run uv run pytest --collect-only -q tests/test_delivery_archive.py.
- [x] 1.4 Author tests/test_delivery_transfer.py using private local Git fixtures and a public host invocation. Cover authority isolation, protected edits, case and link boundaries, conflicting writers, unproven matching tips, crashes before dispatch and after transfer, and two fresh restarts. Run uv run pytest --collect-only -q tests/test_delivery_transfer.py.
- [x] 1.5 Exercise the integrated disposable path from accepted pass to receipt in tests/test_delivery_transfer.py. Run uv run pytest -q -k delivery and record behavioral RED failures by requirement in openspec/changes/verify-controlled-delivery/verification.md. Distinguish setup errors from observed missing behavior.
- [x] 1.6 Freeze conftest.py and all tracked and untracked tests/ files in openspec/changes/verify-controlled-delivery/test-freeze.json. Independently recompute the SHA-256 inventory and require equality before implementation. Return test or contract defects to planning.

## 2. Bind Architect reconciliation and formal Verify

- [x] 2.1 Factor shared accepted-pass and source checks in src/unity_coder/openspec_verify.py. Run uv run pytest -q tests/test_final_review.py and confirm existing Judge and human gates remain green.
- [x] 2.2 Expose Architect preview and guarded reconciliation in src/unity_coder/delegated_apply.py and src/unity_coder/delivery_planning.py. Verify only mapped markers change and foreign edits survive using uv run pytest -q tests/test_delivery_verify.py -k reconciliation.
- [x] 2.3 Persist and reopen complete Verify proof in src/unity_coder/openspec_verify.py and src/unity_coder/delivery_planning.py. Run uv run pytest -q tests/test_delivery_verify.py tests/test_final_review.py tests/test_delegated_apply.py to GREEN including interruption before receipt. Confirm zero new model calls.
- [x] 2.4 Document planning roles, command inputs and refusal remedies in docs/controlled-delivery.md. Exercise the documented preview, reconcile and Verify commands against a disposable accepted run and record matching identities.

## 3. Preserve evidence through the disposable archive

- [x] 3.1 Implement schema-driven previews, decision binding and per-effect recovery in src/unity_coder/delivery_archive.py. Expose operations through src/unity_coder/delegated_apply.py. Verify exact authorized changes and no unauthorized writes with uv run pytest -q tests/test_delivery_archive.py -k sync.
- [x] 3.2 Bind the retained inventory and historical resolver in src/unity_coder/delivery_archive.py using src/unity_coder/production_retention.py. Run uv run pytest -q tests/test_delivery_archive.py to GREEN. Confirm fresh-process lookup after active paths disappear and denial of unsupported reuse.
- [x] 3.3 Document archive choices and recovery in docs/controlled-delivery.md and the durable format matrix in docs/storage-compatibility.md. Compare current, legacy, future and truncated outcomes against tests/test_delivery_archive.py. Demonstrate I2 for any conversion or document why none occurs.
- [x] 3.4 For DEL-003 present the exact disposable preview, protected source inventory and archive destination for operator decisions. Exercise the documented authorized sync and archive using pinned OpenSpec. Record expected and actual deltas, strict validation, resolved history and human review in openspec/changes/verify-controlled-delivery/verification.md. Keep absent decisions open.

## 4. Reconcile isolated local feature delivery

- [x] 4.1 Implement destination and action checks, durable intent and exclusive operation ownership in src/unity_coder/controlled_delivery.py using src/unity_coder/core/authority.py. Verify rejected destinations and ungranted merge, push, release and cleanup leave protected state intact with uv run pytest -q tests/test_delivery_transfer.py -k authority.
- [x] 4.2 Implement conditional local feature and witness publication, attribution checks and single receipt recovery in src/unity_coder/controlled_delivery.py. Connect the planning host in src/unity_coder/delegated_apply.py. Run uv run pytest -q tests/test_delivery_transfer.py to GREEN and compare interrupted and uninterrupted effects.
- [x] 4.3 Document feature destination, private witness scope, conflict handling and rollback in docs/controlled-delivery.md. Present the disposable target and request its specific transfer grant. Exercise the documented path on the same verified disposable completion from section 3. Interrupt after transfer, restart twice and record one delivered revision, one receipt, unchanged protected manifests and denied wider effects in openspec/changes/verify-controlled-delivery/verification.md.

## 5. Assess M09

- [x] 5.1 Map all scenarios in openspec/changes/verify-controlled-delivery/specs/controlled-delivery/spec.md to implementation and evidence. Record compliance findings in openspec/changes/verify-controlled-delivery/verification.md and resolve blocking gaps within ownership.
- [x] 5.2 Review quality against openspec/changes/verify-controlled-delivery/design.md including races, stale grants, privacy, compatibility and idempotence. Refactor within ownership and repeat uv run pytest -q -k "delivery or final_review or playable" to GREEN.
- [x] 5.3 Recheck openspec/changes/verify-controlled-delivery/test-freeze.json. Run uv run pytest -q offline and uv run langgraph dev --allow-blocking. Confirm unity_coder discovery and stop only the test listener. Record command exits and H1–H3 results in openspec/changes/verify-controlled-delivery/verification.md.
- [x] 5.4 Run pnpm exec openspec validate verify-controlled-delivery --strict and git diff --check. Compare worktree snapshots. In openspec/changes/verify-controlled-delivery/verification.md report DEL-002 through DEL-004, linked A4, B3, F1, G4 and I1–I3, and retained DEV-004, DEV-005 and E5 evidence with exact identities, limitations and unresolved gates. Keep simulated and actual evidence distinct.

## Workflow follow-up

- Request formal OpenSpec Verify, synchronization and archive of this framework change separately. Assess M09 closure only after the required evidence and decisions are complete.
