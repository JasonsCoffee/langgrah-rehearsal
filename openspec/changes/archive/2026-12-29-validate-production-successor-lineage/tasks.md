# Tasks

## 1. Reproduce and freeze

- [x] 1.1 Record the initial HEAD, index, tracked and untracked hashes and the parent task 5.1 failure from openspec/changes/rehearse-end-to-end-production/verification.md in openspec/changes/validate-production-successor-lineage/verification.md. Confirm the parent stays at 23/27 and retain prior changes.
- [x] 1.2 Author tests/test_successor_lineage.py with a synthetic restart, two consecutive owner revisions, several retired sources and one delivered tip. Cover the legacy path, false parents, extra links, gaps, cycles, foreign projects, changed snapshots, wrong versions and altered restart evidence. Assert the exact completion or specific refusal.
- [x] 1.3 Author tests/test_successor_assessment.py exercising scripts/production_rehearsal.py reopen and assess in fresh processes with local evidence. Cover denied reads, forged or missing receipts, stale approvals, changed destination, accounting omissions, duplicate charges, unresolved holds and drift before decision. Assert unchanged source records and no dispatch or transfer.
- [x] 1.4 Run uv run pytest -q tests/test_successor_lineage.py tests/test_successor_assessment.py tests/test_rehearsal_journey.py offline. Record RED for the valid cross-run case at the existing restart guard and confirm single-run behavior. Resolve setup errors before freezing.
- [x] 1.5 Record SHA-256 hashes of both new suites, all existing tests/test_rehearsal_*.py and tests/fixtures/production_rehearsal/protocol.json in openspec/changes/validate-production-successor-lineage/verification.md. Freeze these inputs before implementation. Return fixture or contract defects to planning.

## 2. Validate the path

- [x] 2.1 Implement bounded transition validation in src/unity_coder/core/rehearsal.py per design.md decisions 1 and 4. Run uv run pytest -q tests/test_successor_lineage.py tests/test_rehearsal_journey.py and require GREEN for both paths and all rejection cases.
- [x] 2.2 Connect trusted evidence resolution in scripts/production_rehearsal.py to archived proof, authorization, immutable snapshots, revision records and ledger reports per decisions 2–4. Recheck on assessment and before decision. Run uv run pytest -q tests/test_successor_assessment.py tests/test_rehearsal_costs.py and confirm correct attribution and no new effects.
- [x] 2.3 Document required read rights, inputs, failure diagnostics and single-run compatibility in docs/production-rehearsal.md. Check operator guidance against scripts/production_rehearsal.py and confirm uv run python scripts/production_rehearsal.py pin returns a digest.
- [x] 2.3a Add tests/test_successor_feature_binding.py for distinct verified task and ledger names, missing or conflicting bindings, wrong contract, stale trace and unchanged single-run behavior. Run uv run pytest -q tests/test_successor_feature_binding.py and record the intended RED before freezing the new file alongside existing hashes in verification.md.
- [x] 2.3b Implement the approved trace binding in src/unity_coder/core/rehearsal.py and scripts/production_rehearsal.py. Document the reader in docs/production-rehearsal.md. Repeat 2.3a to GREEN and confirm the original frozen inputs remain unchanged.
- [x] 2.4 Refactor only within src/unity_coder/core/rehearsal.py and scripts/production_rehearsal.py if needed. Repeat task 1.4 and confirm GREEN with unchanged frozen hashes.

## 3. Review and verify

- [x] 3.1 Review each scenario in openspec/changes/validate-production-successor-lineage/specs/production-successor-lineage/spec.md for compliance, then review quality, trust boundaries and portability. Record findings and verified dispositions in openspec/changes/validate-production-successor-lineage/verification.md.
- [x] 3.2 Under current inspection rights only, check the parent task 5.1 history through scripts/production_rehearsal.py against independent checkpoint records and both successor links. Require the exact verified completion and unchanged ledger, refs and receipt. Record missing rights or evidence as a blocker. Never substitute a copied observation or replay production.
- [x] 3.3 Run offline uv run pytest -q with a fresh short private --basetemp, uv run langgraph dev --allow-blocking and pnpm exec openspec validate validate-production-successor-lineage --strict. Record fresh results, unity_coder discovery, frozen hashes, preserved unrelated changes and remaining limits in openspec/changes/validate-production-successor-lineage/verification.md.

## Workflow follow-up

- Verify, sync and archive this corrective change separately when authorized. Resume the parent at 5.1 and regenerate affected measurements before any milestone decision.
