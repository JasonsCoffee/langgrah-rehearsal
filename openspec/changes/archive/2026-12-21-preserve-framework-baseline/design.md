# Design

## Context

The planning inventory found 24 tracked edits and two untracked compact-edit files on codex/coder-allowance, plus a separate untracked handoff on codex/superpowers-openspec. These counts are observations. Refresh them at Apply. Ancestry alone cannot recover working files.

## Goals / Non-Goals

Provide a private recovery set, a reviewed source map and a clean reference for M01 measurement. Exclude optimization, permanent branch selection and runtime changes. Keep OpenSpec evidence separate from Architect contracts, runs and receipts.

## Decisions

1. Use a standalone offline tool in scripts/framework_baseline.py. Read Git refs and NUL-delimited paths with optional locks disabled. Record HEAD, index objects and modes, working bytes or deletion markers, and nonignored untracked files separately. Hash raw bytes before and after capture. Store Git objects and recoverable content in an access-restricted location outside all checkouts, keyed by logical checkout ID and relative path. A patch alone loses binary, untracked or staging information. Block unsupported index states, link escapes and ambiguous ownership. Keep ignored runtime data untouched and outside the source set.
2. Compare merge bases, reachability, equivalent patches and resulting trees. Review unique changes by owner and purpose. Explicitly classify both compact-edit files, related tests, pending D-33 and unrelated user material. Never infer policy approval from source presence. Prefer an allowlisted source map over a bulk merge. Exclude all pending optimizations from the initial J1 reference.
3. Restore each framework layer in a disposable copy and compare both Git state and raw hashes. Rebuild the clean selection independently twice without borrowing objects from the originals. Compare normalized tracked trees and separate raw recovery manifests so line-ending filters cannot hide loss. Record expected planning-only additions separately and reject unexplained drift. Give verify-framework-compatibility the unoptimized revision, ordered reviewed deltas and rollback identities. Only its post-measurement stage may integrate authorized deltas.
4. Freeze maintainer-owned synthetic repository tests before implementation. Keep source identity exact and leave runtime path comparisons to StackAdapter. No graph imports, stack coupling, generated-file rule changes, cycle counters, verification changes or reassignment of per-unit defects.

## Risks / Trade-offs

- [Concurrent edits] → Stop on changed tips, index or bytes. Refresh with owner review.
- [Sensitive content] → Keep full manifests and payloads private. Publish only reviewed relative source mappings, hashes and outcomes.
- [Identical bad copies] → Compare both against independently recorded expected content and inject missing or contaminated inputs in tests.

## Migration Plan

Run inventory before source writes, then rehearse only in isolation. On failure quarantine the output and reconstruct from the pinned base and verified layers in a fresh directory. Never reset, stash, clean or retire an original checkout. No storage migration occurs here.
