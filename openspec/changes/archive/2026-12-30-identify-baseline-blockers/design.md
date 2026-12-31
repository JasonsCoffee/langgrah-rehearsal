# Design

## Context

W1 is a reporting defect in scripts/release_baseline.py. The archived verification at openspec/changes/archive/2026-12-30-establish-release-baseline/verification.md records the original denial evidence. The prior capture remains a historical observation. Current tests exercise refusal but do not distinguish the affected object.

## Goals / Non-Goals

**Goals**

Make attributable failures actionable through existing JSON diagnostics while retaining independent readback, confidentiality and deterministic outcomes.

**Non-Goals**

Do not change eligibility, trust policy, stored records, historical evidence, authorization or the selected Git state. No network access or live checkout mutation is required for the regression suite. Do not change runtime Architect contracts, graph behavior, stack adapters, path case rules, generated file handling or cycle and verification semantics.

## Decisions

### Preserve the response contract

Keep state blocked, exit 2 and the reason string. Append a fixed role or safe checkout identifier to the relevant reason prefix. Existing specific owner and inspection reasons remain valid. Document suffixes for consumers that compare whole strings. A new output object would add migration work. Never emit exception details, untrusted field values or raw Git output. Preserve success serialization and version one exactly.

### Attribute refs by approved role

In observe, retain exact equality including multiplicity. On mismatch compare required observations separately. Prefer symbolic HEAD when its target is missing or wrong. Attribute an inconsistent or missing HEAD object observation to HEAD when the target branch itself matches. If the branch tip differs and HEAD mirrors it, report the branch. Use fixed labels head, main, default, m10 and audit with that precedence across independent faults. Main, M10 or audit retain their own labels if also the default. Never interpolate a policy or remote string into a reason.

In lineage, associate parent and ancestry checks with the commit being checked, including the fixed reference role. Handle missing Git objects at the narrowest proven scope. Check both passes through observe. Retain stage-level denial for malformed or unassignable data and failures before trustworthy identification. Avoid converting observations to a name-only dictionary that hides duplicate rows.

### Attribute checkouts without weakening readback

Reuse the first 16 hex digits of SHA-256 over the existing resolved forward-slash UTF-8 path. Derive the identifier as soon as a stable registered identity is available, even if inspection fails. If canonicalization cannot safely establish the identity, block at the registration stage. Keep the exact path spelling and existing private identifier algorithm.

Keep manifest ordering and equality checks. On failure in registered, custody or execute, compare affected sets and per-checkout values separately for diagnosis. Use a stable order within the failing stage, such as the lowest affected safe ID. Preserve the original rejection on duplicate, ambiguous or reordered entries. Never consult unverified record fields for attribution. Confirm pin, format, policy and identity consistency first. Derive identifiers from validated locations rather than forwarding a supplied identifier. Use a stage reason on malformed input, identity collision, non-checkout drift or invalid pin. A reason must never turn a failed comparison into success.

### Evidence and ownership

Add tests/test_release_blockers.py with disposable fixtures from tests/test_release_baseline.py. Observe JSON directly, including stderr and file state. Keep both existing test files and assertions frozen. Record RED before implementation, then freeze the new module. Keep all code edits in scripts/release_baseline.py and document reasons in docs/release-baseline.md. Reproduce both W1 probes and compare pre-change successful records with corrected readback on the same isolated fixture.

## Risks / Trade-offs

- A single reason can hide another fault → report the first deterministic failure and require another check after correction.
- Untrusted data could enter a portable message → use closed role labels, locally derived identifiers and sentinel tests.
- A more permissive comparator could hide drift → keep the original blocking comparisons authoritative and diagnose only their failures.

## Migration Plan

No data migration. Preserve the prior script as a private pre-edit comparison input. Reverting the diagnostic changes alone restores earlier messages. Do not reset the worktree or replace pre-existing local edits. Qualification and release actions remain separate.
