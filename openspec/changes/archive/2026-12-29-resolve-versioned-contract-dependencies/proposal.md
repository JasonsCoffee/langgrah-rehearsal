# Proposal

## Why

M10 task 4.6 stopped after acceptance because four valid specifications share one path. Verify needs the exact bytes associated with each contract to establish an unbroken history.

## What Changes

- Preserve each published contract and its referenced spec, environment, coding profile and presentation in a private immutable snapshot.
- Let a trusted operator import existing originals only after validating every version and predecessor against the enrolled chain.
- Resolve dependencies by version and digest throughout controlled reconciliation, Verify, archival, historical inspection and transfer checks. Reject changed or incomplete records before effects.
- Prove four-cycle recovery offline, including repeated names, shared bytes and hostile replacements. Preserve compatible legacy records and require current authority for operations.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `production-contracts` — capture immutable version-specific publication inputs and support verified historical import.
- `controlled-delivery` — verify and preserve every cycle’s dependencies as distinct evidence.

## Impact

Extends compiler publication, trusted host configuration, private evidence storage and controlled delivery under docs/boundary-contract.md, docs/production-contracts.md and docs/controlled-delivery.md. Runtime contracts, cycle limits, approval rules and portable paths stay unchanged. No new service or package is planned. Live recovery, additional model calls, sync, archive and transfer are outside this correction.
