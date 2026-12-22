# OpenSpec Verify for scope-worker-context

2026-12-22 · superpowers · codex/scope-worker-context · base b8c1bb0

| Dimension | Assessment |
| --- | --- |
| Completeness | 27/27 tracked tasks, 5/5 artifacts and all six added requirements present. |
| Correctness | Six implementations mapped and 13 scenarios reviewed against the scenario table in verification.md. One edge case below. |
| Coherence | Five design decisions reviewed. Adapter boundaries, private atomic storage, blocking gates, legacy receipts and existing ownership rules retained. One limitation in progressive selection. |

## Evidence

- Scoped projection and history use knowledge_index.py lines 47–119. Promotion and retention use knowledge_policy.py lines 13–65.
- Durable role recovery and disclosure use worker_handoff.py lines 48–137.
- Selection and dispatch use worker_context.py lines 70–139, coding_workers.py lines 109–165 and local_executor.py lines 440–625.
- Reconstruction and batch preflight use compact_edits.py lines 9–44, execution_host.py lines 52–80 and tdd.py lines 192–199.
- Request limits and usage use antigravity.py lines 114–199 and model_calls.py lines 69–190. The paired workload uses test_context_efficiency.py and worker_context_probe.py.

All paths above are relative to src/unity_coder/core or tests. The existing scenario table identifies individual tests. All seven frozen hashes matched. The 25-file implementation and test snapshot matched the prior 1020-pass run. Strict change validation passed. Repeated the eight-file integrated command in verification.md with output capture disabled. All 68 tests passed. Three matched offline pairs reproduced 3713/1751 versus 580/80 lexical tokens, identical results and zero scoped sibling markers. No live billing or production deployment assessed.

## Warning about mandatory whole-source pins

In worker_context.py lines 89–120, a mandatory full-text pin on the repair target prevents both signature and method selection. Component selection requires a parent, and a parent created without that pin fails the binding check. Reproduced with the frozen fixture, a valid target hash, approved scope and 40000 input allowance. The request stops before dispatch. This preserves confidentiality but can block a legitimate repair. Separate required read context from the editable span in a corrective change. Freeze a test for an explicitly authorized whole target with method-only edits, including over-budget and revoked controls.

No critical issues, one warning, no skipped checks. Ready for archive with the limitation recorded. M04 remains open for publish-production-artifacts.
