# Brainstorm

## Outcome and acceptance criteria

Apply the Q10 retention tiers to production outputs before M09. Prove with Pip that the operator can account for space, recover accepted work without its scratch directory, and authorize a bounded cleanup without losing history. Follow docs/implementation-roadmap.md M04 and M08, docs/framework-capabilities.md KNW-006, docs/engineering-requirements.md F6, G4 and I1–I3, and the approved Q10 decision.

## Current evidence and constraints

M04 implemented reclaim in src/unity_coder/core/knowledge_policy.py. tests/test_worker_knowledge.py exercises synthetic records. A source search found no production caller. The Pip runner writes into private study and successor directories. Acceptance, calibration, execution and build evidence span directories. The accepted r4 candidate deb52751, replacement 79ea7d67 and handoff 81f5d8c1 still match their recorded digests. The corrected audit checks nested calibration pins and original host paths. Moving only r4 would strand its dependencies. There is no observed loss to repair.

## Alternatives and trade-offs

Directory age and names cannot prove ownership. Keeping every private directory preserves history but makes storage growth unpredictable. Choose a production catalog and verified retention packages driven by existing manifests, with an explicit cleanup preview and narrow execution authority. This costs additional storage during promotion and recovery.

## Decisions and assumptions

The owner requested planning in M08 using Pip as the real fixture. Assume a host-configured local retention root outside working trees, scratch and import paths. No automatic expiry, paid storage, source relocation or permission to delete real Pip data follows. Use read-only original evidence and a private copy for rehearsal. Decisions stay attached to exact revisions.

## Open questions

None affecting planning. The storage location is supplied at execution time. Remote replication, quotas, a gallery and retention periods need separate decisions.
