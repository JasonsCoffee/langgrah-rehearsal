# Brainstorm

## Outcome and acceptance criteria

M11.3 needs a cancellation test that reaches the intended interruption point even on a slower machine. Preserve the offline, real-Git checks and all observable outcomes in production-controls and framework-test-execution. Follow HANDOFF.md, docs/post-m10-readiness-audit.md and docs/framework-test-execution.md.

## Current evidence and constraints

On dfc81ee the OptiPlex serial run failed at line 56 of tests/test_production_observation_cancel.py before requesting cancellation. RETURN-7 places coding at 3.322 s, the plan at 4.757 s and guard creation at 5.938 s from first progress. Those are wall-clock observations, neither callback times nor offsets from the wait. The retained Asus experiment delayed first worktree creation by 3.2 s. Callback entry moved from 1.325 s to 4.425 s relative to the wait. Release at 3.004 s let the run reach human review without a cancellation request.

The module couples three entry waits to a three-second startup assumption. The coding event signals only the first arrival. The two-worker fixture already uses a barrier after release. An unbounded join can outlast a future timeout. Evidence implicates test coordination. The exact slow operation on OptiPlex remains unknown.

## Alternatives and trade-offs

A larger fixed wait alone leaves premature cancellation and hidden exceptions possible. Mocking Git or skipping preparation removes integration coverage. Use callback-level rendezvous, deadlines for hangs and independent supervision. This costs extra test scaffolding but observes the actual phase.

## Decisions and assumptions

The owner requested a proposal only. The proposed exception covers synchronization in this module alone. Approval to amend and refreeze the original fixture remains separate. No production defect, new candidate or run authorization is assumed.

## Open questions

No scope question blocks planning. Record approved deadlines and file digests before any fixture change. Keep qualification and hardening separate.
