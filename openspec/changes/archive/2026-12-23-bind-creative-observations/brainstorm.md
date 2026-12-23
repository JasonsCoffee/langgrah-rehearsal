# Brainstorm

## Outcome and acceptance criteria

Resolve W1 in openspec/changes/archive/2026-12-23-authorize-creative-tools/verify-report.md. Follow M07 in docs/implementation-roadmap.md, TOL-004 in docs/framework-capabilities.md and Q6 and Q7 in docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md. A matching observation passes. Changing mode, output bytes or version before receipt creation must independently fail. Preserve wrong-session denial and all four positive modes.

## Current evidence and constraints

Read-only replay against the saved player operation on candidate 812d4690 returned true for the original frame and each independent substitution. Those substitutions were a live label on the player frame, batch report bytes under the frame name and a different nonempty version. No tool was relaunched or prior evidence edited.

The Unity adapter copies most fields from the request and computes a fresh digest from submitted bytes. Core checks those bytes against that same digest. The live harness passes one session twice. Existing frozen tests cover changes after receipt creation but leave this earlier boundary exposed.

## Alternatives and trade-offs

Checking filename extensions misses substituted content. Equating version with an environment label breaks legitimate hosts where they differ. A trusted operation record costs one additional lookup but can distinguish actual execution from the request and validate the exact output.

## Decisions and assumptions

The owner requested planning and preservation of pending work. Assume an isolated trusted host controls execution records and workers cannot write them. Existing approvals cover only their original frames. This plan grants no new approval, tool access or spend.

## Open questions

None affecting scope. Apply must check whether saved evidence independently establishes each required fact. A missing fact requires fresh authorized evidence for that mode.
