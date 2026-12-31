# framework-test-execution Specification

## Purpose

Give framework maintainers a faster complete regression run with independently checkable coverage, timing and failure evidence.

## Requirements

### Requirement: Full-suite equivalence

The runner SHALL require every frozen M11 test and every additional case collected by the unfiltered serial reference on the same revision. Each exact parameterized ID SHALL execute once with unchanged assertions, fixture guarantees, deadlines and real integration boundaries. The runner SHALL reject selection filters, stale inventories, duplicate results, unapproved test drift and any missing or nonpassing outcome.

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
- **THEN** unrelated test workers are quiescent and the original internal concurrency and deadlines remain in effect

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
