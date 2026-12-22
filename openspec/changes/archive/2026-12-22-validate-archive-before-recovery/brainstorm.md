# Brainstorm

## Outcome and acceptance criteria

Close W3 from openspec/changes/archive/2026-12-22-authorize-before-ledger-recovery/verify.md. HANDOFF.md phase 5, docs/runtime-resilience.md and docs/implementation-roadmap.md M03 require recoverable stops. On contradictory evidence, preserve the original stop and accounting. Permit exact reuse and retain charges already proven before later drift.

## Current evidence and constraints

Replayed the archived probe offline in isolated preparation fixtures with valid permission and proof. The worker saw an archive before retirement. With a different candidate and an active 20/5 reservation, both ledgers changed to unknown. With clear accounting it published proof, a transition and a prepare checkpoint. Neither conflict entered a service. Exact copies correctly held uncertain usage or ran preparation once.

In src/unity_coder/core/transitions.py, validate_transitions skips the current ended step. The active result check in executor.py and the retry proof check in resume.py leave that archive unchecked. The archive case in tests/test_resume_transitions.py begins after a successor has already been selected.

## Alternatives and trade-offs

Waiting until retirement prevents a later effect but permits earlier writes. Rejecting all pre-existing files breaks exact reuse. Check the stopped step in shared validation and recheck at publication boundaries. This adds a bounded file check and keeps one result identity rule.

## Decisions and assumptions

The user requested planning only in the existing M03 worktree with pending work preserved. Assume the current trusted host and lease protocol. The archive here is a private runtime result. OpenSpec planning archives are unrelated.

## Open questions

None affecting scope.
