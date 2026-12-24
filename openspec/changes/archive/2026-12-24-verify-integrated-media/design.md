# Design

## Context

The r4 handoff and its nested calibration records are the retained production reference. Reopen them using scripts/verify_character_preview.py audit with the externally retained digests. Check both archived M08 verification records and the E3 source, import and provider evidence. Existing automated controller dispatch, host flags and calibration-only motion are useful controls. New claims require fresh observable interactions, integrated transition frames and device measurements.

## Goals / Non-Goals

**Goals** — Make each blocking result reproducible from a frozen plan and independently observed evidence. Produce a corrected, reviewable candidate on each specified target with a small review budget.

**Non-Goals** — No product deployment, general art generator, new inference provider, continuous performance service or M09 delivery workflow. Do not change the accepted package or extend its approvals.

## Decisions

### Freeze expectations separately from observations

The test owner freezes a synthetic profile, reference policy, defect windows, required targets, controls, limits and adjudication rules before implementation. Record exact host grants and independent plan review. Use the approved source chain for a disposable successor under the existing exclusive scene claim. Where changed UI needs new reference material, obtain scoped approval of a bounded reference before scoring. Keep expected fault labels outside the evaluator and reviewer inputs until results are recorded. Separate the candidate with a mandatory defect from the corrected revision. Give every trial its own immutable identity and preserve failed attempts.

### Authenticate each run before comparing

A private host runner owns launches, grants, resource reservations, full build tree hashes, session identities and evidence storage. Reuse the character audit, creative-tools execution receipts and adapter path conventions. Link captures to the actual process, configuration, device, revision, input trace and ordered frame times. Recheck before use and report publication. Reject missing files, substituted raw data, ambiguous sessions, nonfinite samples and changed conditions before scoring. Require a separate expected identity for each authorized repeat. Only planned variations may differ across a reference pair. Compare within a host profile. Evaluate parity between hosts by outcomes rather than requiring identical device rendering.

### Measure failures independently

The engine adapter records original PNGs and raw frame samples from the same render, color space, orientation and dimensions, plus actual control and glyph bounds, scene bindings, transforms, baked foot height and event timing. Bind these together. Use raw RGB bytes for portable offline calculations without adding image dependencies. Keep platform code, capture and native diagnostics behind the adapter. Core receives portable typed observations and applies blocking decisions synchronously.

Freeze a global normalized absolute pixel error limit, local changed-pixel and coverage limits, layout bounds, contact tolerance, event windows and minimum valid sample counts. Record units, denominator and expected direction for each metric. Compute differences from original samples. Compare text bounds with the real control and face visibility with the reference region. Detect missing action effects from observed state. Sample both poses, transitions and loop including the cue and a short planted-foot fault. Align by elapsed time and identify contiguous failing samples. Reject gaps instead of interpolating away defects. Semantic review covers expression and readability. A high whole-frame score cannot excuse a failure. Keep actual differences and overlays alongside originals.

### Run journeys and performance separately

Extend the isolated panel with two selectable greeting states. Preview changes only pending state. Confirm writes to a run-scoped store, cancel discards a later preview. Relaunch each host in a new process with the same authorized store and verify the confirmed state. Record actual input delivery and resulting state in English and German. A scripted call to the handler alone cannot establish end-to-end input. Preserve failed simulation and obtain authorization for an alternative such as recorded human interaction if needed.

Measure frame times during a repeatable greeting workload without capture overhead. Freeze device class, display and quality settings, warm-up, frame count, repetitions, percentile calculation and per-target millisecond ceiling before production. Report raw times and p95 using nearest rank. Introduce bounded extra work in an isolated negative trial. Only a measured breach counts. Repeat without the fault and preserve both traces. Investigate earlier indexing and allocation diagnostics when assessing performance. Do not retune limits after seeing results.

### Keep independent review compact

Use existing review policy and authority checks. Reserve final capacity, run deterministic checks first and group compatible rubric questions into one independent read-only assessment when timing permits. Give the reviewer authorized originals, critical crops, intervals, precise revisions and criteria before author rationale. Mark a defective comparator as evidence only. Do not require a reviewer to prefer it. Prove the higher-score conflict independently with controlled inputs. Mandatory failures block regardless of rank. Deduplicate by requirement, revision, affected unit and evidence. Preserve per-unit defect class, severity, disposition and limited repair scope.

Report unique upheld and disputed counts over adjudicated findings, actionable over assessed findings, duplicates over submitted findings and verified escapes over known in-scope defects in a declared follow-up window. Preserve pending counts. Missing observation windows and empty denominators yield unknown. Reconcile calls, tokens, time and failed attempts against existing usage records. No inferred cost or quota. Route the corrected revision to separate authorized behavior and visual review only after applicable checks and independent recommendation. A changed revision invalidates affected results. No automatic approval or delivery.

## Risks / Trade-offs

- Device variation can hide defects. Use repeat controls and explicit inconclusive outcomes. Preserve captures under each target profile.
- A shared oracle could repeat an injected label. Independently measure rendered and runtime outputs and include mislabeled offline controls.
- Extra runs consume local resources and review budget. Admit one writer, keep raw evidence private and reuse unchanged authorized observations only.
- Scope drift could invalidate prior decisions. Keep OpenSpec planning distinct from runtime contracts. Preserve contract_version, generated-file treatment, ownership, frozen tests and existing approval boundaries.

## Migration Plan

Add an opt-in versioned report beside the private successor. Treat older handoffs as source evidence under their existing validation rules. Reject unknown, incomplete or altered records without migration or side effects. On interruption retain private outputs and accounting, reconcile claims before retry and return to the last verified baseline without overwriting history.
