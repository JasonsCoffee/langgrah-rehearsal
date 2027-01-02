# Spec Delta

## ADDED Requirements

### Requirement: Attribute blocked baseline operations

Capture and check SHALL preserve specific blockers and otherwise report a safe stage, known tool and failure category. Distinguish timeout, launch or access error, nonzero exit and invalid output. On failure return exit 2, empty stderr and only state and reason in JSON. Never retry, extend deadlines or infer timeout from duration alone.

#### Scenario: A version probe times out

- **WHEN** the pnpm version command raises a timeout after a child delays closing its output
- **THEN** the command reports a pnpm version timeout once, even if observed duration exceeds 15 seconds, and capture publishes no manifest

#### Scenario: Other failures remain distinguishable

- **WHEN** separate invocations encounter a denied tool launch, a nonzero version exit, undecodable version output, an unclassified Git command failure or an unreadable policy
- **THEN** each identifies the affected tool or stage and failure category without attributing any of them to a timeout

#### Scenario: Existing diagnostics and successful behavior survive

- **WHEN** the operator repeats a valid capture and check, a missing optional tool observation, a known ref or custody failure or a tampered manifest check
- **THEN** the existing success fields, optional absence semantics, specific reasons and read-only verification behavior remain intact

### Requirement: Retain private probe evidence separately

The command SHALL offer exclusive, opt-in recording outside all checkouts. Record operation starts, outcomes, monotonic elapsed time, applicable deadlines and available safe numeric status. Allowlist error classes. Exclude arguments, paths, credentials, environment values, streams, tracebacks and exception text from both journal and public response. Keep observations outside manifest identity and qualification authority.

#### Scenario: Real fixture subprocess blocks

- **WHEN** a synthetic Study invocation requests diagnostics and its first capture blocks
- **THEN** the caller can associate the invocation with its private record, identify the last operation and failure, and preserve the record without changing the fixture assertions or prior evidence

#### Scenario: Unsafe or incomplete diagnostic output

- **WHEN** a requested destination collides with input, output, existing evidence or a checkout, or a required write fails
- **THEN** the command blocks safely, never truncates prior evidence and never presents incomplete diagnostics as successful proof

#### Scenario: Observation does not change verification

- **WHEN** fresh processes check a pinned valid manifest with different diagnostic timings and with recording disabled
- **THEN** verification returns the same identity, leaves the manifest intact and creates no journal when disabled
