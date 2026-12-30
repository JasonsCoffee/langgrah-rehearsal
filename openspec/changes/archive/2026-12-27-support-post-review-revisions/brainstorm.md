# Brainstorm

## Outcome and acceptance criteria

M10 rehearsal task 4.6 needs a reviewed candidate to support a new owner request. A clean successor should advance one version, change one producer and verify its unchanged consumer. Preserve every charge, independently review the new result and collect separate human decisions. Governed by HANDOFF.md, docs/boundary-contract.md, docs/loop-control.md and docs/production-rehearsal.md.

## Current evidence and constraints

The parent verification record for draft 56f5b901 documents three independent reproductions. Compiler.compile calls load_contract with its default of three. production_successors._local_change requires the read-only unit to have no dependencies. On a disposable ledger copy, execution_ledger._terms refused a predecessor whose final request settled because final_converted was true. The original scope accepted behavior and requested a requirement change. No complete acceptance exists.

## Alternatives and trade-offs

Resetting the run would lose attribution. Globally raising limits would weaken unrelated runs. Rewriting the consumer would spend scarce calls and risk visual drift. Choose explicit successor authority, fresh consumer checks after integration and a separate settlement proof. These require more evidence but leave ordinary flows intact.

## Decisions and assumptions

The owner authorized a localization-only successor, three more Judge calls and planning this correction. Treat a fourth cycle, a particular ledger transition and any future dispatch as separate runtime decisions. Assume one producer and one consumer with a stable interface. The real target stays private.

## Open questions

No planning blocker. Live authorization and evidence validation remain prerequisites for later execution.
