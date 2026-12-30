# Tasks

## 1. Pin controls and freeze independent tests

- [x] 1.1 Record HEAD, index, changed-file hashes, lockfiles and existing worktree boundaries in openspec/changes/rehearse-end-to-end-production/verification.md. Confirm the M09 base and unchanged prior edits with git status and hash comparisons.
- [x] 1.2 Map docs/requirements-traceability.md to docs/framework-capabilities.md and docs/engineering-requirements.md in docs/production-rehearsal.md. Identify every ID's method, scenario, task, tests and evidence source. Check 12 decisions, 69 capabilities and 41 criteria.
- [x] 1.3 Independently pin tests/fixtures/production_rehearsal/protocol.json against tests/fixtures/framework_compatibility/manifest.json and tests/fixtures/worker_context/repair.json. Verify matching settings, case outcomes, expected holds and allowed treatment differences before measuring.
- [x] 1.4 Author tests/test_rehearsal_matrix.py and tests/test_rehearsal_costs.py for coverage, mixed methods, drift, skipped gates, failed costs, unknown usage and zero acceptance. Run uv run pytest -q tests/test_rehearsal_matrix.py tests/test_rehearsal_costs.py and record behavioral RED against incomplete or falsely cheap reports.
- [x] 1.5 Author tests/test_rehearsal_journey.py for a valid joined journey, restart, ambiguous effects, stale revision, mismatched payload, denied actions, archive reopening and report acceptance. Run uv run pytest -q tests/test_rehearsal_journey.py and observe unsafe joins fail expectations without network or Unity.
- [x] 1.6 Record meaningful failures and freeze hashes for all tracked and untracked tests, fixtures and helpers under tests/ in openspec/changes/rehearse-end-to-end-production/verification.md. Verify hashes independently before assigning implementation. Return test defects to planning.

## 2. Assess coverage and matched consumption

- [x] 2.1 Implement source and evidence checks in src/unity_coder/core/rehearsal.py. Run uv run pytest -q tests/test_rehearsal_matrix.py to GREEN including inverse links, dependency cycles, authorized exclusions and unavailable proof.
- [x] 2.2 Add paired quality checks and ledger reconciliation to src/unity_coder/core/rehearsal.py. Run uv run pytest -q tests/test_rehearsal_costs.py tests/test_ledger_reporting.py to GREEN with every J2 field and no mixed units.
- [x] 2.3 Add isolated comparison and report commands in scripts/production_rehearsal.py. Document commands and redaction in docs/production-rehearsal.md. Exercise the documented fixture commands and confirm a changed pin blocks comparison.
- [x] 2.4 Run unchanged scripts/framework_compatibility.py externally against clean d7a76f59ff0a8a84d456b3339efc1c82d923c9fd with fresh private output. Verify imported source, all five reference results and offline execution in openspec/changes/rehearse-end-to-end-production/verification.md.
- [x] 2.5 Run scripts/production_rehearsal.py against an independently pinned candidate and compare all five pairs. Run uv run pytest -q tests/test_context_efficiency.py and record three separate repair pairs, exact outputs, lower input and output, no leakage, renewals or routine AI calls in openspec/changes/rehearse-end-to-end-production/verification.md.

## 3. Connect review and delivery

- [x] 3.1 Bind source, task, graph review and playable decisions through src/unity_coder/delegated_apply.py and src/unity_coder/openspec_verify.py using existing host authority. Run uv run pytest -q tests/test_rehearsal_journey.py -k review and confirm stale, simulated and mismatched votes cannot pass.
- [x] 3.2 Check reviewed payload continuity through src/unity_coder/delivery_planning.py and consume archive and transfer receipts in scripts/production_rehearsal.py. Run uv run pytest -q tests/test_rehearsal_journey.py tests/test_delivery_verify.py tests/test_playable_archive.py to GREEN including fresh-process recovery.
- [x] 3.3 Document restart, revision, decision scopes and read-only reopening in docs/production-rehearsal.md. Exercise the offline walkthrough, verify no dispatch or real transfer and check I1–I3 for any durable changes.
- [x] 3.4 Refactor only owned implementation paths after GREEN. Run uv run pytest -q tests/test_rehearsal_matrix.py tests/test_rehearsal_costs.py tests/test_rehearsal_journey.py and verify frozen hashes. Repeat 2.5 against the final measured candidate if inputs changed.

## 4. Rehearse one authorized live feature

- [x] 4.1 Record current owner authorization in openspec/changes/rehearse-end-to-end-production/verification.md for the isolated brief, assets, tools, registered host, providers, budgets, protected final review, safe checkpoint, review methods, capture and performance limits. Verify admission before live work and report unavailable prerequisites as blocked.
- [x] 4.2 Follow docs/production-rehearsal.md to import the original brief, resolve scope, authorize creative direction and compile the target OpenSpec tasks and runtime contracts. Verify traceability, independent target RED, frozen tests, ownership and baseline decisions before delegated Apply.
- [x] 4.3 Exercise src/unity_coder/delegated_apply.py through the configured target. Interrupt after settled progress and restart from disk. Verify real provider receipts, retained work, unchanged charges, valid authority and no duplicate dispatch.
- [x] 4.4 Use docs/production-rehearsal.md to capture the first playable via Unity CLI and the Windows player. Show the owner the exact build and record a real revision request, retained history and affected invalidations.
- [x] 4.5 Produce the successor through delegated repair. Record real tool receipts, build identity, behavior, restart, localized media comparisons, animation and performance windows in openspec/changes/rehearse-end-to-end-production/verification.md. Require all frozen limits and independent final Judge review on the exact successor.
- [x] 4.6 Obtain separate owner behavior and visual decisions under docs/production-rehearsal.md. Verify both gate records and the exact accepted completion through target OpenSpec Verify before any sync.
- [x] 4.7 Follow docs/controlled-delivery.md for separately authorized target sync and archive. Check preview equality, strict target validation and recovery of sources, checks, decisions and Verify after the active path disappears.
- [x] 4.8 Under separate transfer authorization use src/unity_coder/controlled_delivery.py for the isolated local feature ref. Reopen in a fresh process and check the destination, witness, single receipt, unchanged unrelated refs and denied merge, push and release.

## 5. Integrate and assess M10

- [x] 5.1 Review compliance against openspec/changes/rehearse-end-to-end-production/specs/production-rehearsal/spec.md, then review code quality and boundaries. Record findings and verified resolutions in openspec/changes/rehearse-end-to-end-production/verification.md. Recheck affected evidence after any change.
- [x] 5.2 Record fresh pnpm install --frozen-lockfile, uv sync --frozen, offline uv run pytest -q and uv run langgraph dev --allow-blocking in openspec/changes/rehearse-end-to-end-production/verification.md. Observe unity_coder compiled and listed. Confirm frozen inputs, prior worktree preservation and pnpm exec openspec validate rehearse-end-to-end-production --strict.
- [x] 5.3 Regenerate the assessment with scripts/production_rehearsal.py. Independently reopen evidence for every ID, recheck J1–J4 quality parity, failures, reservations, variation and limits, and publish the redacted report digest in openspec/changes/rehearse-end-to-end-production/verification.md. Keep mandatory gaps open.
- [x] 5.4 Present the exact assessment and record explicit owner acceptance in openspec/changes/rehearse-end-to-end-production/verification.md. Check the digest still matches and distinguish the M10 decision from feature approval and release authority.

## Workflow follow-up

- Run framework OpenSpec Verify separately, then sync and archive this framework change when authorized. Check strict validation and archived evidence.
