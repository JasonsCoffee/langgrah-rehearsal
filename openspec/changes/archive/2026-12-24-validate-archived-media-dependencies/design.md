# Design

## Context

See proposal.md and the W1 reproduction in openspec/changes/archive/2026-12-24-revalidate-playable-reviews/verify-report.md. In scripts/verify_playable_review.py the observation and media paths already share route and grant checks. Only observation compares files beneath receipts, and that comparison currently depends on readiness. Raw pixels, frame measurements and PNGs belong to one capture session.

## Goals / Non-Goals

**Goals**

Enforce the same capture integrity rule for an archived observation and every request for a frame from that capture. Preserve original bytes, comparison, motion controls and the existing decision history.

**Non-Goals**

No new storage format, cache, delivery step, acceptance policy, live production behavior or replacement study. Keep runtime contracts and the planning change separate.

## Decisions

### Validate the owning session

Factor the capture check out of the study host's observation logic. Resolve the selected opaque key through the host-owned mapping to the exact baseline or revised root and session. Match that session to its authorized receipt and verify the receipt bytes against the external pin before reading the manifest. Validate the selected file's membership and expected digest. Compare the actual file set and contents with the complete receipt inventory. Fail closed on malformed records, missing or unexpected files, unreadable bytes, links and root escapes. Check confinement before reading, including directory traversal. Do not accept a replacement manifest supplied by the client.

Use the same check for each applicable archived capture on inspection, including sessions without approval readiness. Retain broader source, assessment, decision, build and authority checks. Approval eligibility cannot authorize disclosure.

### Check both sides of a read

Use the existing authorization callbacks around original-byte retrieval in src/unity_coder/playable_review.py. Require the same valid grant and capture identity at both points. Keep the image digest check and existing safe failure response. Revalidate on direct requests, retries and reconnect. A prior successful inspection or file timestamp cannot stand in for the current bytes.

The study host owns receipt interpretation. Preserve the generic media interface, synchronous checks, adapter path semantics and engine-independent core. The test owner freezes new synthetic cases alongside the full suite before implementation.

### Bound playback work

Validate only the owning capture session per media request. Replaying the entire study would repeatedly verify unrelated builds. Check actual frame advancement and displayed native dimensions under normal playback, including the larger profile. If reads overlap, preserve alignment and discard stale responses without weakening validation. Record observed latency without inventing a new performance threshold.

## Risks / Trade-offs

- Changes during reads → inject a deterministic mutation between authorization checks and require denial without a payload.
- Extra file reads → measure both sizes and repeated requests. Keep validation independent of previous successes.
- Private evidence contamination → mutate only disposable fixtures. Compare retained hashes before and after read-only replay.

## Migration Plan

Existing archives require no rewrite. Restart the local listener with the approved route and pins documented in docs/playable-review.md. If integrity cannot be established, keep the affected media unavailable and recover the approved originals before retrying. Never restore a permissive fallback.
