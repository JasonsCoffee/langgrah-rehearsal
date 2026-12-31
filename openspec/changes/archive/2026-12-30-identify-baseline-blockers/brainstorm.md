# Brainstorm

## Outcome and acceptance criteria

Resolve W1 from the archived M11.1 Verify report. A maintainer must be able to distinguish a blocked ref or checkout from another using the portable failure message. Preserve the denial, omission of sensitive details and read-only behavior required by openspec/specs/release-baseline/spec.md and docs/release-baseline.md. This is part of the baseline work in docs/post-m10-readiness-audit.md, before M11.2.

## Current evidence and constraints

Reproduced in a disposable Study fixture using tests/test_release_baseline.py. Replacing the expected main tip and then the stable tip independently returned exit 2 with the same remote-ref-drift reason. Substituting a missing path in the registered worktree observation returned unavailable-checkout. None published a record.

In scripts/release_baseline.py, observe compares entire lists, lineage drops the ref on ancestry failure, registered can fail before deriving an ID, and execute compares whole observations. The checkout-set, resolve-owner and inspect-checkout branches already show safe identifiers. The test helper at line 108 accepts any nonempty reason. Existing evidence proves denial but leaves attribution untested.

## Alternatives and trade-offs

Raw Git errors or paths would simplify support at the expense of privacy. A new diagnostic manifest would add persistence and compatibility work. Prefer extending the existing reason with a bounded role or checkout ID. Return one deterministic affected object at a time so repeated failures are reproducible without listing private inventory.

## Decisions and assumptions

The owner requested a proposal for W1. The proposed reason format and first-failure ordering are design choices for review. Retain existing successful output, trusted input rules and version-one records. If evidence cannot establish a specific object, identify the failing stage without guessing.

## Open questions

No scope decision is outstanding. No host, deployment, qualification or promotion step is included.
