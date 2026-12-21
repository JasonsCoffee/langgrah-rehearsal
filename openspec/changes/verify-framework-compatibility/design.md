# Design

## Context

The first M01 change supplies recovery evidence and an unoptimized source revision. Gate execution on a matching inventory and verified rollback set. Neither the planning branch nor a dirty worktree qualifies by default.

## Goals / Non-Goals

Establish a repeatable comparison, identify compatibility limits and prove independent reconstruction. Exclude new runtime features, live providers, production migration, canonical selection and automatic acceptance.

## Decisions

1. Keep a maintainer-owned, digest-frozen fixture pack in tests/fixtures/framework_compatibility/ and an external runner in scripts/framework_compatibility.py. Mount identical inputs against each isolated revision without modifying it. Check which revision supplies imports. Use deterministic clocks, synthetic providers and fake tools with network denied, secrets absent and writes confined to disposable roots. Live benchmarking adds cost and makes attribution uncertain.
2. Pin every J1 input in the fixture manifest. Capture per-case outcomes, calls, input and output counts, repair steps, confirmed charges and unresolved holds before admitting reviewed deltas. Separate simulated counts from real receipt evidence. Never fill gaps with zeros. Report unsupported paths and block claims that depend on them. Compare like-for-like settings and explain each difference.
3. Exercise StackAdapter with synthetic audio and both case policies. Assert ownership outcomes including generated-file exemptions and inspect core imports for stack dependencies. Keep blocking verification, per-unit defect_class and contract_version as the only cycle number. No path lowercasing. A Unity-only smoke test misses portability failures.
4. Inventory persistent readers and writers including contracts, snapshots, journals, budget and effect receipts, review and acceptance records, evidence references and recovery manifests. Publish observed schema identifiers, permitted operations, diagnostics and fixture IDs in docs/storage-compatibility.md. Treat absent versions explicitly. Never infer resume from readability or use the cycle as schema version.
5. Test an evidenced older-to-current mapping on synthetic copies. Keep immutable source bytes, old-to-new identity mapping and a separate completion marker gated by hash, reference and ledger comparisons. Resolve original historical links separately from current eligibility. Prefer reversible copies over in-place rewrites. Missing support is a finding, never a fabricated migration success.
6. Evaluate only authorized mapped deltas after reference measurement. Use a separately authorized exact candidate commit in two independent clean checkouts. Compare content, normalized results, discovery and policy references. Keep raw evidence private. OpenSpec records only redacted outcomes and identifiers and cannot authorize runtime actions.

## Risks / Trade-offs

- [False equivalence] → Normalize only incidental timestamps and checkout roots. Keep identities, ordering, amounts, grants and holds exact.
- [Tests depend on developer state] → Use fresh environments, cached pins and no shared working files. Fail on missing inputs.
- [Unreviewed behavior changes] → Defer disputed deltas, preserve the original and return scope changes to planning.

## Migration Plan

Interrupt a copy before completion, reject partial state, restore and verify original bytes. Repeat migration twice, including replay against completed output to detect duplicate effects. Recheck evidence and accounting. On failure isolate the failed copy and fall back to the preserved reference. No production conversion or reset of usage is authorized.
