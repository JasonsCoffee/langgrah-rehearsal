# Design

## Context

See proposal.md and the two capability deltas. Compiler publication writes the runtime contract last. Session.evidence currently loads all cycles from one runtime root and collects files by group and path. The archive and transfer checks compare those collected hashes. A per-version read alone would still collapse repeated keys.

## Goals / Non-Goals

**Goals** — Keep the public contract layout and preserve exact input bytes through restart, reconciliation, Verify and historical recovery. Maintain blocking verification and explicit human authority.

**Non-Goals** — No contract rewriting, new cycle counter, automatic discovery of private paths, new model requests, live task reconciliation or changes to accepted branch contents. OpenSpec planning stays separate from private runtime data.

## Decisions

1. **Bind snapshots outside the working tree.** The trusted host supplies a protected store and an enrolled project, feature and lineage identity. Use contract_version and exact SHA-256 with the enrolled predecessor link. Store a canonical manifest of original contract and typed references with relative paths, lengths and byte digests. Use verified content-addressed blobs within the same access boundary. Bind the manifest digest in protected host state independently of the stored files. A mutable directory copy alone cannot detect substitution. Keep the existing runtime contract beside spec.md.

2. **Publish under a guard.** For enrolled production hosts require a snapshot before reporting publication success. Validate the actual referenced bytes under adapter path rules. Reject traversal, aliases, links, junctions and changed reads. Stage immutable blobs and manifest, record pending intent, publish the original runtime files with contract last, then commit eligibility after rereading both sides. Serialize competing publishers for the same lineage. Replay only matching intent and bytes. Incomplete publication cannot enter execution or Verify. Keep all storage stack-neutral and outside coder ownership.

3. **Resolve by cycle.** The trusted delivery session starts from the accepted invocation digest, walks previous contract pins and checks consecutive versions. Materialize each verified dependency set in a separate private read-only view for existing load_contract checks in ascending order. Retain previous-contract comparisons, cycle and unit limits, compiler admission and live fourth-cycle authorization. Never use a client-selected resolver. Keep current approval, task, source, Judge, completion and checkbox checks independent. Historical bytes cannot authorize action.

4. **Preserve inventory identity.** Give new evidence a format discriminator and version-qualified entries for manifest, contract and dependencies. Include their digests in proof identity and retained archive inputs. Compare records and bytes afresh at preview, before writes and on restart. Historical reads verify retained entries under disclosure rights without active planning files. Transfer reopens authorized inputs and the matching proof. A latest-only inventory cannot support this check.

## Risks / Trade-offs

- Storage growth → Share identical blobs only within authorized retention boundaries. Retain all referenced originals and avoid new cleanup operations.
- Downgrade to legacy verification → Select format from trusted enrollment and proof identity. Missing or damaged enrolled records block. Report version, role and relative path without exposing private contents.
- Stale evidence → Freeze independent offline fixtures before implementation. Compare proof and inventory after fresh-process recovery and assert no effects for stale grants or mutated inputs.

## Migration Plan

Preserve existing flat-root readers and pins for unenrolled compatible histories. For conflicting originals, an authorized operator supplies explicit per-cycle roots. Validate the full chain against the enrolled tip and original byte pins before making the imported set eligible. Use the same guarded storage and conflict rules as publication. Do not upgrade old approvals or rewrite old receipts. Roll back by stopping new enrollment, retaining snapshots and outstanding intents, and blocking unsupported readers for enrolled runs. Resume M10 separately after corrective Verify.
