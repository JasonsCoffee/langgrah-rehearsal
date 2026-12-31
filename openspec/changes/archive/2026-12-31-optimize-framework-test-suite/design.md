# Design

## Context

The retained 8a2a07f92d62d2195edf08932f41c441a5173f05 run is historical evidence. Its pytest time omits launcher overhead and overlaps a package rebuild. Establish a new serial comparison on the optimization revision. Follow the four requirements in specs/framework-test-execution/spec.md. M11.3 remains independent.

## Goals / Non-Goals

**Goals** — Reduce elapsed time while making case equivalence, resource ownership and abnormal termination independently observable.

**Non-Goals** — No changes to runtime LangGraph, core, adapters, authority, budget, contract layout, test meanings or qualification v1. No external providers, Unity, system policy changes or new packages. Keep ordinary pytest available.

## Decisions

### Establish the work before scheduling it

The test owner derives the original ID inventory from the verified M11 kit and binds test sources, conftest.py, collection configuration and locks to the original commit. Preserve these bytes. Freeze additive checker tests, fixture inputs and expected results before runner implementation. Keep these separate from implementation ownership. Reconcile any new modules with a clean serial collection using the same checkout content, interpreter, environment and plugins. Reject inherited filters or altered import locations. Never derive the expected set from reported passes.

Each invocation rediscovers all IDs. Compare exact multisets, phase status, warnings and exits with the serial record. Reject changed input digests, missing teardown, worker collection errors and unknown results. Include new tests automatically. A count or a text summary alone cannot detect substitution.

### Measure before optimizing

Record per-module and per-case setup, call, teardown and collection time plus process launch counts and Git and filesystem costs in a separate profiling run. Look first at review rollback, final review, dependency reuse and no-op refactor fixtures. Compare serial and parallel utilization including process startup. At the historical cost a three-worker ideal leaves little overhead. Estimate the lower bound from exclusive time plus remaining work divided by worker count. If infeasible, report the shortfall and return any proposed frozen fixture change to planning.

Avoid repeated discovery per case and redundant environment preparation. Reuse only independently verified immutable tooling and inputs. Do not share writable Git metadata, caches, leases, state or initialized test fixtures. Keep real worktrees, subprocesses, locks, restarts and rollback proofs. Collapsing parameterizations loses independent failure evidence.

### Schedule by proven independence

Use one opt-in Python coordinator with the existing pytest installation. Group by module to preserve fixture lifetimes. Keep order-dependent groups together. Default to exclusive execution until an inventory of resource use and a serial comparison justify overlap. Run cancellation, time limits, global settings and contention cases alone, draining other workers first. Never serialize a race inside a test.

For approved groups balance observed costs across a bounded process pool. Pilot one, two and four workers under recorded CPU, memory and I/O conditions. Stop scaling when contention increases or resource limits are reached. Freeze the chosen limit before acceptance. Assign short fresh private roots, fresh pytest base directories, separate process environments, caches, logs and local endpoints. Use isolated source copies if writes are possible and check import provenance. Fail closed on collisions. Respect adapter path semantics and existing generated-file handling. Worker grouping changes neither runtime scheduling nor blocking verification.

### Make failures and costs visible

Use separate append-only per-worker phase reports and immediate private traceback capture. Bind run, source, configuration, collection, worker and original logs by digest. A fresh reader checks actual events against expected assignments, aggregate exit and serial outcomes. Preserve warnings and investigate any difference. On loss, timeout or interrupt, stop owned processes, join descendants, retain partial reports and classify outstanding IDs. Do not replay or merge attempts. Quick and batch diagnostics cannot produce acceptance.

An independent parent clock starts before launching the full command and ends after exit and owned cleanup. Include any copies, inventory checks, result validation and report writes in the timed command. Exclude one-time locked tool provisioning and the separate serial baseline. Record elapsed nanoseconds without rounding for the gate. Use the same Asus power mode, idle conditions, fixed tool versions, no concurrent installs, credentials or external services, and new scratch per invocation. Declare the pair in advance. Keep failures and require investigation before a new pair. Publish only redacted timings, counts, constraints and digests.

## Risks / Trade-offs

- Oversubscription → use measured caps and serialize uncertain groups. A missed target stays visible.
- Hidden order dependence → compare with ordinary serial pytest and test reversed scheduling on isolated fixtures.
- A crash hides prior failures → flush reports per phase and inspect from a fresh process.
- Faster feedback mistaken for release proof → retain separate evidence and preserve the OptiPlex failures and skipped isolation gate.

## Migration Plan

Introduce the runner as optional development tooling. Roll back by invoking the documented serial command. Retain all prior evidence. Any successor release candidate requires a separate decision, new pins and complete qualification. Do not advance section 4 here.

## Owner revision during Apply

Use a 20-minute inclusive ceiling for each new Asus trial. Keep the original strict 15-minute rule for unversioned trial records. Reject inconsistent or unknown policy identifiers. Preserve old clocks, frozen tests and verdicts. A retrospective comparison is diagnostic. Repeat the full serial reference and both timed commands on the updated revision. No change to per-test waits or original M11 qualification.
