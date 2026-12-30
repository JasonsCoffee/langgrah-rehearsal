# Proposal

## Why

In M10 task 4.3 the independent test reviewer received a requirement spanning automated and live checks without the plan assigning those checks. After rejection, the executor attempted to reopen tests already pinned by the Architect.

## What Changes

- Supply the independent test reviewer with the authorized subset of the admitted plan that explains each mapped obligation. Identify automated assertions, later live and human checks, and exclusions. Planned evidence cannot count as an executed result.
- Check test identity and coverage bindings before dispatch and on recovery. Block missing or changed evidence without a new paid request.
- Return a valid negative verdict on immutable tests to the Architect with a contract defect and the original explanation. Preserve bounded preparation for genuinely editable tests.
- Demonstrate both paths offline through registered Apply. Require unchanged charges, no duplicate review, no test-author operation and no leaked resource claim after a frozen rejection.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `parallel-tdd` — govern the evidence available at independent test review and the transition after rejection of externally frozen tests.

## Impact

This affects the trusted host, local executor, test-review prompt, review receipts and offline tests. Reuse the production-contract and production-authority guarantees in docs/production-contracts.md, docs/boundary-contract.md and docs/decisions.md. Clarify the bounded-preparation rule for immutable inputs. Preserve the runtime contract format, review authority, blocking verification and final capacity. No new dependency, paid review, live recovery or target edit is authorized.
