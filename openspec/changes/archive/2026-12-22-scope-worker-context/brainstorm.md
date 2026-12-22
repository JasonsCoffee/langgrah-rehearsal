# Brainstorm

## Outcome and acceptance criteria

M04 starts with a repair that a replacement specialist can perform using only approved, relevant material. Under docs/implementation-roadmap.md, docs/engineering-requirements.md D2, D3 and J3, the matched repair must send less input and output, leak no unrelated marker, produce identical bytes and pass the same gates. Rebuild after index loss and restart without conversation history.

## Current evidence and constraints

A clean worktree from b8c1bb0b78f715b48a7ae2851c9725b9d0eee612 passed 30 targeted offline tests. In src/unity_coder/core, prompt_context.py verifies required text hashes. ModelCodingWorkers.code in coding_workers.py includes the supplied files and requests complete replacements. LocalExecutionServices in local_executor.py validates worker patches through TDD. M02 controls disclosure and M03 controls request identity and accounting. None of these checks establishes which excerpt is sufficient for a local repair.

## Alternatives and trade-offs

Sending complete files simplifies reconstruction but exposes unrelated content and increases repeated output. Truncation can hide mandatory constraints. Use deterministic, revision-bound selection and validated byte edits. A local SQLite projection costs rebuild time but permits exact lookup after session loss and leaves decisions in authoritative records. Automatic model summaries add cost and can distort evidence.

## Decisions and assumptions

The user selected an isolated M04 proposal with existing work preserved. Follow approved Q5, Q10 and Q11. Assume this first change owns scoped knowledge, exchanges, role handoff and request sizing. The second change owns verified publication and selective invalidation. No live requests, production cleanup or implementation authorized here.

## Open questions

None affecting this planning boundary. Thresholds come from approved configuration or measured fixtures.
