# Synchronize game design — Apply evidence

Base d1a4a77a177c820ded705f6ef06024d29d6e48b1 on codex/synchronize-game-design. Private inventory of HEADs, staged entries and pending file digests for 17 worktrees matched proposal handoff. M05 started Apply with six untracked planning files including metadata. No import of earlier work.

Offline uv sync --frozen checked 93 packages (exit 0). uv run pytest -q tests/test_production_authority.py tests/test_worker_knowledge.py tests/test_adapters.py tests/test_contracts.py passed 85 (exit 0).

## Frozen test set

uv run pytest -q tests/test_game_design.py --tb=short exited 1 before implementation. All nine cases failed on missing design module imports as expected. SHA-256 checked before production edits and on subsequent write and test runs.

- tests/test_game_design.py ad8c58d31a73ce1d93deed8ada11f3e690a54da19ae60f0620c6b7e68719a616
- tests/fixtures/game_design/brief.json aa01400c93b191211df41662b459f3ae6624318389aaf8ae10090d187604a553
- tests/fixtures/game_design/decisions.json 601ee2e1f886c9928d090478f662f5e539e34b0e380d4954af983e294cec0fb0
- tests/fixtures/game_design/expected.json e36dbcff0ef16c8574e6c9d4ac5ba4b38f14263d8b8d61f7f095b593580bfcf3
- tests/fixtures/game_design/reference.png 4371149be76808ede2e39736bd07c9a9209f1d6207cfb3a530c7a2e84ab1a5a2

## Focused results and inline specification review

All selectors used uv run pytest -q tests/test_game_design.py -k <selector> --tb=short (exit 0). Source passed 2, intent 1, "source or intent" 3, conflict 2, impact 2 and selection 2. The conflict test used the read-only scope projection for the independent planning assertion. uv run pytest -q tests/test_game_design.py -s --tb=short passed 9 before and after reusing the prior extracted view during replay. All five frozen hashes matched.

| Scenario | Implementation and evidence |
| --- | --- |
| Replay and revise | design_sources.Register.put and history, test_source_revision_and_restart. Three source kinds, duplicate suppression and historical bytes on reopen. |
| Reject unsupported evidence | Register.put and _decode, test_source_integrity_and_confinement. Damaged, stale, rebound, escaped or mismatched evidence refused. |
| Normalize a mixed brief | design_intent.extract, test_intent_mixed_and_provenance. Fifteen items, six source categories, typed relationships and media. Owner decisions remain separately linked. |
| Reintroduce an excluded feature | design_decisions.reconcile and Register._check_decision, test_conflict_authority and test_conflict_review. Supersession and scope checks prevent unauthorized restoration. |
| Review resolution history | test_conflict_review reopens the register after replay. Brief v1 (166c6ec8) explicitly enables bonus. Owner d2 (02620a87) supersedes d1 to exclude bonus, holding bonus and combo. Owner d3 (a41f7d01) confirms the exclusion over d2. Both original records survive. Play remains eligible throughout. Human review is tracked separately. |
| Reorder ten requirements | design_sync.compare, test_impact_one_of_ten. Move changes, nine approvals persist, six linked effects reach check:c and replay adds none. |
| Reconcile incomplete evidence | test_impact_uncertain. Addition, removal, duplicate identity, missing dependency and partial revision identified. |
| Select a playable slice | design_scope.propose, test_selection_inventory and test_selection_cycle. Priorities, assets, source links, deferrals and cyclic dependencies checked. |
| Reject scope expansion | test_selection_inventory. Requested bonus, combo and ads reported as discrepancies without writes. |

This is an inline self-review of implementation coverage. It does not provide independent or human acceptance.

## Inline quality review

Reviewed the opt-in register against docs/game-design-model.md, existing confined_path and Snapshot. A single guarded read/validate/write preserves the predecessor and content map. Atomic replacement uses the existing storage boundary. Authorizers must independently authenticate exact decision bytes, scope and pinned evidence. The input directory and register are host-owned. One decision stream is supported per register. No new dependencies or changes to runtime grants, ledgers, contracts or worker routing.

The first supplemental offline probe found two issues. A partial brief could hide a previous exclusion because classification iterated only visible items. Extra JSON fields were ignored by the structured reader. Retain recorded exclusions and deferrals across incomplete views, expose unresolved holds and media hashes, and reject unsupported fields before publication. Repeating the same probe confirmed the exclusion remained and unsupported input failed. uv run pytest -q tests/test_game_design.py -s --tb=short passed all 9 after the fixes (exit 0).

Additional disposable Python probes using the pinned environment exited 0. The documented inputs loaded directly with eligible features bonus, play and combo. Two writers targeting the same predecessor produced exactly one winner. A changed image invalidated the icon approval, held play and traced a cyclic downstream graph once. These probes supplement the frozen cases.

## Integration

pnpm exec openspec validate synchronize-game-design --strict and git diff --check passed (exit 0). First LangGraph discovery failed on the package schema with a Windows GBK UnicodeDecodeError. With PYTHONUTF8=1 scoped to the probe, uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> returned HTTP 200 from POST /assistants/search listing unity_coder. The probe closed its own server and verified the listener closed (exit 0).

## Human review

The user explicitly accepted the GDM-003 synthetic conflict demonstration for task 3.5. The decision covers framework behavior only. It confers no approval for a target design, implementation, delivery or release.

## Final results

Offline uv run pytest -q exited 0 with 1,048 passed in 892.41 seconds and one pre-existing PytestCollectionWarning for TestResult in tests/test_human_review.py. No live provider, Unity or target project was required. The 16 prior worktrees retained identical HEADs, index entries, pending paths and content hashes. M05 HEAD and index are unchanged. Only the checklist and this report changed after the full-suite candidate snapshot.

GDM-001 source preservation, GDM-002 normalized intent, GDM-003 conflict review, GDM-004 synchronization and GDM-005 feature selection meet the planned synthetic acceptance criteria. The input reader handles structured records and pinned images only. The host supplies trusted authorization and downstream links. No claims about arbitrary document extraction or live deployment.

M05 remains open for compile-production-contracts, including ARC-002, PLN-001 through PLN-005, VER-001 and VER-005 and milestone-level B1–B4, D1 and D4 evidence. OpenSpec Verify, synchronization and archive are separate follow-up actions.
