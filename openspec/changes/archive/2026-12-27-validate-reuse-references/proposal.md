# Proposal

## Why

M10 task 4.6 stops before dispatch because the downstream reuse check rejects the compiler's presentation and coding profile reference names. The framework needs to distinguish authorized content updates from unrelated changes while keeping the consumer read-only.

## What Changes

- Recognize digest changes to presentation_ref and coding_profile_ref independently and together on the downstream path.
- Require exact compiler paths, valid pins and trusted attribution to the approved producer revision. Reject environment changes, substitutions and ambiguous references.
- Exercise compiler output and the public compatibility decision offline, preserving upstream behavior and fresh checks.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-contracts` gains explicit reference validation criteria for provisional downstream reuse.

## Impact

Scope covers production_successors.py, offline tests and the relevant guidance in docs/production-contracts.md. Follow docs/boundary-contract.md and docs/production-rehearsal.md. No new dependencies, wire changes, migrations or changes to settled decisions. Success requires all three approved cases to reach pending verification and unauthorized variations to stop before dispatch. Preserve the live budget, historical evidence and existing edits. Live continuation stays with the parent change.
