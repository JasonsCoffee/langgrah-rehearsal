# Brainstorm

## Outcome and acceptance criteria

Unblock M10 task 4.6 planning for a changed producer with a read-only consumer. Follow docs/production-contracts.md, docs/boundary-contract.md and docs/production-rehearsal.md. An approved presentation or coding profile update must remain eligible for fresh verification. Unrelated differences must stop planning.

## Current evidence and constraints

The parent verification record documents three failures with the same pair of compiled plans. Changing either reference digest or both raised "Unattributed successor difference". Holding both constant passed structural comparison only. Compiler emits presentation_ref and coding_profile_ref. The downstream comparison in production_successors._producer_change lists unsuffixed names. test_reverse_shape_independent_of_ceiling mutates the task and scenario but leaves references unchanged.

## Alternatives and trade-offs

Restoring stale hashes would misrepresent the approved inputs. Accepting every reference would allow environment drift. Match exactly the two compiler fields and retain proof of the authorized content.

## Decisions and assumptions

The owner requested a corrective proposal and preservation of prior work and charges. Assume current compiler output is authoritative and no alternate serialization is needed. Keep the consumer read-only.

## Open questions

None for planning. Live authority and final votes remain separate.
