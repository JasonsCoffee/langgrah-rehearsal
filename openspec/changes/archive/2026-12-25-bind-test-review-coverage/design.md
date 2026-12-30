# Design

## Context

See proposal.md and the parallel-tdd delta. Two freezes matter. Compiler admission pins test bytes and a verification plan before the graph starts. The coordinator freezes the runtime suite after review and baseline execution. During preparation the second flag alone cannot tell the executor whether an edit is permitted.

## Goals / Non-Goals

**Goals**

Keep the test Judge independent, show the applicable division of coverage and stop rejected immutable tests at the original review step. Use ordinary receipts to prove what the reviewer received.

**Non-Goals**

No new Judge, implicit acceptance, change to live thresholds, permission expansion or automated reopening of the interrupted rehearsal. Preserve format 1, the existing graph stages and contract_version. Keep target data and platform probes outside core.

## Decisions

### Bind coverage at admission

The trusted host supplies a current compiler admission resolver for production contracts. Detect the production companion commitment through the pinned spec and the host's enrollment. Losing either required input must block a production route. A missing resolver cannot downgrade an admitted job to editable preparation. Preserve the legacy path for positively identified ordinary editable contracts.

Resolve the admitted bundle and compare contract digest, spec commitment, version, task links, verification digest, unit path and exact test hash with the integration snapshot. Use adapter path rules. Validate again at disclosure and recovery. Treat a missing pinned test or changed bytes as a hold before the missing-file authoring branch. Keep original source and grants outside worker control.

### Send only mapped obligations

Join author and test IDs to implementing units, criteria and feature trace. Select the referenced checks once in stable order. Include relevant scenarios, threshold, rubric, capture and evidence expectations, explicit exclusions and manual scope. Derive assignments only from admitted mappings and actual test links. Require independent assessment of missing assertions and incomplete mappings. Never infer coverage from a check level, a keyword or a planned result.

Add this compact projection to the existing review prompt. Exclude unrelated features, private paths, identity cues and worker notes. Check material categories and current rights through the host inspector. Preserve the existing output schema. Bind the projection digest, test hashes, contract, candidate and unit to the durable review identity and original model request. Refuse changed evidence before reuse. A whole-plan dump would increase exposure and cost.

### Route by immutability before retry

On a settled negative verdict, retain the original review and record a blocking contract finding for the test author with affected mappings. Use the existing dossier and contract-rework path before incrementing authoring attempts, assigning work or reserving resources. At the cycle limit preserve the existing abandonment semantics with the defect attached. Keep valid negative replies separate from malformed output, unknown usage and transport failures. Preserve bounded editable preparation as described in docs/boundary-contract.md. Clarify this distinction in the operator guide.

## Risks / Trade-offs

- **False confidence** → Test approval leaves live observation, full verification and human gates open. Include an uncovered automated criterion as a negative control.
- **Replay or drift** → Recheck the exact original binding and rights after a process restart. Keep old receipts readable for audit. Never retrofit evidence into a paid request.
- **Compatibility** → Exercise legacy authoring, pinned rejection, exhausted cycles and mixed-author plans independently through the registered host. Measure prompt inclusion and call counts offline.

## Migration Plan

Deploy the resolver, disclosure validation and executor checks together. Update the private host separately before any later authorized run. Existing pending transactions stay on hold for reconciliation. Roll back by stopping new admissions and retaining the complete records. A rollback must not expose pinned inputs to authoring or replay a settled review.
