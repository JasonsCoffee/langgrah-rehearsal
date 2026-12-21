# Tasks

Apply scope is documentation publication only. The implementation milestones in design.md require separate proposals. No runtime behavior changes here, so use offline document and CLI checks. In downstream changes independently author tests, observe meaningful RED, freeze all cycle tests before implementation, then verify GREEN and refactor without changing frozen tests.

## 1. Check the approved inputs

- [x] 1.1 Compare docs/framework-capabilities.md and docs/engineering-requirements.md with docs/requirements-traceability.md. Confirm 69 unique capability IDs, 41 distinct criterion IDs and all twelve decisions. Resolve any drift from 7563bc3 before publication.
- [x] 1.2 Read openspec/changes/plan-next-generation-rehearsal/design.md against docs/decisions.md and docs/loop-control.md. Verify current approval, presentation, Judge and accounting rules remain binding and no milestone claims a pass.

## 2. Publish the reviewed sequence

- [x] 2.1 After group 1, publish docs/implementation-roadmap.md from openspec/changes/plan-next-generation-rehearsal/design.md. Use a standalone title, remove change-local publication instructions, adjust relative links and confirm all ten milestone outcomes and rollback gates remain present.
- [x] 2.2 Compare the published allocation table to the approved ID sets and direct prerequisites in docs/requirements-traceability.md. Require each ID exactly once in the primary allocation, every prerequisite earlier in reading order and zero unresolved links. Report missing, extra, duplicated and inverted IDs separately.
- [x] 2.3 Link docs/implementation-roadmap.md from docs/README.md. Resolve the link from the index and confirm the four approved inputs are unchanged with git diff against the starting revision.

## 3. Review and verification

- [x] 3.1 Review specification compliance first. Check docs/implementation-roadmap.md against docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md and the proposal. Confirm no runtime authority, costs, delivery or branch actions follow from publication.
- [x] 3.2 Review documentation quality and code scope second. Inspect `git status --short` and `git diff --check` plus new files. Require portable paths, usable links, no unrelated modifications and no code changes. Resolve findings and rerun affected checks.
- [x] 3.3 Run `pnpm exec openspec validate plan-next-generation-rehearsal --strict` and `pnpm exec openspec status --change plan-next-generation-rehearsal`. Require successful validation and complete planning artifacts with specs skipped.
- [x] 3.4 Write openspec/changes/plan-next-generation-rehearsal/verification.md with fresh commands, exit codes, coverage and ordering results, review findings, resolutions and unmet checks. State that no runtime tests were frozen for documentation publication and no implementation milestone has been verified.
