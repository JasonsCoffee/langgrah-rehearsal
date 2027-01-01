# framework-test-execution Specification

## Purpose

Give framework maintainers a faster complete regression run with independently checkable coverage, timing and failure evidence.

## Requirements

### Requirement: Full-suite equivalence

The runner SHALL require every frozen M11 test and every additional case collected by the unfiltered serial reference on the same revision. Each exact parameterized ID SHALL execute once with unchanged behavioral assertions, fixture guarantees, deadlines and real integration boundaries under its approved freeze. The runner SHALL reject selection filters, stale inventories, duplicate results, unapproved test drift and any missing or nonpassing outcome.

#### Scenario: A new case joins the baseline
- **WHEN** the serial collection includes the original 1,848 cases and a new case
- **THEN** success requires all 1,849 distinct executions and successful setup, call and teardown

#### Scenario: Counts conceal lost coverage
- **WHEN** a duplicate replaces an original case or a case is skipped, deselected, expected to fail or served from prior results
- **THEN** the run fails and identifies the discrepancy even if the reported total matches

### Requirement: Independent offline execution

The runner SHALL bound concurrency, isolate writable state and retain exclusive execution for timing-sensitive, contention-sensitive or unclassified cases. Workers SHALL preserve real Git, storage, process and recovery behavior, operate without external services or installed engines, and leave unrelated resources intact.

#### Scenario: Concurrent work touches shared state
- **WHEN** two groups cannot demonstrate independent writable resources
- **THEN** they run exclusively or the run stops before conflicting writes

#### Scenario: Cancellation and admission checks run
- **WHEN** the suite reaches a timing-sensitive cancellation or Windows admission test
- **THEN** unrelated test workers are quiescent and the original internal concurrency and deadlines remain in effect except for separately approved observation-test synchronization bounds

#### Scenario: A reviewed observation fixture replaces its predecessor
- **WHEN** the owner approves a successor freeze for the three production observation tests
- **THEN** only their coordination and hang detection may change, all original IDs and behavior checks remain required, and both runners reject stale or unapproved bytes
- **AND** admission, heartbeat observation and unrelated deadlines remain unchanged

### Requirement: Durable diagnostic outcomes

The runner SHALL persist case and phase outcomes, failure details, warnings, timing, worker identity and exit status as they become available. It SHALL fail closed on interruption or inconsistent evidence and preserve original attempts without automatic replay.

#### Scenario: A worker dies after an assertion fails
- **WHEN** the supervisor loses a worker before final reporting
- **THEN** completed reports and the first failure remain readable, unfinished IDs are identified and the command exits unsuccessfully

### Requirement: Asus full-suite performance acceptance

Acceptance SHALL require two consecutive complete passing invocations on the designated provisioned Asus host at one pinned revision and configuration. Each SHALL take at most 1,200 seconds of monotonic elapsed time from command launch through discovery, setup, all execution, aggregation, evidence persistence and worker cleanup. Reuse of past test results and pooling partial runs SHALL be prohibited. Timing alone SHALL confer no release qualification.

#### Scenario: Budget boundary
- **WHEN** one qualifying attempt takes more than 1,200 seconds
- **THEN** the pair fails the budget even if its average is at or below 1,200 seconds

#### Scenario: Complete repeatable improvement
- **WHEN** both fresh runs finish at or below the limit with equivalent passing evidence and no unresolved benchmark failures
- **THEN** the report records both elapsed times and the matched baseline separately from the M11.3 decision

### Requirement: Synchronize cancellation with in-flight work

The observation tests SHALL establish readiness at the actual blocked callbacks before requesting cancellation or sampling heartbeat progress. They SHALL bound readiness, release and completion separately, surface premature termination and preserve failure evidence. Setup time SHALL NOT consume the heartbeat observation window.

#### Scenario: Slow preparation precedes coding
- **WHEN** preparation exceeds three seconds within the readiness bound and both distinct expected green workers enter
- **THEN** the test requests cancellation once while both are blocked, releases and joins both, observes cancellation and verifies unchanged integration HEAD and no later coding stage

#### Scenario: Verification is interrupted
- **WHEN** the verifier enters and is held during the verification cancellation test
- **THEN** cancellation is requested before release, the run ends cancelled, verifier evidence survives and no coding occurs

#### Scenario: Heartbeat during blocked verification
- **WHEN** the heartbeat test holds the active verifier
- **THEN** progress advances within the existing observation window with the correct stage, revision and attempts, and stops advancing after completion

#### Scenario: Missing or invalid readiness
- **WHEN** a required participant fails to arrive by the bound or a duplicate, unexpected unit or wrong stage arrives
- **THEN** the test fails with expected and observed participants, releases waiting callbacks and never reports cancellation success

#### Scenario: The run fails or stalls
- **WHEN** execution fails, ends before readiness or fails to finish within the completion bound
- **THEN** the test reports the original failure or affected phase, bounds cleanup of its own work and preserves that attempt without replay
