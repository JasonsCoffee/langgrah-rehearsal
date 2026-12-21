# Brainstorm

## Outcome and acceptance criteria

M02 begins at the published M01 handoff 45e4b65. Enforce the authority boundaries in Q2, Q8 and Q9 of docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md. Demonstrate AUT-001 through AUT-005 and JDG-002 from docs/framework-capabilities.md with the methods in docs/requirements-traceability.md. Collect the disclosure and independence evidence for C2 and C4. The second M02 change owns repair evidence and remaining review gates.

## Current evidence and constraints

src/unity_coder/delegated_apply.py routes configured targets. core/execution_host.py constrains writes and core/model_calls.py reserves before sending. core/final_review.py rejects matching Judge and Coder identities when validating results. core/review.py authenticates exact-candidate decisions. These checks leave separate questions about authority before dispatch, the material each recipient may see, and what survives revocation. tests/test_human_review.py and tests/test_final_review.py provide existing negative controls.

## Alternatives and trade-offs

Per-request human approval repeats routine decisions. A single run-wide permission obscures destinations and changes of scope. Use bounded standing grants enforced at each effect, with a human decision for new exposure. Retain existing narrower guards. Deterministic checks add no model calls.

## Decisions and assumptions

The owner chose fresh milestone worktrees, preservation of all pending work and this proposal only. Treat the trusted host as the source of authenticated decisions. Use synthetic providers, private state and mock destinations for acceptance. No real disclosure, expenditure, delivery, branch promotion or policy change is authorized by planning.

## Open questions

None required to draft the plan. Actual recipients, grants and approval evidence are runtime inputs. Missing authority blocks only affected work.
