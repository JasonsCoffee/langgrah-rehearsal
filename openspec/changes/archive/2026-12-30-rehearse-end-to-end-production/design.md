# Design

## Context

The existing host controls delegated Apply and delivery. Graph review, playable review and the delivery planner use distinct identities. Joining on a run label could deliver different bytes. M01 also rejects later source trees by design. See docs/storage-compatibility.md and docs/controlled-delivery.md.

## Goals / Non-Goals

**Goals:** Produce a reproducible, disclosure-safe assessment from verified records. Detect a wrong join, missing observation or false saving before it affects an owner decision.

**Non-Goals:** No parallel authority store, replacement scheduler, relaxed compatibility guard, new budget renewal policy, local AI backend or release automation. Development plans remain separate from target runtime artifacts.

## Decisions

### 1. Derive coverage from approved sources

Use a thin operator script and pure stack-neutral assessment functions. Pin the matrix and source documents independently. Check identities, inverse links and dependency order before joining each ID to tasks, scenarios, required Offline/Live/Review methods and negative controls. Counts alone miss substitutions. Resolve artifacts under current read rights and verify digests in a fresh process. Historical evidence needs explicit applicability to unchanged inputs and methods. Repeat affected checks and all mandatory fresh observations.

Each row names candidate, inputs, policy, environment, command or review, expected and observed result, evidence locator and digest, costs and blockers. Use PASS, FAIL, BLOCKED, INCONCLUSIVE or owner-approved NOT_APPLICABLE. Preserve negative controls as expected refusals with reasons. No aggregate can hide an open mandatory row. Export redacted results and keep raw receipts and assets private.

### 2. Compare within measurement families

Run the unchanged external scripts/framework_compatibility.py with its frozen fixture tree against clean d7a76f59ff0a8a84d456b3339efc1c82d923c9fd. Check imported runtime origin and source tree. Separately pin the measured candidate by base and complete source/input digest in isolation. Use a reviewed candidate driver with the same case logic, fake backend, clock, cold state, tests, budgets, acceptance and counting policy. Reject drift outside the declared treatment. Compare all five paired J1 outcomes including intentional holds. M01 UTF-8 sizing and reservations describe simulated work.

Repeat the M04 broad and scoped repair probe for three pairs under its own lexical counting rules. Check exact changes and transmission boundaries. Publish raw pairs, sample size, range and confounders. Do not pool proxies with provider receipts. Compare quality gates, blocking defects, independent review and decisions before quantifying gains. No general savings threshold applies to the five workloads.

### 3. Reconcile costs independently of acceptance

Join authorized ledger and tool records by stable request and operation identity. Deduplicate exact replays and block conflicting totals. For each comparable resource divide all settled consumption including failures by distinct accepted features in the same cohort. Zero denominator or unknown totals yield unavailable ratios. Show known subtotals, active holds and full unknown reservations separately. Include J2 dimensions, calls, input/output, cache, review share, repeated context, elapsed time, media and tool units, interventions, first-pass results, revisions and escaped defects. Keep unavailable fields explicit. Avoid estimates of money or subscription balance.

### 4. Connect the real production boundaries

Use the configured delegated_apply host and existing authority checks. Record the design revision, task, contract, frozen inputs, Git source tree, build inputs, build, capture session and evidence hashes together at production time. Resolve them again through core/review.py, core/playable_review.py, openspec_verify.py and delivery_planning.py before action. Require authenticated decisions in every applicable gate. Never manufacture a graph vote from a screenshot or a playable vote from a code verdict. Prove any metadata-only completion links to the reviewed parent and leaves all reviewed payloads identical. If a required connection cannot be proven, stop before transfer and return changed semantics to planning.

Freeze live protocol before dispatch. Use subscription-first authorized providers, protect independent final review capacity and enforce the approved ceiling within the existing ledger. No paid fallback. Interrupt after a settled unit and durable checkpoint before the next dispatch. Reopen with revalidated authority, accounting and pins. Test ambiguous paid stops offline. Keep the full hold pending separate reconciliation. Obtain an actual owner revision, scope invalidation, rebuild and repeat affected Editor and Windows player checks against approved references and frozen timing limits. Keep creative direction, baseline, independent review and human acceptance distinct.

Use blocking Verify followed by separately authorized target sync, archive and local transfer via delivery_archive.py and controlled_delivery.py. Check destination, unoccupied feature ref, operation witness, receipt and retained history from a new process. Bind the final owner's decision to the immutable report digest separately from feature votes. Evidence changes invalidate that assessment.

### 5. Preserve test and adapter boundaries

Independent test ownership covers all scenarios, including tampered joins and missing gates. Record behavioral RED and freeze tests, fixtures and helpers before implementation. Return defects in tests or contracts to planning. Keep Unity CLI, player and path case behavior behind StackAdapter boundaries. Preserve generated-file ownership exemptions, reference checks, per-unit defect classification and blocking verification. contract_version remains the sole cycle at specs/<NNN-feature>/contract.v<N>.json beside spec.md.

## Risks / Trade-offs

- A private receipt expires → retain authorized evidence by policy and mark unrecoverable proof blocked.
- Machine load changes timing → pin environment and windows, disclose variation and repeat inconclusive checks.
- Integrated work exceeds the allowance → stop at admission and preserve completed work and reservations.

## Migration Plan

Start with read-only offline assessment. Rehearse denials before live use. No existing store rewrite is planned. Apply I1–I3 to any durable format change before adoption. Disable the new entry point on failure, retain records and reconcile outstanding effects through existing controls. Never reverse a delivered ref automatically.
