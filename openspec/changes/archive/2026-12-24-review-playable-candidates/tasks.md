# Tasks

## 1. Establish scope and freeze the test boundary

- [x] 1.1 Record HEAD, index, pending worktree hashes, the 14 scenario owners and M08 evidence dependencies in openspec/changes/review-playable-candidates/verification.md. Run uv sync --frozen and uv run pytest -q -k "production_controls or integrated or presentation or creative_baselines" and reconcile any difference from the 91-test baseline.
- [x] 1.2 Reopen the original handoff through scripts/verify_character_preview.py audit and check scripts/verify_integrated_media.py replay against authorized M08 pins. Record availability, historical limits, private locations by relative ID and any blockers in openspec/changes/review-playable-candidates/verification.md.
- [x] 1.3 Confirm the private successor, host, browser, tool and input grants, independent reviewer and protected final allowance. Have the test owner prepare tests/fixtures/playable_review.json with two native sizes, both locales and targets, pose schedule, height gain, per-foot screen drift, contact and framing limits, performance windows, permissions and required outcomes. Verify uv run python -m json.tool tests/fixtures/playable_review.json before production.
- [x] 1.4 Author tests/test_playable_workspace.py for shared snapshots, both schema routes, stale clients, unavailable hosts, concurrent reads, zero model calls, revoked media and incompatible samples. Include the 500000 allocation with 180000 used, 40000 active and 50000 unresolved, expecting 230000 remaining and unknown provider quota. Confirm collection with uv run pytest --collect-only -q tests/test_playable_workspace.py.
- [x] 1.5 Author tests/test_playable_launch.py for explicit launch, altered build dependencies, conflicting operations, interruptions, restart and missing or inconclusive host steps. Use process doubles. Verify uv run pytest --collect-only -q tests/test_playable_launch.py.
- [x] 1.6 Author tests/test_playable_decisions.py for separate approvals, permitted and denied deferrals, changes, rejection, replay, stale evidence and denied delivery. Exercise the eight-unit B2 fixture, shared-input widening and unchanged-unit call counts. Verify uv run pytest --collect-only -q tests/test_playable_decisions.py.
- [x] 1.7 Run uv run pytest -q -k playable. Demonstrate a behavioral RED through the existing control boundary failing to provide an authorized review observation alongside a passing status control. Record actual results separately from missing imports in openspec/changes/review-playable-candidates/verification.md.
- [x] 1.8 Freeze conftest.py and the complete tests/ path set with SHA-256 values in openspec/changes/review-playable-candidates/test-freeze.json. Recompute and compare before implementation. Exclude tests from implementation ownership and return test or contract defects to planning.

## 2. Deliver shared inspection

- [x] 2.1 Extend src/unity_coder/core/production_controls.py and src/unity_coder/core/control_observation.py for consistent scoped observations. Run uv run pytest -q tests/test_playable_workspace.py -k snapshot and verify no new lease, dispatch or usage.
- [x] 2.2 Connect src/unity_coder/production_controls.py and src/unity_coder/cli.py to the same review operations. Verify uv run python -m unity_coder.cli --help and compare authorized observations, wrong-worktree stops and missing-host remedies through tests/test_playable_workspace.py.
- [x] 2.3 Implement restricted selection and private session handling in src/unity_coder/playable_review.py using src/unity_coder/production_assets.py. Verify denial before disclosure on changed dependency, expired session, unsafe origin, foreign path and stale cache via uv run pytest -q tests/test_playable_workspace.py.
- [x] 2.4 Add the local client in src/unity_coder/review_workspace/index.html, src/unity_coder/review_workspace/review.css and src/unity_coder/review_workspace/review.js. Verify the installed client resolves its assets, exposes status and history, aligns playback and labels missing originals. Run uv run pytest -q -k "playable_workspace or production_controls".

## 3. Bind launch, revision and decisions

