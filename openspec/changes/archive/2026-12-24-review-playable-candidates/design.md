# Design

## Context

The M06 CLI calls production_controls.architect and core/control_observation.py projects durable state. M07 provides scope-aware asset selection and previews. M08 supplies original frame, build, journey, performance and review receipts. Its private HTML viewer is a demonstration tied to one study. The frozen integrated_media profile describes a single capture size. Preserve it.

## Goals / Non-Goals

**Goals** — Let a reviewer move between clients without changing the run, evidence identity or authority. Prove a bounded creative revision by measurement and repeat E5 end to end.

**Non-Goals** — No remote service, browser-owned approval store, automatic model routing, production game edits or delivery. Review records are inputs for later Architect reconciliation. Never mark target OpenSpec tasks from this client.

## Decisions

### One host for observation and effects

Add a review operation family beside the M06 controls. Both CLI and visual client use the registered host binding and current authority. Compose the existing status and usage view with revision history, evidence availability and pending actions at a consistent revision. Include run, contract_version, candidate, reference, evidence and policy identities. On inconsistent reads retry within a bound or require refresh. A second dashboard database would drift after restart. Display unavailable values explicitly. Reads never invoke a worker, reserve budget or infer subscription quota.

### A local client with restricted media access

Serve bundled HTML, CSS and JavaScript from a short-lived loopback host with no remote dependencies. A local web client permits real browser inspection without adding an engine dependency to core. Require a host-issued session, exact origin and host checks, explicit protected mutations and no persistent browser credentials. Do not expose directory listings, arbitrary paths, commands or a generic file server. Expire sessions on shutdown. Use opaque identifiers, safe text rendering and non-cacheable private responses. Recheck rights, dependency pins and bytes before returning each protected result, including cache hits. Clear affected views when scope changes. Access already granted to a viewer cannot be recalled.

Start with status, capacity, pending decisions and an asset list. Fetch original evidence only for authorized selections. Keep reference and candidate panes on the same host, locale, state, resolution and sample clock. Show the source identities, units, thresholds, pending gaps and limitations beside controls. Allow play, pause, stepping and original-size inspection. Label display scaling separately from capture resolution. Never synthesize missing frames. Compare each revision with its own compatible references and distinguish intentional differences from regressions.

### Explicit launch and guided evidence

The host resolves the selected immutable package under approved roots and rechecks the full build tree, route, grant and resource claim immediately before adapter launch. Use fixed arguments and isolated writable state. A filename alone cannot bind a build. Persist operation identity before launch and bind the receipt to the actual process, build and session. After interruption reconcile before retry. A stale action, unknown effect or duplicate cannot launch another copy. Stop only owned processes. Present the preview, confirmation, cancelled alternative and real restart with expected and observed states per target. Keep failed input attempts, performance limits and remaining risks visible.

### A bounded visual revision

Use a fresh private study derived from the audited M08 source under an exclusive scene claim. Propose native 960×600 and 1280×800 captures on Editor and Windows player, English and German. Use an independent M09 profile and approved references at each resolution. Confirm thresholds before production. Measure visible height gain and screen-space drift of each planted foot against the prior revision at matching poses, alongside world-space contact, framing, clipping and motion checks. A zoomed viewer cannot satisfy this request.

Record the owner's request against the displayed revision. Trace changed assets and units through core/asset_index.py and core/integration.py. Preserve compatible logic by hash and record reasons and dispatch counts. Reintegrate affected outputs, refresh dependent checks and block uncertain dependencies. Prefer scoped renewal over rebuilding unrelated logic. Recheck final journeys, performance, motion and affected sound on the new build. Do not reuse M08 votes or Judge results as current authority.

### Independent review and human decisions

Use existing mandatory checks, review policy, authorized original evidence and candidate-specific authority. Reserve independent final capacity before live work. Separate creative advice from blockers. Authenticate the owner outside the client. Serialize effects against the current revision and operation identity and retain append-only decisions. Acceptance is separate for behavior and visuals. An authorized deferral names a permissible limitation and scope and cannot waive a mandatory failure or stand in for a missing decision. Changes reopen affected work. Rejection stops the direction. Revalidate on every decision and on reopening. Preserve prior history without granting delivery.

### Ownership and evidence

The test owner freezes offline cases, fixtures and measurement policy before implementation. Separate portable checks, host operations, adapter launch and client files. Keep generated-file exemptions, adapter path semantics, synchronous verification, per-unit defect classification and contract_version as the cycle. Keep runtime contracts under the established Harness layout and private originals outside Git. Record relative identifiers and digests in verification.md. The Judge cannot change tests or grant acceptance.

## Risks / Trade-offs

- Concurrent updates → bind every effect to an observed revision and reject stale submissions.
- Private media disclosure → test revoked grants, unauthorized origins, stale caches and unsafe locators before enabling live access.
- Missing host or original → hold the affected demonstration and record the remedy. Offline doubles establish only offline behavior.
- Additional capture cost → use two fixed profiles, local playback and one bounded assessment where policy permits. Preserve failed attempts and report unknown usage.

## Migration Plan

Add opt-in commands and versioned review records. Keep earlier CLI operations and historical evidence readable without rewriting them. Unknown or incomplete records cannot authorize effects. Roll back by closing the local session and disabling the new entry point. Retain original sources, historical records, holds and successor evidence for independent replay.
