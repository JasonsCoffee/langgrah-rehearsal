# Design

## Context

See proposal.md and the parent task 4.6 preflight. Three different gates reject the same successor. Each needs its own proof. The earlier owner behavior vote remains evidence about the predecessor only.

## Goals / Non-Goals

Keep one reviewed parent, one writable producer, one unchanged downstream consumer and one exclusive accounting path. Keep OpenSpec planning separate from runtime contracts, run records and protected evidence. Exclude general graph reuse, broad grant renewal, old mandate mutation, private project edits, paid requests and finalization of the prior candidate.

## Decisions

### Bind a fourth cycle to a trusted successor

Propose a limited superseding decision alongside the existing rules in docs/production-rehearsal.md and docs/decisions.md. Preserve D-29 abandoned-run recovery. This path starts from authenticated owner rework after a successful independent review. It cannot reopen accepted, cancelled or abandoned work.

The host validates a bounded owner grant for this project, operation, parent run, third contract, reviewed source, evidence, owner revision, successor identity, planning and frozen input hashes, expiry and ceiling four. Recheck revocation and the ordered lineage at every boundary. Bind the compiled fourth digest before admitting effects. A private draft may establish the digest under the scoped input grant. Keep the default three when no grant exists. Reject a global default change and any limit supplied by a contract.

Thread the trusted bound through contract_compiler validation, publish and admit, contracts loading, budget enrollment and resume. Audit CLI history loading and delivery_planning verification for consistent proof resolution, including archived inputs. Historical reads never revive spending. Use contract_version alone. Preserve previous roles, lineage, ownership, per-unit attempts and separate write authority.

### Keep the consumer pending until integration

Add a distinct classification in production_successors. Retain the existing upstream path and its strict checks. Compare the two verified bundles, approved revision, prior tests and review, adapter-normalized paths, unit identities, output hashes, interface, dependency direction and obligations. Require an exhaustive explanation for each changed source, check, instruction and frozen test. For localized expectations prove that only approved values changed and assertions and coverage remain intact. Unexplained semantic changes require planning.

The existing local_executor reuse path selects the consumer for coding. For the new direction select only the producer. Independent test review must see pinned live checks. Freeze before coding. Preserve actual baseline failures and require trusted attribution to the old producer values for every failing mapped assertion, including consumer failures. Treat unclassified or operational failures as stops. Never mark the consumer green from a failing baseline.

Exclude the pending consumer from worker allocation, retry and write paths. Keep it in the verification selection. After integration and again following refactoring, run blocking verification of both units on the exact candidate using the stack adapter. Record consumer satisfaction once with current hashes, frozen suite, actual mapped results, reviewed coverage and authority. Revalidate before advancement and on restart. Invalidate changed proof across rollback, repair or drift. Retain per-unit defect classification. Consumer findings needing edits return to planning. Preserve independent final review, live checks and fresh human gates.

### Preserve the spent final and reserve a new one

The ordinary unused-reservation path remains strict. Extend execution_ledger preview and reconciliation for a separate settled-review case. A converted flag alone is insufficient. The trusted resolver must reopen the original request, provider settlement and charge, accepted independent verdict, passing full suite, candidate files and matching authenticated review records. Both review surfaces must agree on explicit revision rather than complete acceptance. Check historical contracts, lineage and active successor mandate. Deny mixed sources, other obligations, missing or inconsistent evidence, uncertain exposure and competing work.

Bind these proof digests to the exact preview, path, current ledger digest, actor, expiry, predecessor and successor limits and operation key. Under the run lease and ledger lock revalidate before publication. Retire old spending, retain its charged final and all prior history, and reserve the new final atomically. Never clear final_converted on the predecessor. Use a versioned transition readable by current validators, with unsupported readers failing closed. Reuse durable recovery and projection reconciliation. Exact replay verifies the original result without charging or reserving twice.

For the offline example 13 of 18 calls remain charged. Two coder and three Judge calls remain, including the final Judge. With 150632 input and 17184 output charged, protecting 200000 and 50000 leaves 2049368 input and 532816 output spendable before narrower constraints. Show all levels and role totals. Only a separate exact approval can install a preview.

## Risks / Trade-offs

- False attribution → freeze negative fixtures for changed interfaces, hidden assertion loss and independent consumer failures.
- Approval drift → recheck evidence and permissions at use, preserve historical votes and require new candidate decisions.
- Partial publication → inject failures around durable writes and reopen twice from disk. Stop on ambiguity.
- Overfitting → use synthetic cross-stack fixtures, no engine dependencies in core, no private inputs in version control.

## Migration Plan

Deploy readers and offline proofs before enabling the new path. No automatic history conversion. On rollback disable new transitions, preserve every ledger and receipt and require a compatible reader for already recorded operations. Never replay a paid operation to reconstruct evidence.
