# Design

## Context

See proposal.md and parent task 5.1 W3. The generator checks canonical bytes for each simulated outcome. The operator reconstructs the expected comparison from the pinned protocol but currently checks it with ordinary container equality. The independent digest protects later review against changes after capture.

## Goals / Non-Goals

**Goals** — Apply the generator's type-sensitive rules to the complete submitted compatibility section, including its summary. Retain valid reports and all existing decision gates.

**Non-Goals** — No new comparison format, protocol, reference, accounting policy, storage migration or live replay. No changes to the parent plan or approved repair experiment.

## Decisions

1. In scripts/production_rehearsal.py, retain trusted protocol verification and reconstruct both expected sides through the existing comparison function. Compare the complete submitted section against that result using the existing canonical JSON encoder. Sorted keys preserve object equivalence. Arrays, integer and floating-point values, booleans and null stay distinct. Never coerce numbers or derive the reference from the submitted cases. Selective field checks risk missing held amounts and summary changes.
2. Reject absent, malformed or unequal sections with a safe validation error before a vote. Preserve the existing measurement digest checks before and after voting. Do not normalize submitted data in place or recompute a decision on failure.
3. Freeze a new offline suite using the single and successor fixtures from tests/test_assessment_evidence.py. Exercise real comparison and assessment boundaries with independent copies. Check exact callbacks and unchanged source evidence, then repeat with fresh private replay. Preserve existing tests and all W1 and W2 controls.
4. Keep this check in offline tooling. Leave core, stack adapters, path identity, generated files, unit ownership, blocking verification and contract_version untouched. Planning artifacts do not become runtime inputs.

## Risks / Trade-offs

- Older reports containing coerced numbers will fail → retain originals and regenerate locally from pinned sources.
- A correct copy cannot prove provenance → require a fresh comparison and independent source pin before milestone assessment.
- A protocol change could alter the expected summary → require separate review of any new protocol. Never weaken equality to regain a pass.

## Migration Plan

No persisted records change. If verification fails, keep readiness blocked and preserve the original evidence for analysis.
