# Design

## Context

M05 provides dependency frontiers, critical paths and a pinned plan. A frontier describes possible concurrency. It cannot prove that the previous output passed or that a tool is free. The production stage driver already owns durable effects, TDD and run leases. Route selection already checks subscription eligibility. Keep those responsibilities in place.

## Goals / Non-Goals

**Goals**

Make one deterministic admission decision usable on first entry and resume. Keep decisions observable, safe across contenders and testable without production credentials.

**Non-Goals**

No new command surface, provider, model orchestrator, runtime contract layout, portable host configuration format or generic process manager. Shared user operations belong to unify-production-controls. This offline change does not establish live tool compatibility.

## Decisions

### 1. Separate discovery from permission

A trusted host supplies typed observations of tool version, operation, mode, permissions, project and process identity with freshness evidence. StackAdapter boundaries own stack-specific discovery and path equality. Core never imports a tool CLI. Missing, stale or incompatible evidence blocks the affected operation. Probe read-only and never infer lifecycle grants from a session being idle. Preserve restricted worker access.

### 2. Select work from trusted state

Bind the admitted plan to the active contract revision, candidate and approved input hashes. Intersect graph readiness with the existing TDD coordinator, freeze, ownership, authorization and run lease. Require current passing evidence for each incoming interface. Keep established shared verification groups intact. Do not let an unavailable member create a partial passing group.

Rank eligible blockers first, then critical dependencies and stable unit ID. Iterate in order and admit work that fits the remaining capacity. A deferred branch does not consume a slot. Return structured decisions with operation, affected unit, reason, next actor and action. Keep contract_version as the cycle and defect_class per unit. Never treat infrastructure waiting as a failed repair.

### 3. Share capacity across runs

Use a private host-owned reservation registry common to competing runs on the workstation. Inside a short storage guard, reconcile observations and outstanding claims, check queue and concurrency bounds, time, CPU, GPU, memory, storage, interactive reserve and exclusive keys, then record the whole claim or none. Define the fixture snapshot as total allocatable capacity after external use, before managed claims. Avoid double counting. Use provider_routing and the existing budget ledger for authoritative quota, ceilings and protected review capacity. No quota estimate from token counts.

Bind a claim to run, revision, candidate, unit, operation and resource identities. Keep a stable acquisition order. Never hold the storage guard during tool or model calls. Revalidate authority, capacity, route and identity before invocation. If invalidated, return unused proven claims and retain all uncertain charges under existing ledger rules. A crash between stages requires reconciliation against the original receipt. Expiry alone cannot prove an operation ended.

### 4. Enforce at production boundaries

Both target schemas enter through delegated_apply.py. Retain existing host validation before any target effect. Feed approved graph choices into local_executor.py before group mutation and worker submission. Use existing isolated worktree preparation. Acquire exclusive project and session access before blocking verification. Preserve run progress through executor.py and resume.py. A retry re-evaluates fresh facts for the pending operation. Status only reads the recorded outcome. Keep the compiler's sequential rehearsal separate from production scheduling.

Human, shared and unknown sessions remain protected. On cancellation or timeout reconcile process identity and ownership against project, session, candidate and revision. Close or restart only with an explicit managed action grant. Hold uncertain resources for the host and identify the exact conflict. No generic process termination or changes to user files.

## Risks / Trade-offs

- Cross-run races require a shared guard in addition to the run lease. Exercise contention with two independent hosts and an interrupted owner.
- Synthetic headroom is a policy test. Freeze a clock, load and response threshold before implementation. Measure interactive progress while heavy work queues. Record hardware performance as unverified.
- Keep legacy compatible paths under their existing checks. Missing required production observations must never activate a permissive path. Check both configured schemas, fresh entry and resume against stale inputs.
- Freeze tests before implementation. Use barriers and worker receipts to prove actual overlap, maximum verifier concurrency and integration order. A planned frontier alone is insufficient evidence.
