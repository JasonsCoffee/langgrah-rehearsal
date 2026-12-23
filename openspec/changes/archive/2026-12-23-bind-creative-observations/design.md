# Design

## Context

W1 occurs between execution and receipt creation. In src/unity_coder/adapters/unity/creative_tools.py, observe copies request fields and hashes the submitted data. In src/unity_coder/core/creative_tools.py, verify checks consistency against that receipt. In scripts/verify_creative_tools.py, observation supplies the same session as both expected and actual, and review reads a receipt directly. A post-creation equality check cannot prove where the data came from.

## Goals / Non-Goals

Require evidence from the actual operation at issue and at consumption. Preserve the existing request model where practical, read-only access to old records and the current authority boundaries. Exclude new providers, unrelated scheduling changes, production artwork, replacement approvals and automatic replay.

## Decisions

### Establish facts at execution

Before dispatch the host binds the expected operation, project, candidate, inputs, output role, allowed environment and a unique execution identity. Separately collect the actual mode, session or snapshot identity, process where applicable, observed version, diagnostics, completion, output identity and digest from the controlled execution. Keep immutable evidence in host-owned storage outside worker access. Correlate the two by execution identity. A caller-supplied copy of the request or an adjacent self-reported digest cannot serve as the independent source.

For offline inspection use the inspected snapshot and inspection tool identity. For batch and live use CLI launch records, observed Editor mode, project, process and actual result. For player capture bind the launched process and build, candidate, frame identity and digest from the producing session. Distinguish multiple frames from the same run. Prefer existing CLI operations and limit managed extensions to uncovered observations. Never infer version compatibility from a nonempty string or equate an arbitrary environment identifier to a version.

### Check both boundaries

Core owns typed stack-neutral comparisons. The Unity adapter collects facts and applies adapter path identity rules. Resolve trusted records by operation and output before issuing a receipt. Require success and matching constraints, rehash the exact retrieved bytes against the independent digest and consume those same bytes. Check again on reload before verification or creative review, including both comparison frames and import evidence. Fail closed on stale, missing, duplicate or inconsistent records. Do not let a caller opt into a weaker path.

Preserve current low-level receipt consistency tests. A matching legacy receipt can still be internally consistent without proving origin. Keep that distinction explicit in the API and audit every consumer. A filename or format check alone cannot distinguish two valid images.

### Verification and ownership

Independent test authoring covers pre-issuance substitutions, valid modes, foreign sessions, changed data after recording, cross-run replay and historical reads. Freeze all cycle tests before production edits. Keep implementation outside frozen tests. Use private synthetic inputs. Real evidence is required for TOL-004. Retain blocking verification, per-unit defect classification, generated-file exemptions and contract_version as the only cycle number. Keep runtime contracts separate from this OpenSpec change.

## Risks / Trade-offs

- Saved evidence may lack an independent fact. Report that mode as blocked until a fresh authorized isolated observation is available. Never reconstruct proof from the disputed submission.
- New checks could accidentally remove historical access. Exercise old and current receipts separately and compare original approval and image hashes after restart.
- Tool versions and output roles may differ within one run. Bind each result individually and reject ambiguous matches.

## Migration Plan

Add the trusted observation path, update all active callers and document compatibility. Keep older records unchanged. A new decision requires current proof and remains subject to human authority. On rollback disable affected new admissions, retain receipts and usage, restore only isolated authorized copies and rerun compatibility checks. Do not restore acceptance of unbound evidence.
