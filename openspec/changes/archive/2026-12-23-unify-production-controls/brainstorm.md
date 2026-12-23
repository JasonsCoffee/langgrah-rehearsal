# Brainstorm

## Outcome and acceptance criteria

Finish the M06 shared controls work in docs/implementation-roadmap.md. A developer starts a synthetic feature through the conversational Architect, checks usage and pauses through the CLI, then reconnects through a fresh client. Both surfaces identify the same work, enforce the same grants and show the same next authorized action. Exercise the reverse direction too.

Use Q12 in docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md, DEV-001 through DEV-003 in docs/framework-capabilities.md, A1–A4 in docs/engineering-requirements.md and the evidence levels in docs/requirements-traceability.md.

## Current evidence and constraints

The archived schedule-production-resources change supplies admission, protected sessions and durable wait reasons. The existing cli.py reads status through ArchitectBoundary, while delegated_apply.py routes configured targets to execution and resume. Authority.steer distinguishes pause from scope replacement. BudgetLedger.report and scheduling_status expose different aspects of a run. A generic progress snapshot alone can suggest resume while work still waits for resources or a human.

Existing authority, lifecycle, ledger and game-boundary specifications already govern these operations. Preserve those rules. A disconnected observer needs a trustworthy view without taking the worker lease.

## Alternatives and trade-offs

Duplicating checks in CLI and conversation risks different decisions. A new control daemon would introduce a second lifecycle and additional recovery obligations. Choose one in-process operation service with thin adapters, a trusted host for commands and a separate read-only path. Reconstruct the view from existing durable records. This requires consistency checks across sources but avoids a second run database.

## Decisions and assumptions

The user requested the next M06 proposal and preservation of pending work. Assume conversation supplies structured intent through the Architect, with no new natural-language model or visual client. Use synthetic projects and fake providers. DEV-003 requires an actual human review of the demonstration during Apply. No acceptance has been granted.

## Open questions

None affecting the proposal. The demonstration must expose a concrete scope decision and its cost before requesting review.
