# Proposal

## Why

M10 warning W1 blocks a legitimate dependent after its producer completes a reasoned no-change refactor. The parallel-tdd capability already permits this outcome, but the authority check mistakes the retained receipt for concurrent work.

## What Changes

- Recognize an earlier verified refactor with no effective changes as part of the dependent's history at the unchanged commit.
- Keep its evidence and charges intact through restart. Require the same active grants and current checks for every subsequent effect.
- Prove the authorized handoff and demonstrate refusal before spending on missing, altered or conflicting history.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-authority` — Clarify “Authorize writes on verified successors” for completed no-change operations and subsequent replay.

## Impact

Limit the correction to successor history validation in src/unity_coder/core/successor_writes.py and offline regression coverage. Follow docs/implementation-roadmap.md M10, docs/delegated-apply.md, docs/storage-compatibility.md and docs/engineering-requirements.md B3, F1–F2 and H1–H3. Success requires an authorized dependent to reach human review with no synthetic commit or duplicate debit, while invalid evidence still blocks. No new dependencies, policy migration, scheduler changes or live rehearsal work.
