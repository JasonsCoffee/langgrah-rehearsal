# Design

## Context

See proposal.md and parent W2. scripts/production_rehearsal.py uses check_repair at generation and on readback. The helper checks equality and reductions, while the read path discards the unit and spread fields. The five compatibility cases already have a separate reference. The approved protocol pins tests/worker_context_probe.py and the workload inputs.

## Goals / Non-Goals

Make the deterministic measurement independently checkable at both boundaries. Keep existing report shape, current matrix and lineage guards, and the exact human decision digest. Do not change the optimizer, counting rules, immutable original workload, archived reference, approved matrix, runtime authority or ledger.

## Decisions

1. Add tests/fixtures/production_rehearsal/repair-reference.json as a reviewed expected pair and summary. Derive it independently from the pinned workload, compare the existing privately retained measurement a2b98a42 and fresh replay, and check RAW and EXPECTED bytes explicitly. Recompute lexical counts from captured synthetic prompts and responses using the documented tokenizer. Keep only digests, counts, markers, version, repetitions, units and spread. Pin the reference by a normalized file digest in the operator, independent of submitted data. Never learn expectations from the report being assessed.
2. Require the original side and scoped side in order. Check the complete shape and exact types before comparing canonical values. A boolean cannot stand in for a count. Validate each pair, recompute variation and require zero spread across the three deterministic repeats. The current lexical counts are 3713/1751 and 580/80. Preserve marker, version, lower-count and compatibility checks. Give field, side and sample diagnostics without printing private values.
3. Validate fresh output and input using one operator check. Capture canonical measurement identity before trusted callbacks, compare the original inputs with that identity after matrix resolution before a decision and again after approval. Preserve existing history, matrix and ledger checks. Do not retry an owner callback or make acceptance a delivery grant.
4. Three existing tests supply minimal placeholder pairs. Seek explicit permission before substituting only valid measurement setup and refreezing. Keep prior hashes, assertions, negative controls and independent workload tests intact. No production exception for fixtures. New tests must exercise the real operator without mocking the measurement gate.
5. Keep this in offline tooling. Existing adapter boundaries, path rules, blocking verification and contract_version remain unchanged. No new core dependencies or runtime artifacts.

## Risks / Trade-offs

- A future legitimate optimization changes the expected pair. Require explicit review of the changed treatment and a new baseline. Never silently repin.
- Copies of a known reference cannot prove execution. Continue requiring a fresh independently observed offline comparison and matching source pins before the milestone decision.
- A stricter reader rejects incomplete old inputs. Preserve originals and obtain fresh measurements locally under the existing protocol.

## Migration Plan

Reproduce the failures, freeze the reference and authorized test setup, implement and compare against a fresh clean reference. If validation fails, retain all prior reports and withhold the assessment. No persisted store migration or live replay.
