# Brainstorm

## Outcome and acceptance criteria

During M11.3, cut elapsed time for the complete offline Asus regression suite to at most 20 minutes with every existing check intact. Follow AGENTS.md, HANDOFF.md, QUICKSTART.md, docs/post-m10-readiness-audit.md and docs/release-qualification.md. The performance study runs separately from release qualification.

## Current evidence and constraints

Candidate 8a2a07f recorded 1,848 passes in 2,522.75 pytest seconds. A 924-test selection took 32.36 wall seconds. The remaining work dominates. Temporary directory timestamps suggest ten modules account for roughly 18.5 minutes, including review rollback, final review and no-op refactors. These intervals include adjacent work. Measure setup, call, teardown and process costs before attributing causes.

OptiPlex stopped after 90 minutes with two unexplained cancellation failures. Asus focused repeats passed. Worker load could affect the three-second entry waits. Preserve both failures and the original deadlines. Network verification was skipped and the Asus dependency rebuild limits the earlier comparison.

## Alternatives and trade-offs

- Filtering or merging cases shortens feedback but loses independent outcomes. Keep the quick list optional.
- Optimizing repeated fixture construction can help serial runs. Sharing writable repositories risks false passes.
- Parallel execution offers overlap but introduces resource contention and order effects. Choose measured fixture savings first, then bounded scheduling of proven independent cases within one invocation.

## Decisions and assumptions

The owner requested a proposal, the Asus target and full coverage preservation. The owner revised the original sub-900-second target to at most 1,200 seconds per complete run. Keep two consecutive runs and preserve the original verdicts. Assume existing locked tools and a provisioned host. No new dependency or frozen test edits are authorized.

## Open questions

No scope questions block planning. Profiling will determine which optimizations are safe and whether the target is attainable. A missed target remains open.
