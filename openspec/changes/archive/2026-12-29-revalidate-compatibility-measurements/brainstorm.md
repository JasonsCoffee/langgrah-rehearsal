# Brainstorm

## Outcome and acceptance criteria

M10 task 5.1 W3 concerns the five J1 simulated comparisons. Under HANDOFF.md, docs/implementation-roadmap.md, docs/engineering-requirements.md J1–J4 and docs/production-rehearsal.md, assessment should admit only the exact approved comparison. Genuine reports retain their decision digest. Invalid evidence must stop before a vote.

## Current evidence and constraints

Replayed W3 on copies of measurement 05b4e006 using the synthetic successor and 122 rows. Changing candidate calls to a float in each case separately (also 1090.0 held input for interrupted) failed generation in all five cases. Each readback reached one simulated positive decision. Prior controls also admitted true as one call and false as zero repairs. Numeric changes to two calls failed.

src/unity_coder/core/rehearsal.py:85 compares encoded outcomes. scripts/production_rehearsal.py:266 uses Python equality, where True == 1 == 1.0. A digest of the incoming measurements alone preserves that substitution.

## Alternatives and trade-offs

Checking selected fields leaves nested holds and future fields exposed. A second schema duplicates the protocol. Compare the whole JSON section against the existing independently reconstructed expectation using the same canonical encoding as generation. This preserves object key flexibility and exact scalar types.

## Decisions and assumptions

The owner requested a proposal only. Assume ordinary decoded JSON and the existing pinned protocol. Keep the repair reference, reported usage and earlier decisions intact.

## Open questions

None affecting scope. Any conflict with a frozen fixture returns to planning.
