# Brainstorm

## Outcome and acceptance criteria

Resolve W1 in openspec/changes/archive/2026-12-21-resume-authorized-work/verify.md for HANDOFF.md phase 5 and docs/implementation-roadmap.md M03. An interrupted worker may leave a stop only through its recorded decision. An inconsistent checkpoint must wait without service entry or durable changes. Two fresh reconnects after legitimate retirement cuts must converge with an uninterrupted control. Apply docs/runtime-resilience.md, docs/engineering-requirements.md F1 and H2 and docs/framework-capabilities.md EXE-002, EXE-004 and EXE-005.

## Current evidence and constraints

The archived offline probes changed only the stage of an ended checkpoint under a valid lease. The operational fixture ran prepare again. The pending human review fixture entered repair without a decision. Neither demonstrated approval or paid work. In src/unity_coder/core/resume.py, _resumed accepts a plausible successor and inspect_checkpoint checks retire_result only when present. The worker and cli.py normally request decisions only at ended. In executor.py, advance archives a result, removes the active copy and clears the marker before dispatch. A legitimate restart can therefore lack the marker too.

## Alternatives and trade-offs

Checking only the stage admits both failures. Always requiring the marker strands valid interrupted runs. Validate the decision and the exact retirement phase against durable evidence before allowing effects. Refuse ambiguous state without rewriting it.

## Decisions and assumptions

The user requested a corrective proposal and preservation of pending edits. Assume offline private fixtures, the existing trusted host and the current contract cycle. No change to spending or acceptance authority is proposed.

## Open questions

None for planning. Historical transitions without sufficient proof require owner review.
