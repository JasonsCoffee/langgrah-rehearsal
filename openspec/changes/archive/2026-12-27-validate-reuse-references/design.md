# Design

## Context

See proposal.md and the production-contracts delta. Compiler.compile builds a three-entry reference map and exports those same fields on the runtime contract. The existing bundle check links plan, spec and contract hashes. It does not directly compare the duplicated fields. The downstream structural check rejects legitimate changes before the trusted host can assess them.

## Goals / Non-Goals

**Goals**

Keep structural checks deterministic and semantic approval independent. Use actual compiler bundles for both sides of the comparison.

**Non-Goals**

No wire migration, new grant, consumer edit, model dispatch or change to upstream reuse. OpenSpec records stay outside runtime contracts. Keep contract_version as the cycle, blocking verification, existing ownership and per-unit decisions intact.

## Decisions

1. In production_successors, restrict the new comparison to downstream eligibility. Require the compiler's exact three keys and exact path and sha256 fields in both plans. Check the paths against presentation.json, coding-profile.json and environment.json and validate lowercase 64-digit hexadecimal digests. Require equality with the corresponding fields of each raw contract. Compare the entire environment entry unchanged. Only the other two digests can vary. A broader key exemption would also permit path substitutions. Do not normalize aliases or case.
2. Keep actual file validation at authenticated compiler admission with adapter path rules. Compatibility operates on bound bundles. Retain the exact predecessor and successor digests in the reuse record and require the trusted host to authenticate the revision, changed content and unchanged consumer obligations. Structural validity alone cannot authorize a semantic change. A key rename without binding checks would leave stale or inconsistent inputs ambiguous.
3. Preserve existing check attribution, output and frozen test checks. Exercise public compatibility with real separately compiled snapshots and a scoped resolver. Record pending verification and refusal cases offline. The test author freezes regression inputs before production edits.

## Risks / Trade-offs

- Artificial plans can hide serialization drift → generate positive cases through the compiler and isolate each deliberate negative mutation.
- An apparently valid profile can weaken policy → retain independent attribution and reject altered consumer obligations or stale approval.
- A stale host snapshot can outlive authorization → retain current admission and restart checks. Recheck live authority separately in the parent task.

## Migration Plan

No stored record changes. If regression checks fail, keep reuse blocked and isolate the correction for review. Preserve previous evidence and charges.
