# Design

## Context

The approved M11.2 audit row calls for one coherent handoff across five files. The checkout at bc44c7a also contains uncommitted baseline tooling, two archived M11.1 changes and their synchronized spec. The current package metadata, Git HEAD and accepted study identify different things.

## Goals / Non-Goals

**Goals**

Make each answer discoverable from README.md, supported by a named source and usable without prior conversation. Preserve established navigation and all standing rules.

**Non-Goals**

Do not install hosts, implement new commands, create a release tag, change remote defaults, run paid or live demonstrations, alter acceptance authority or reissue a baseline. Leave game-specific content in the target Harness.

## Decisions

### Give each guide one primary responsibility

| Guide | Content it owns | Cross-check |
|---|---|---|
| README.md | Short orientation and direct routes for the seven navigation topics | Every destination exists in the selected checkout |
| AGENTS.md | Framework rules, worktree isolation, authority and the distinction between framework and managed target instructions | Preserve every non-negotiable and the controlled target boundary |
| HANDOFF.md | Current status, evidence, limitations, blockers and next steps | Link historical claims to the exact archived verification sections |
| QUICKSTART.md | Executable setup and inspection steps, host requirements, cost and recovery decisions | Compare commands to actual module help, lockfiles and supported flags |
| docs/README.md | Design and operations index with reading order | Preserve existing links and add missing guides and evidence paths |

Use short summaries linking to these primary locations. Copying detailed instructions into each file would create competing versions. Preserve inbound anchors, especially Status, Configure the target project, Framework milestone worktrees and Offline setup. Keep links portable and respect path case.

### Describe evidence by scope

Retain the M01 compatibility reference and the December 15 workflow as dated history. Distinguish original M10 measurement on the a24b993 parent, M10 commit 334460f, approved audit bc44c7a and the working tree shown by Git at Apply time. Cite the archived rehearse-end-to-end-production, establish-release-baseline and identify-baseline-blockers verification reports. Explain that W1 improved diagnostic attribution, that the baseline was point-in-time, and that a fresh checkout of the audit commit alone lacks M11.1 additions. Do not infer support from branch names, package version or total test counts. Mark M11.3 qualification and M12 onboarding as pending.

### Separate setup, execution and recovery

Document Git, Python 3.12, uv, Node and pnpm pins from tracked metadata. Distinguish a locked install from a cache-only replay. Use the actual module commands in src/unity_coder/cli.py and src/unity_coder/delegated_apply.py. Keep ordinary framework OpenSpec work separate from target work in a selected Harness. For both spec-driven and superpowers, require target configuration, effective routing and a single authorized installed host before coding. Stop on missing or conflicting bindings. A framework install alone does not register an Apply host.

Link docs/delegated-apply.md, docs/backend-consolidation.md, docs/production-rehearsal.md and docs/release-baseline.md. Distinguish subscription limits, actual usage, unknown quota, unresolved reservations and a separately authorized retry. Preserve independent review, human decisions and separate delivery authority. Explain which demonstrations need private host composition, credentials, external tools, a dedicated Unity checkout or owner approval. Use read-only discovery during the documentation review.

### Validate the reader experience

Before editing, record a seven-row checklist and current evidence in the change verification report. Give a second operator only the README starting point and questions covering setup, identity, Apply routing, hosts, costs, demonstrations and recovery. Ask for the destination and the action or stop condition in each case. Record answers against the reviewed file versions. A link checker alone cannot prove comprehension. A self-review cannot substitute for this check. Correct misses and repeat affected questions.

## Risks / Trade-offs

- Stale claims after a new commit → distinguish immutable evidence from local state and show how to inspect HEAD and pending files.
- Broken incoming anchors → retain headings or provide compatible destinations and check existing references.
- Commands with side effects → verify syntax using help and existing offline evidence. Label operations needing authorization.
- Unavailable second operator → report the pending gate accurately and retain completed checks.

## Migration Plan

Review the five guides together in the existing isolated M11 branch. Record original hashes and preserve the starting content privately. If a correction must be withdrawn, reverse only the reviewed documentation edits after checking for intervening work. No runtime, schema, storage or test migration is involved.
