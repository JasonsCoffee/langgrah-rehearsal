# Design

## Context

Store.execute journals each confirmed removal. Store.reconcile checks the pending plan, owner and remaining files before committing a receipt. The archived Verify probe replaced storage operations, leaving restart behavior untested.

## Goals / Non-Goals

**Goals** — Observe both durable outcomes through newly constructed hosts and independent on-disk evidence. Detect duplicate accounting even when total disk usage appears correct.

**Non-Goals** — Changing cleanup permissions, receipt shape, adapters, execution contracts, graph semantics or production code. No data migration or live cleanup.

## Decisions

1. Use a new offline module and fresh tmp_path per case. Reuse the existing host helper and adapter path rules. Create two distinct synthetic scratch files through Store.scratch. Interrupt only the second selected unlink before it acts, restoring the function immediately. Derive removal order from observed calls. Real guards, persistence and verification stay enabled. A fabricated catalog could conceal a journaling defect.
2. Reopen on the same binding. Confirm the pending hold and verify a denied reconciliation leaves catalog bytes and survivors unchanged. With explicit reconciliation authority, check the original plan, interrupted status, exact first removal and byte count, failure history and skipped survivor. Reopen again and inspect the persisted single receipt and cleared pending state. Authorized replay must return the same receipt with unchanged file and catalog hashes. A replay check on the original object alone could miss lost writes.
3. In an independent interrupted fixture, move the survivor to a separate location inside the disposable test directory. This simulates unexplained loss while retaining the bytes. Reconciliation must stop. Reopen and confirm the pending record, no completed receipt or additional byte credit and blocked replay. Verify the displaced bytes remain intact.
4. Test ownership ends at the new freeze. Compare the existing tests with the archived manifest before adding the new module. Preserve that manifest unchanged. Keep change evidence under the new OpenSpec directory. If a regression fails, report its observed effect and return to planning before changing production behavior.

## Risks / Trade-offs

- Broad fault injection could affect unrelated files → restrict interception to the two private fixture paths and restore it before reconciliation.
- Reading catalog internals can couple tests to storage → assert only the existing versioned accounting and pending fields needed to prove durability alongside public calls.
- A correct implementation may pass immediately → document the missing baseline coverage and genuine first result. Do not introduce an artificial failure.
