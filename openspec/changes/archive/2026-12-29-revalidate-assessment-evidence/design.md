# Design

## Context

The operator in scripts/production_rehearsal.py builds a report from one coverage pass. Its recheck function protects successor lineage and ledger state. A later digest of the assembled report cannot detect withdrawal of a referenced file. The archived successor tests deliberately replace coverage to isolate that other boundary.

## Goals / Non-Goals

Apply the same matrix checks to single-run and successor reports. Preserve existing call signatures, the exact decision digest, archived evidence, ledger reconciliation and the independent human gate. Exclude new stores, subscriptions, runtime contract changes, retention changes and automatic recovery. OpenSpec planning stays separate from runtime state.

## Decisions

1. Capture the original record identity before invoking readers. Use canonical digests of the complete record map and per-row values, including locator, policy, inputs, method, candidate and evidence digest. Validate a detached snapshot. Compare live input identities before and after each pass to catch in-place mutations. Status equality alone misses a substituted passing record.
2. Keep trust in the operator's existing authorized readers. Reuse coverage from src/unity_coder/core/rehearsal.py with the same approved inventory and candidate. Resolve actual evidence again and recheck every claimed exemption, including its current authorization. Never satisfy a fresh check from a cached verdict. Preserve dependency ordering, method checks, existing blocked reports and successor refresh. Match fresh outcomes to the original report before offering it and after a positive decision. Avoid extra passes for an already ineligible report.
3. Keep the original digest immutable across the decision. Invoke the authenticated callback at most once. Recheck after a positive vote on both paths, including the final report digest. A refusal stays final for this attempt. On drift, withhold acceptance using a blocking failure with safe row IDs, dependent IDs and reason. Never attach an old decision to a recomputed report. The host retains any historical vote. Do not expose raw locators or exception text.
4. Keep storage and permissions outside core. Use the existing adapter path rules without normalizing names. Verification remains blocking. No changes to ownership, contract_version, defect attribution or generated files. Freeze the new offline test before production edits. Exercise real coverage through assess with synthetic local records, separate from the frozen lineage tests.

## Risks / Trade-offs

- Additional reads increase latency. Bound them to one fresh pass per decision boundary without retries or generation.
- Sequential readers cannot guarantee an atomic snapshot across stores. Require the host to supply consistent reads or signal uncertainty. Document the observation windows and block on detected changes or unavailable authority.
- A successful vote could outlive its evidence. Preserve the original audit record and require a new assessment before readiness.

## Migration Plan

No persisted format change. Validate with synthetic withdrawal, substitution, exclusion and stable controls, then repeat affected offline measurements on the new source pin. Keep the parent review open until verified. If the guard fails, suspend acceptance and retain evidence for investigation.
