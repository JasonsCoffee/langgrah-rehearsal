# Brainstorm

## Outcome and acceptance criteria

Close the M05 D4 gap in adaptive sizing (PLN-003). At the configured attempt bound an unchanged assignment with no candidate progress must stop before another worker call, regardless of diagnostic wording. Preserve usage, candidate and limits and offer a concrete split. See docs/implementation-roadmap.md, docs/engineering-requirements.md and docs/framework-capabilities.md.

## Current evidence and constraints

The archived compile-production-contracts Verify report reproduced two stalls on B with an unchanged candidate. Labels x/x blocked, x/y let B through both assessment and offline compiler dispatch. Each history charged 24 input and 16 output tokens. In assignment_sizing.assess the recent window compares candidate and failure together. test_bounded_repair fixes failure to x. History is already ordered and scoped by assignment. The compiler reassesses current history after publication.

## Alternatives and trade-offs

Normalizing error strings still mistakes new diagnostics for progress. Counting all failures globally would penalize other work. Use the existing per-assignment window and compare candidates independently of the label, retaining the unconditional truncation stop.

## Decisions and assumptions

The user requested a corrective proposal and preservation of pending edits. The proposed interpretation uses existing host history and authority checks. No new retry grant or automatic split is assumed.

## Open questions

None affecting scope. Implementation awaits Apply.
