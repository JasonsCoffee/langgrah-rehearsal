# Brainstorm

## Outcome and acceptance criteria

M11.1 follows the approved post-M10 audit. A maintainer must be able to identify the exact framework handoff, account for every checkout and explain which evidence still belongs to which source. A changed byte, omitted input, substituted parent, private payload or divergent branch must block a positive result. Worktree contents and history must survive success and failure.

## Current evidence and constraints

- The clean starting commit bc44c7a adds only docs/post-m10-readiness-audit.md over 334460f. HANDOFF.md still highlights the M01 reference. Use docs/README.md, docs/post-m10-readiness-audit.md F1–F2, docs/production-rehearsal.md and docs/storage-compatibility.md for the distinct evidence boundaries.
- scripts/production_rehearsal.py includes HEAD and working bytes in source_pin. The audit reproduced 51b19321 with the original parent and 312379ed with the committed identity over the same 396 paths. Neither identifies the complete proposed distribution.
- scripts/framework_baseline.py can preserve source layers and restore a copy. Its tests cover contamination and stale ownership. Applying its capture operation to every checkout would copy pending content unnecessarily.
- Branch tips and worktree counts are observations that can change. The primary checkout and earlier worktrees contain pending work.

## Alternatives and trade-offs

A tag alone omits the measured checkout state. Copying all checkouts into a release would include unrelated user work. Choose a read-only inventory plus a separate comparison against pinned Git objects and historical evidence. This requires explicit ownership and current observations but keeps pending bytes private.

## Decisions and assumptions

The owner approved the audit, M11–M12 scope and bc44c7a starting point. Proposed implementation choices are a maintainer tool outside runtime, an external private manifest and a portable summary. Preserve every checkout in place. No approval to move refs, qualify a candidate or carry an acceptance forward is implied.

## Open questions

No planning blocker. Exact remote observations and any missing checkout owner declarations are Apply inputs. Report unresolved ownership instead of inferring permission from Git authorship.