- [x] 3.1 Add pinned launch and process receipts in src/unity_coder/adapters/unity/playable_review.py and connect src/unity_coder/playable_review.py. Run uv run pytest -q tests/test_playable_launch.py and verify no duplicate process after replay or an uncertain effect.
- [x] 3.2 Implement impact and decision checks in src/unity_coder/core/playable_review.py using existing dependency and authority boundaries. Run uv run pytest -q tests/test_playable_decisions.py. Verify D revised, A/B/C/E/F preserved, G reintegrated and H renewed before testing a shared change.
- [x] 3.3 Connect guided launch, limitations and decision controls in src/unity_coder/playable_review.py and src/unity_coder/review_workspace/review.js. Reopen from CLI after each choice. Run uv run pytest -q -k "playable or integrated_review or production_controls" and verify stale actions and ungranted effects stay blocked.
- [x] 3.4 Document operator setup, rights, supported evidence versions, recovery and rollback in docs/playable-review.md. Add the isolated driver scripts/verify_playable_review.py. Verify uv run python scripts/verify_playable_review.py --help performs no launch or model call.

## 4. Demonstrate the approved workflow

- [x] 4.1 Run uv run python scripts/verify_playable_review.py preflight against isolated roots. Record tool versions, approved limits, contract identity, reservations and original source hashes in openspec/changes/review-playable-candidates/verification.md. Hold live work on mismatches.
- [x] 4.2 Use scripts/verify_playable_review.py to stage the first candidate and capture native profiles through the approved adapter. Verify the actual browser and CLI agree on status, usage, selected asset, rights, evidence identity and approval state across reconnect. Record zero passive model requests and denial after revocation in openspec/changes/review-playable-candidates/verification.md.
- [x] 4.3 Present the first candidate for the owner's larger-preview request with fixed feet. Record its scope and baseline in openspec/changes/review-playable-candidates/verification.md. Use scripts/verify_playable_review.py to stage an isolated successor, preserve unrelated logic by hash and dispatch count and demonstrate stale decision refusal.
- [x] 4.4 Compare both revisions and references at both native sizes in the workspace. Record measured size gain, planted feet, framing, clipping, motion, affected cue and localized controls per profile in openspec/changes/review-playable-candidates/verification.md. Verify missing evidence stays unavailable and no display zoom counts toward acceptance.
- [x] 4.5 Launch the exact successor via the workspace and verify preview, confirm, cancelled alternative, restart and measured performance in Editor and Windows player. Retain process receipts, limitations and failed attempts in openspec/changes/review-playable-candidates/verification.md. Resolve each inconclusive step on its own host before readiness.
- [x] 4.6 Obtain independent final assessment under the existing review policy. Record scoped evidence, disposition, actual usage and unknowns in openspec/changes/review-playable-candidates/verification.md. Resolve blocking findings and renew affected checks before presenting owner decisions.
- [x] 4.7 Provide launch instructions, differences, motion, outcomes and risks. Capture separate owner behavior and visual decisions against current hashes in openspec/changes/review-playable-candidates/verification.md. Reopen after restart and verify no implied reconciliation or delivery authority.

## 5. Review and hand off

- [x] 5.1 Run uv run pytest -q -k "playable or production_controls or integrated or presentation or creative_baselines" to GREEN. Refactor within ownership only, rerun affected checks and compare openspec/changes/review-playable-candidates/test-freeze.json. Renew stale live evidence and decisions.
- [x] 5.2 Review compliance with openspec/changes/review-playable-candidates/specs/playable-review/spec.md before code quality, portability and ownership. Record findings, fixes and repeat results in openspec/changes/review-playable-candidates/verification.md.
- [x] 5.3 Run uv sync --frozen, uv run pytest -q offline and uv run langgraph dev --allow-blocking. Verify unity_coder discovery and stop only the test listener. Record fresh commands, exits and limits in openspec/changes/review-playable-candidates/verification.md.
- [x] 5.4 Run pnpm exec openspec validate review-playable-candidates --strict and git diff --check. Compare pending worktree hashes and reopen evidence. Report DEV-004, DEV-005, E5 and linked checks individually in openspec/changes/review-playable-candidates/verification.md. Keep M09 open for controlled delivery.

## Workflow follow-up

- Request OpenSpec Verify, sync and archive separately. Plan verify-controlled-delivery for DEL-002 through DEL-004 after acceptance.
