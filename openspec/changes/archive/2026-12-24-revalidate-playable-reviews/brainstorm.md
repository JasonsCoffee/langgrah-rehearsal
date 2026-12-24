# Brainstorm

## Outcome and acceptance criteria

Correct W1 and W2 from the archived M09 review-playable-candidates verification. DEV-005 requires trustworthy decisions even during a change of readiness. DEV-004 requires consistent authorized inspection across clients. Repeat the relevant E5 evidence checks under docs/implementation-roadmap.md, docs/framework-capabilities.md and docs/engineering-requirements.md.

## Current evidence and constraints

The archived verify-report.md records a four-read reproduction. Inspection and submission saw ready, both guarded observations saw unready with the same scope, yet one behavior vote persisted. ReviewHost passes a Boolean from inspection to Decisions.record and its callback returns only scope. Decisions.complete also compares scope and choices without current readiness.

The study listener still reads the former active delta. That file is absent. The archived delta has digest prefix 561dcc09 and the independent replay already reopened all 144 originals after archive. This isolates the fault to the inspection route. The synced main spec has a different header and lifecycle.

## Alternatives and trade-offs

Disabling buttons leaves direct requests and concurrent changes exposed. Use current host evidence at publication and completion. Searching for the newest archive could select unrelated evidence or restore authority after active route loss. Prefer explicit read-only selection with independent pins. Retain the normal active route.

## Decisions and assumptions

The owner requested a proposal addressing both warnings and preservation of pending work. Assume the trusted operator can identify a single archived change and supply its original digest. Prior votes remain historical evidence. No additional owner decision, Judge call or delivery is authorized here.

## Open questions

None blocking planning. Missing archive evidence during Apply must be reported separately from offline test results.
