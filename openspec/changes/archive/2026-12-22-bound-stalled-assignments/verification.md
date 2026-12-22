# Apply evidence — bound-stalled-assignments

## Scope and freeze

M05 on codex/synchronize-game-design at d1a4a77 with pending framework work. Before implementation, captured git status --short and file hashes, index and HEAD across 17 worktrees. The only production edit changes the comparison in src/unity_coder/core/assignment_sizing.py. The previous implementation grouped failures by candidate and label, treating a fresh diagnostic as progress.

After RED, froze the 160 nonignored tracked and untracked files returned by `git ls-files --cached --others --exclude-standard -z tests`. Sort paths, concatenate each lowercase SHA-256, two spaces, repository-relative path and LF, then hash the UTF-8 result. Manifest SHA-256 `da6cbc6f461efad4ffabe6c316296f6ad9683b8b1da1f642837b1395d23030ff` matched before implementation and after verification. The previous 159 files stayed intact. The only new test file was tests/test_stalled_assignments.py (`0622a494792371ae8113fed026745dd65a84fa0f94db6fc61a3e024136ffbf51`).

## Offline checks

| Command | Exit | Evidence |
| --- | --- | --- |
| `uv run pytest -q tests/test_stalled_assignments.py` before fix | 1 | 3 failed, 5 passed. The x/y assessment and approved dispatch failed to raise, and mixed outcomes escaped the bound. |
| `uv run pytest -q tests/test_stalled_assignments.py tests/test_assignment_sizing.py` | 0 | 17 passed |
| `uv run pytest -q` | 0 | 1,118 passed in 885.81 seconds, no warnings |
| `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` | Probe 0 | PYTHONUTF8=1, POST /assistants/search returned HTTP 200 and unity_coder. Probe terminated its own server tree and confirmed listener closure. |
| `pnpm exec openspec validate bound-stalled-assignments --strict` | 0 | Valid |
| `git diff --check` | 0 | Clean |

## D4 and section J

Paired offline replay of journeys B using the same synthetic policy, two stalled attempts on candidate safe, 12 input and 8 output each. One deterministic sample per pair. The in-memory baseline matched the pending pre-edit sizing file SHA-256 `87d6b85ed14197e60f5464e9f84d19962e4d33a3601d6e13d240b59e114910c2`. Tested file SHA-256 `fbfb286ec693802330aac26bf900772b2e45ae6c13c203a80e38d4adce579204`.

| Labels | Extra synthetic B calls before | After | Recorded input / output before and after |
| --- | ---: | ---: | ---: |
| x/x | 0 | 0 | 24 / 16 |
| x/y | 1 | 0 | 24 / 16 |

The probe callback incurred no tokens. The two failed attempts remain charged in each history. Both now report no-progress and retain the candidate, history, ceilings and approval requirement. The suggested split extracts a separately checked interface for play a round, then implements the behavior against it. No automatic ownership change. No live calls, contract renewals or accepted features. Provider receipts, cache usage, cost, quota, variance and per-accepted-feature ratios are unavailable.

## Inline self-review

1. Specification compliance. PLN-003 and D4 met in the offline scope. Existing sizing tests distinguish local and excessive demand. Repeated truncation still stops across changed candidates. Both label cases stop before B reaches the recording worker after publication. Mixed outcomes block at three with all four historical charges retained. A single stall permits one eligible B call and changed candidates break a stall sequence. Compiler preflight and dispatch both use the shared assessment.
2. Code quality. The comparison uses the last candidate and the existing bounded window. It leaves cumulative accounting, authority, other limits and diagnostic evidence intact. Synthetic histories are local to each fixture. No blocking findings or additional refactor. Prior worktree contents remained intact apart from the authorized sizing edit and checklist updates.

The archived compile-production-contracts D4 counterexample now passes. Formal M05 closure awaits OpenSpec Verify, sync and archive.
