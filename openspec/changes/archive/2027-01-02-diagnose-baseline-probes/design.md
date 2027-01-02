# Design

## Context

See proposal.md and the release-baseline delta. Study.run starts a new Python interpreter and requires one JSON response and empty stderr. The generic catch in scripts/release_baseline.py discards exception details. Timings in a source manifest would invalidate subsequent comparisons.

## Goals / Non-Goals

**Goals**

Identify the operation that actually failed and retain useful private evidence when a subprocess is slow or dies. Keep the existing baseline command usable without recording.

**Non-Goals**

No claim about the historical exception. No timeout tuning, retry, process scheduling or termination changes. No runtime graph, model, target adapter, custody, publication or qualification policy changes.

## Decisions

### Preserve specific failures and narrow the generic fallback

Map exceptions at the operation boundary. Preserve existing Blocked reasons and higher-level mappings for refs, ancestry and custody. Keep the observable response limited to state and reason on failure. Use fixed labels for registration, input, Git, source, environment, readback and publication. Tie version observations to git, uv, node or pnpm, never a raw executable name. For example, version-pnpm-timeout denotes an actual timeout exception. Separate failed launch, denied access, nonzero exit and decoding errors. Preserve the existing observation for an absent optional tool. Keep a safe unknown fallback when attribution is impossible.

### Keep private timing separate

Offer an optional --diagnostics file for capture and check. The operator supplies an unused file in an existing private directory. Validate canonical parents, reject checkout paths, redirects, links, device names and input or output aliases before opening exclusively. Validate diagnostic placement against registered worktrees before any write. Early failures before safe initialization use only the public reason.

Use a new JSON-lines file per invocation. Record a schema version, sequence, safe stage, optional known tool, monotonic start offset and end duration, applicable timeout, outcome, allowlisted exception class and available numeric return code, errno or Windows error. Flush starts before work. Never serialize exception strings or captured streams. Pair start and end by sequence. A missing end means incomplete observation. Use the parent command record for UTC correlation. Keep 15 seconds per optional tool, 90 seconds per Git call and 120 seconds for the outer fixture. Measure actual elapsed time separately.

Keep recording separate from manifest construction. Flush and close required observations before publishing a new manifest. Describe this as readiness to publish, never final success. The command result remains decisive for publication and any subsequent failure. A recording error blocks before publication. Never truncate, replace or remove prior evidence. On check, read the original manifest without modifying it.

### Exercise the actual boundary

Subject to fixture approval, have Study.run allocate a distinct unused diagnostic file outside its synthetic repositories for each invocation, including tamper checks. Keep the invocation association in private test scratch and retain it on failure. Do not pass diagnostic values into assertions about eligibility. Cover the original invocation without the flag separately. Freeze tests before production edits. Reconcile any affected reviewed inventory and runner pin with the documented process.

## Risks / Trade-offs

- Logging alters timing → limit writes to small local records. Use controlled failures for acceptance and report real timings as observations.
- Windows descendants may keep pipes open → distinguish a reported timeout from elapsed duration. A bounded wrapper control must clean up only its own children.
- Synthetic success can obscure a prior failure → preserve the second host's failed attempt. Keep fresh qualification a separate owner decision.

## Migration Plan

Document the additive flag and new safe reason vocabulary in docs/release-baseline.md. Retain support for historical generic results. Roll back the change as a unit without rewriting evidence. Any new candidate needs fresh pins and separately authorized measurements on both hosts.
