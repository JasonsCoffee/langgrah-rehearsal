# Brainstorm

## Outcome and acceptance criteria

For HANDOFF.md phase 5, finish the M03 demonstration in docs/implementation-roadmap.md. A trusted host must reconstruct what may run, what has happened and what requires an owner from private durable records alone. Compare a control with two fresh reconnects after each interruption. Require one effect per identity, preserved exposure and zero unauthorized changes. Follow docs/framework-capabilities.md, docs/engineering-requirements.md F1–F6, H2 and J2, docs/loop-control.md and decisions D-26 and D-29 through D-32.

## Current evidence and constraints

The archived ledger change covers shared admission, grants, uncertainty and cost. The binding correction preserves a 20/5 reservation across restarts and settles 5/1 once. Neither demonstration proves a resumed worker can finish a whole stage safely. In src/unity_coder/core, executor.py checks a lease and accepts a host reconciliation callback. tests/test_executor_operational_resume.py uses an in-process callback and reopens an existing integration checkout. workspaces.py validates handles. antigravity.py checks provider windows. A single end-to-end test must connect these controls across process loss, resource pressure and changed authorization.

## Alternatives and trade-offs

Blind stage retry can repeat paid or Git effects. A separate scheduler would duplicate executor state and preempt M06. Use an explicit recovery entry point on the trusted host with a bounded worker, existing journals and blocking verification. Waiting on ambiguous evidence costs time but preserves user work and spending limits.

## Decisions and assumptions

The owner requested a proposal. Assume a private synthetic repository, real child processes and fake provider and verifier boundaries for the offline gate. No standing authority for renewal, paid replacement, local AI, overages, live calls, integration or release follows from this plan.

## Open questions

None for offline implementation. Production renewal and standing replacement need separate reviewed authority.
