# Brainstorm

## Outcome and acceptance criteria

M11.3 needs enough information to tell a failed environment probe from a Git, input or filesystem failure. An operator must be able to identify the failed step from the blocked JSON and correlate it with a private timing record without disclosing machine or project data. Preserve the evidence boundaries in HANDOFF.md, docs/release-baseline.md and docs/post-m10-readiness-audit.md.

## Current evidence and constraints

On 85a4a3d the second Windows host passed 1,885 serial tests. Optimized worker w4 failed the first capture in tests/test_release_identity.py before tampering. The call lasted 36.626 seconds. Exit 2, empty stderr and check-inputs-access-and-git do not distinguish a timeout, a nonzero subprocess exit, a missing file, denied access or malformed input. Injecting each exception into the handler reproduced that ambiguity.

The 24.162-second Node cache span is indirect. Seven synthetic captures passed on that host. A Windows control with the pinned Python, a command wrapper and a delayed child produced TimeoutExpired after 17.172 seconds for a 15-second deadline. This demonstrates that returning can take longer than the deadline. It cannot identify the original child or cause. The 90-second Git and 120-second outer deadlines exceed the observed call.

## Alternatives and trade-offs

- Repeating the suite is expensive and can hide an intermittent failure.
- Raising the deadline assumes a cause and changes the acceptance boundary.
- A wrapper alone can diagnose a synthetic replay but misses the actual fixture subprocess.
- Instrument the original capture and check paths. Stable public categories and a separate private journal keep failures actionable without making elapsed time part of source identity.

## Decisions and assumptions

The owner requested a proposal after reviewing the diagnostic evidence. The proposed interface and codes are design choices pending review. Keep existing deadlines, test assertions and qualification gates. Preserve the failed attempt and the first host's receipt for their original candidate. No rerun or candidate selection is authorized.

## Open questions

The original cause remains open for investigation. Diagnostic acceptance can be established with controlled failures independently of resolving that incident.
