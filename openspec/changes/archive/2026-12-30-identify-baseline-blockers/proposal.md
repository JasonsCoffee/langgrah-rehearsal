# Proposal

## Why

M11.1 Verify found that the release baseline rejects inconsistent inputs but can leave the maintainer unable to locate the problem. W1 affects the remote uncertainty and unresolved checkout scenarios before handoff refresh.

## What Changes

- Distinguish symbolic HEAD and individual approved refs on missing, mismatched or divergent observations.
- Use the existing redacted checkout identifier on registration, ownership, inspection and attributable drift failures, including fresh-process readback.
- Define a stable choice when several objects disagree and a safe stage-level failure when the evidence cannot identify one.
- Prove diagnostic precision and privacy together with unchanged blocking, preservation and successful readback behavior.

## Capabilities

### New Capabilities

### Modified Capabilities

- `release-baseline` — clarify the observable attribution and redaction guarantees for the two existing identification requirements.

## Impact

M11.1 corrective work follows docs/post-m10-readiness-audit.md F1–F2, docs/release-baseline.md and the warning in openspec/changes/archive/2026-12-30-establish-release-baseline/verification.md. Scope is scripts/release_baseline.py, a new offline regression module and diagnostic guidance. Preserve the original frozen tests, accepted evidence and current uncommitted work.

Blocked reason strings gain safe specificity. Document exact-string compatibility for operators. Keep exit status 2, the JSON envelope, successful output, policy and manifest formats, and all checks intact. No new dependency, action authority, runtime, schema migration, actual branch operation or live credentials are needed.
