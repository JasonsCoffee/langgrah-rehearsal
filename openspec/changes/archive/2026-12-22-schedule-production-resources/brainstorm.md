# Brainstorm

## Outcome and acceptance criteria

M06 begins with schedule-production-resources. Prove that two independent workers can overlap, one exclusive verifier serializes its checks, and integration waits for both passing inputs. Show what happens when a tool disappears, a session is occupied or headroom falls. Preserve user work and spend no model calls deciding what can run.

Governing references are docs/implementation-roadmap.md (M06), docs/framework-capabilities.md (EXE-001, TOL-001/002, RES-005), docs/engineering-requirements.md (A2 and linked checks), and Q6, Q9 and Q11 in docs/superpowers/specs/2026-12-21-rehearsal-next-generation-design.md.

## Current evidence and constraints

The clean 7769817 baseline passed 41 focused tests. production_graph.py calculates frontiers and a critical path. contract_compiler.py dispatches a sequential offline rehearsal. local_executor.py already runs worker groups in a thread pool. resume.Resources.ready checks memory, disk and idle status for recovery. These local decisions alone cannot arbitrate simultaneous claims from separate runs. delegated_apply.py already checks planning identity and authority. Keep these gates.

## Alternatives and trade-offs

- A single global queue is easy to inspect but makes unrelated workers wait for exclusive tools.
- Independent per-run counters permit two hosts to consume the same last slot.
- Choose deterministic graph selection with short atomic reservations shared by contenders. It adds reconciliation work but makes resource conflicts explicit and keeps independent work eligible.

## Decisions and assumptions

The user requested an isolated M06 proposal from the published M05 handoff. The proposed split gives this change the resource decisions and production integration. The next change, unify-production-controls, owns shared command handling and the full cross-interface acceptance rehearsal. Tool probes, quotas and timing use synthetic inputs for offline acceptance. No new live or spending authority is assumed.

## Open questions

None that change this scope. Capacity values and interactive limits are host policy and frozen fixture inputs.
