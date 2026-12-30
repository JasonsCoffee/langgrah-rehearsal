# Brainstorm

## Outcome and acceptance criteria

Unblock M10 task 4.6 under docs/boundary-contract.md, docs/production-contracts.md and docs/controlled-delivery.md. A fresh process must verify the accepted completion with every original dependency, even when names repeat. Corruption must stop the operation.

## Current evidence and constraints

The recorded M10 reproduction passed accepted-pass preflight. Session.evidence in delivery_planning.py then passed the same runtime root to load_contract for every cycle. The first spec failed its hash check. Four original specs matched only their own cycles. Two profiles also changed in cycle four. The proof inventory keys files by path, so swapping roots alone would still lose earlier bytes. Archive planning and transfer compare this inventory again.

## Alternatives and trade-offs

A mutable checkout is small but cannot represent this history. Renaming references changes accepted contracts. A separate immutable manifest per version costs storage but preserves identity and enables independent recovery. Deduplicate identical bytes when safe.

## Decisions and assumptions

The owner requested version-specific snapshots. Proposed defaults use private host storage and explicit import of authenticated originals for earlier runs. Keep portable runtime names and existing review and budget boundaries.

## Open questions

None for planning. The live run remains paused pending implementation and fresh checks.
