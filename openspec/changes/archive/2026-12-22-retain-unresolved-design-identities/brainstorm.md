# Brainstorm

## Outcome and acceptance criteria

Correct M05 GDM-004 under docs/framework-capabilities.md and the approved Q3 design conversion in docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md. Consecutive imports must report a confirmed removal and its downstream effects exactly once even after an intervening uncertain observation. Preserve existing approval and review limits.

## Current evidence and constraints

The archived synchronize-game-design/verify-report.md reproduces the defect in two sequences. Start with bonus linked to task:bonus. Either duplicate its anchor or import an empty partial brief. Next supply a complete brief without bonus. Comparing the last two revisions misses the removal and task, while comparing the first and last catches both.

In src/unity_coder/core/design_intent.py duplicate anchors leave the visible map. Partial omissions also leave no visible key. In design_sync.py lines 28–35 comparison subtracts only visible sets. The uncertainty flag clears on the next complete document. tests/test_game_design.py stops its uncertain example before that transition. Model.history already retains the underlying records.

## Alternatives and trade-offs

A caller-maintained complete baseline is simple but forgetful callers can repeat the failure. Replaying the oldest record forever would repeatedly report settled removals. Derive the last reliable presence or absence separately for each identity from existing history. This costs a bounded traversal of available records and avoids a second mutable source of truth.

## Decisions and assumptions

The user requested a corrective proposal and preservation of pending M05 edits. The proposed design assumes complete trusted register history as documented. Retained identities inform impact reporting only. They cannot restore eligibility or authorize work.

## Open questions

No scope decision is outstanding. Implementation and contract compilation remain separate steps.
