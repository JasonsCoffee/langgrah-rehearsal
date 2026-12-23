# Design

## Context

The M06 scheduler records resource waits beside the executor checkpoint. ArchitectBoundary.observe derives a next action from progress, results and review. A client reading progress alone can suggest continuation while authority, a resource wait or an outstanding effect prevents it. Authority.steer requires authenticated intervention and ProductionExecutor.steer runs under the worker's lease. A second CLI process must respect that ownership.

## Goals / Non-Goals

**Goals**

Serve equivalent requests through one policy boundary and one consistent view of the selected run. Reuse delegated execution, scoped steering and existing accounting. Prove conversation and CLI parity with offline fixtures and review the milestone interaction with the owner.

**Non-Goals**

No visual client, autonomous chat parser, new model, long-running control service, live provider access or new shipping path. Preserve existing CLI commands and wire formats. Do not change recorded authority, weaken verification, or move runtime contracts into OpenSpec.

## Decisions

### 1. Bind structured operations to the trusted host

Use a stack-neutral service in src/unity_coder/core/production_controls.py. Define typed requests for onboard, plan, contract, start, status, usage, pause, scope, cancel and resume. Separate read operations from commands. Bind commands to the selected planning identity, run, contract digest, unit scope, expected candidate when applicable and a stable operation identity. Resolve identity and credentials through the installed host. Never accept caller-declared grants, module imports or executable paths. Never place a credential in command arguments, output or persistent requests.

Expose a deterministic CLI adapter and a callable conversational Architect adapter. Both invoke the same operations and return the same structured outcome. The Architect may format a shorter summary without changing the decision. Keep current configure, export, status, Apply, resume and Verify entry points compatible. Reuse configured delegation for every production start. A missing host cannot trigger generic implementation.

### 2. Discover the selected worktree and render a milestone

Resolve target profiles, Harness and game roots, allowed mount, protected checkouts, operative schema and actual host registration. Use adapter path rules and current capability observations. Report safe root identifiers, unavailable operations and remedies. Revalidate pins before effects even after successful onboarding. Never install tools, change routing or open sessions while inspecting.

Build the plan view from design_scope.propose, the approved graph and contract, creative baseline references, target destinations and ledger estimates. Distinguish pending intent from approved scope. Show assumptions, exclusions, outstanding decisions and risk. Support authorized detail on demand. Summarize significant transitions only. Use the original decision identity across reconnects to avoid duplicate requests.

### 3. Read a coherent snapshot

Use a read-only host binding without acquiring the execution lease or invoking a mutating host factory. Combine validated progress, checkpoint and wait, steering, ledger, evidence, review and result records. Compare identity and sequence before and after reading. Retry boundedly on concurrent publication and report inconsistent evidence when a coherent view is unavailable. Never initialize storage, update heartbeats, recover charges or consume a grant during a read.

Expose activity, unit states, current verification, held inputs, usage, reservations, remaining allowances, quota provenance, decision owner and next authorized action. Use ledger_report.report on a validated snapshot. Distinguish missing usage from zero and token capacity from provider quota. A stale heartbeat cannot prove completion. A terminal receipt needs matching review and candidate evidence. A scoped stop, pending reconciliation or resource wait constrains resume even when progress exists. Independent units may remain active.

### 4. Route changes without taking a second lease

Use an authenticated host callback to the current worker for steering. Use existing ProductionExecutor.steer and Authority checks. When the worker is unavailable, report the supported reconnect path. Never steal a lease or claim a pause succeeded before its receipt. Bind retries to durable operation evidence, reject changed payloads under the same identity and hold uncertain effects for reconciliation. Keep observation available during long work.

A pause can resume after reconciliation and reauthorization. A scope intervention requires revised authority through existing successor planning. Reuse compatible outputs and preserve outstanding charges. Keep ambiguity localized to its dependency closure and report one concrete owner question with impact, options and remaining capacity. Reuse the human review boundary for exact-candidate decisions. No control operation implies transfer, merge, push or release.

## Risks / Trade-offs

- A new run database would risk diverging from the executor. Derive the view from validated records and retain only necessary idempotency evidence in private host storage.
- A CLI process cannot assume it owns an active worker. Test with a separate observer and an authenticated host bridge, plus a fresh-process reconnect using persisted state alone.
- Redact secrets, private paths and unauthorized evidence. Keep tool-specific work behind adapters. Preserve synchronous verification, test freeze, existing ownership rules, per-unit defect classification and contract_version as the cycle.
- Freeze synthetic fixtures and acceptance tests before production edits. Compare normalized IDs, effects and decisions across clients. Human review of the actual DEV-003 demonstration remains mandatory even if automated tests pass.
