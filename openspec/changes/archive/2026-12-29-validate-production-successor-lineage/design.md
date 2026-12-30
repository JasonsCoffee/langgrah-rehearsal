# Design

## Context

See proposal.md and the production-successor-lineage delta. The operator reopens archived Verify evidence and native refs. Core journey checks the restart, final revision and delivery together. The ledger report includes handoffs and per-operation accounting. A handoff can retire several runs. The identity of a reviewed parent comes from the revision evidence.

## Goals / Non-Goals

**Goals**

Keep the original restart independently testable. Authenticate each transition from that run to the final proof, including the selected parent when several sources share a budget. Preserve assessment reproducibility.

**Non-Goals**

No changes to dispatch, spending policy, approvals, delivery, artifact retention or existing contract formats. No extra cycle counter, engine imports in core, new dependencies or expansion of the M10 matrix. Planning files remain outside runtime inputs.

## Decisions

1. Separate checkpoint equality from final identity in src/unity_coder/core/rehearsal.py. Keep the existing same-run path when no chain is supplied. Reject unexplained extra links. For distinct runs require a bounded ordered sequence of normalized transitions. Check each previous target equals the next source, contract_version increments once, project and feature stay fixed, and no node repeats. End exactly at the Verify run, contract and approved parent. Matching feature names or a common budget cannot prove this.
2. Place trust at the operator boundary in scripts/production_rehearsal.py. Require a trusted read-only resolver for cross-run evidence at reopen and again at assess. Resolve the original checkpoint and independent restart observation, operation receipts and holds. Resolve each revision request, owner decision, scope invalidation, source candidate, successor seed provenance and resulting candidate from retained originals. Match the authorized parent to a source of the exact approved handoff and check its target, path, contracts and authorization at the time. A prepared seed may differ from its parent only under documented authorized changes. Never treat an expired execution grant as current permission. Require current inspection rights.
3. Reuse existing contract snapshot resolution with adapter path rules and the established revision checks. Verify exact dependency bytes and predecessor digests. Match the latest review, build, votes, archive, destination and witness through existing readers. Do not infer a decision from a digest or accept a caller-supplied success flag. Missing proof fails closed at the affected link.
4. Match ledger_report entries and handoffs to the same trusted snapshot used for reconciliation. Check all settled checkpoint keys against their original run and contract. Include unrelated retired attempts in feature costs once without using them as ancestors. Preserve unknown holds. Bind ordered evidence digests to the existing lineage digest. Reopen before invoking the owner decision callback and reject drift. Keep private payloads out of diagnostics.

## Risks / Trade-offs

- Incomplete retention → report the missing link and leave M10 open. Never reconstruct a missing vote or replay a paid request.
- A forged summary passes structural checks → exercise fresh readers and altered underlying bytes in offline integration tests. Freeze new tests before production work and preserve the existing suite.
- Later changes invalidate evidence → compare source and receipt pins on independent reads. Keep verification blocking.

## Migration Plan

Add the optional cross-run path without rewriting old reports or snapshots. Verify the original one-run fixture and a synthetic two-hop journey first. Inspect the retained M10 case only with current rights. On rollback, disable the new path by reverting only the implementation under separate change control and withhold cross-run readiness.

## Approved scope extension for distinct feature names

A planning change and an accounting feature can have different names. Preserve the legacy one-run and equal-name paths. For a differing successor feature, use the single ledger path selected by the authenticated chain. Require the approved contract digest and a uniquely corroborated criterion in its Verify task links. Match the exact change task, criterion anchor and implementing units against the trusted production trace for that contract. Bind that evidence into the refreshed assessment. Missing, ambiguous or changed associations block assessment. Never select by suffix, rewrite charges or accept a caller alias.
