# Tasks

## 1. Establish the documentation checks

- [x] 1.1 Read docs/post-m10-readiness-audit.md M11.2. Record `git rev-parse HEAD`, `git status --short -uall` and a private preservation inventory covering existing worktrees and the five original guide files. Verify the baseline and W1 archives are present.
- [x] 1.2 In openspec/changes/refresh-framework-handoff/verification.md define seven README navigation checks for setup, identity, Apply routes, hosts, costs, demonstrations and recovery. Define expected source, destination and safe action for each. Inventory existing inbound links and headings.
- [x] 1.3 Run the checklist against README.md, AGENTS.md, HANDOFF.md, QUICKSTART.md and docs/README.md before editing. Record actual RED examples including the stale latest-workflow claim and any missing navigation. Freeze the checklist and original file hashes privately. No executable behavior or test changes are planned.

## 2. Refresh the five guides

- [x] 2.1 Revise HANDOFF.md status and next steps. Check the M01 reference, M10 study limits, audit handoff, local M11.1 baseline and W1 resolution against docs/post-m10-readiness-audit.md and the relevant archived verification reports. Mark M11.3 and M12 pending.
- [x] 2.2 Align AGENTS.md with HANDOFF.md and QUICKSTART.md. Review `git diff -- AGENTS.md` for preserved standing instructions, external worktree isolation, delegated target limits, agent authority and all existing non-negotiables.
- [x] 2.3 Update QUICKSTART.md setup and routing. Cross-check .python-version, pyproject.toml, uv.lock, package.json and pnpm-lock.yaml. Distinguish minimum versions, tested versions and exact pins. Verify documented flags using `uv run --frozen --offline python -m unity_coder.delegated_apply --help` and `uv run --frozen --offline python -m unity_coder.cli --help`, including relevant subcommand help.
- [x] 2.4 Check QUICKSTART.md host selection, spending, optional demonstrations and recovery against docs/delegated-apply.md, docs/decisions.md, docs/production-rehearsal.md and docs/release-baseline.md. Confirm both target schemas stop before coding when routing or the trusted host is missing. Do not configure a real target or dispatch a provider.
- [x] 2.5 Update docs/README.md reading order and status. Confirm links resolve to the authoritative design, requirements, traceability matrix, roadmap, audit, control, evidence and recovery documents. Preserve historical links and established anchors.
- [x] 2.6 Update README.md last using the verified destinations. Repeat the frozen navigation checks from README.md, resolve all seven topics and confirm the previous RED examples are corrected.

## 3. Validate the handoff

- [x] 3.1 Review all five guides against docs/post-m10-readiness-audit.md M11.2 and the proposal. Record scope compliance and any corrections in openspec/changes/refresh-framework-handoff/verification.md. Confirm no qualification, host availability or release claim exceeds its evidence.
- [x] 3.2 Review documentation quality after scope review. Check relative links, exact path case, fragments, incoming anchors, portability, command contexts and terminology across README.md, AGENTS.md, HANDOFF.md, QUICKSTART.md and docs/README.md. Record the actual checks and fix broken routes.
- [x] 3.3 Have a second operator start at README.md and independently locate all seven entry points. Record their destinations, interpretations, misses and retest results against the reviewed hashes in openspec/changes/refresh-framework-handoff/verification.md. Keep this task pending until all seven pass.
- [x] 3.4 Run `pnpm exec openspec validate refresh-framework-handoff --strict`, `pnpm exec openspec validate --all --strict` and `git diff --check`. Inspect untracked files and compare preservation fingerprints. Record final commands, outcomes, checklist evidence, review findings and unmet limits in openspec/changes/refresh-framework-handoff/verification.md. Confirm only the five guides and this change differ.

## Workflow follow-up

- Request separate Verify and archive after Apply. There is no capability delta to sync. Qualification remains a separate change.
