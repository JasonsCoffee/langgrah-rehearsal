# Apply verification — unify-production-controls

M06, branch codex/schedule-production-resources, base 7769817ebc90d220718c5ca54d55423661abced5 plus the pending scheduling work. This is Apply evidence. Formal OpenSpec Verify, sync, archive and publication remain separate.

## Human review

**The owner accepted the DEV-003 demonstration on 2026-12-22.** Acceptance covers the synthetic milestone interaction, including contract inspection, routine execution, the scoped question and reconnection. It grants no authority to expand the sample scope, spend funds, deliver or release.

The synthetic queue reorder milestone excluded online sync, reused approved icons and targeted the isolated game worktree. Contract inspection returned three units, including U1-state and U2-system with shared verification risk. Estimated input was 1,000–3,000 tokens. Ordinary steps proceeded without repeated prompts. A proposed second queue layout raised one question with options to keep one layout or revise scope at an estimated two calls. All 12 synthetic calls remained available. The display decision ID was `50698b4eeb081c7ccacd05efcfdec4b3e11b916a673790647e5c3eec94abb5e2`.

In a separate disposable replay U2-system remained held for scope review. The independent U1-state grant and scheduler admitted a synthetic queue-order check and its evidence recorded [1, 2]. This was a deterministic check, with no gameplay change or live provider request. Clearing the in-memory question and requesting the plan through CLI recovered the same question from the private record. This exercise does not authorize the proposed expansion or downstream actions.

## Test freeze and commands

The freeze covered 171 tracked and nonignored test and fixture files from `git ls-files --cached --others --exclude-standard -z tests`. Sort paths, concatenate lowercase file SHA-256, two spaces, repository-relative path and LF for each, then hash the UTF-8 manifest. SHA-256 `7d170657f116960b48328591b83d9c22adf3469bcf70c120462978c590985d63` matched after final verification. Before freeze the fixture was corrected to protect final review capacity before the first reservation. No frozen tests were edited.

| Command | Exit and result |
| --- | --- |
| `uv run pytest -q tests/test_scheduled_execution.py tests/test_authority_steering.py tests/test_progress.py tests/test_ledger_reporting.py tests/test_delegated_apply.py` | 0, 31 baseline passes |
| `uv run pytest -q tests/test_control_onboarding.py tests/test_control_observation.py tests/test_production_controls.py tests/test_control_interfaces.py --tb=short` | 1 before implementation, 17 expected failures on missing control module or CLI operation. 0 after implementation, 17 passes |
| `uv run pytest -q tests/test_control_onboarding.py --tb=short` | 0, 7 passed |
| `uv run pytest -q tests/test_control_observation.py --tb=short` | 0, 3 passed |
| `uv run pytest -q tests/test_production_controls.py tests/test_authority_steering.py --tb=short` | 0, 7 passed |
| `uv run pytest -q tests/test_control_interfaces.py tests/test_delegated_apply.py --tb=short` | 0, 18 passed |
| `uv run pytest -q tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short` | 0, 33 passed |
| `uv sync --frozen` | 0, 93 packages checked offline |
| `uv run pytest -q` | 0, 1,168 passed in 1,019.32 seconds |
| `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` | Probe exit 0, PYTHONUTF8=1, POST /assistants/search returned HTTP 200 with unity_coder. Closed the owned server tree and verified listener shutdown |
| `uv run --frozen python -m unity_coder.cli control --help` | 0, public controls listed |
| `pnpm exec openspec validate unify-production-controls --strict` and `git diff --check` | Both 0 |

## Inline specification review

| Scenarios | Evidence |
| --- | --- |
| Both configured schemas and invalid delegation | test_discover and test_preflight_no_fallback checked protected output, selected root, routing, host, pins, missing optional tool and private fields. Scheduling regressions exercised entry denials in both schemas. |
| Client switching and stale or repeated effects | test_handoff used separate spawned CLI and Architect clients over a synthetic authenticated host bridge. test_exact_scope_replay_and_reconciliation refused conflicting reuse and preserved outstanding usage. |
| Observe under lease and explain unavailable evidence | test_reads_leave_worker_and_files_unchanged compared files, lease and callbacks. test_missing_or_inconsistent_usage and test_stale_heartbeat_is_not_completion exercised safe stops. |
| Reconnect after production | Both directions yielded identical status at review. See paired traces below. |
| Ordinary plan and material increase | test_single_scope_decision and the owner demonstration show contract inspection and a stable scoped decision. The owner accepted this demonstration. |
| Pause, resume, scope and cancellation | Pausing U1 held dependent U2. Resume required reconciliation. Reservation (40, 10) became actual (30, 8) only on settlement. Scope and cancellation resisted ordinary resume. Run cancellation denied start. |
| Candidate-specific acceptance | test_wrong_actor_identity_or_effect refused mismatched identity and downstream verbs. Existing production authority, review and delivery tests remain in the full suite. No control creates a shipping grant. |

### Paired traces

Each isolated feature used run1 and its own exact candidate. Both reached v1-step2-red under memory pressure. A whole-run pause and reconciled resume preceded human review. The instrumented replay recorded these candidate revisions.

| Schema | Start and pause | Candidate at review |
| --- | --- | --- |
| spec-driven | Architect then CLI | ec1ee4194f468e447a919e3a7c09c1bd61035bfa |
| superpowers | CLI then Architect | 6a2d6304d770a3258680fa7dccc7939ee832ea62 |

Both traces were dispatch, pause, resume, dispatch. Allowed callbacks were one test review, two green workers, two refactor workers and one final review. Three verification requests, zero routine model calls, zero manual shell interventions during the run and zero remaining claims. All workers were offline doubles with zero actual provider tokens. Provider quota, real cost and live latency were unavailable. Each client pair agreed on its own candidate and next action. Different disposable Git repositories produced distinct revisions.

## Inline code quality review

The first supplementary replay lost the question when host memory was cleared. Persisting the validated question privately before steering and reading it against a matching held unit fixed the replay. The affected controls suite and full suite passed afterward. Observation compares two independent projections, checks ledger integrity and does not acquire worker ownership. Guarded command intents precede effects and guards are released before worker invocation. Ambiguous receipts require host reconciliation. Current credentials, display authorization, provider readiness and authenticated steering remain the installed host's responsibility. A host without controls fails closed. The original CLI and delegated operations remain available. No new dependency or core stack import.

## M06 boundary

EXE-001, RES-005, TOL-001 and TOL-002 retain the scheduling evidence. A2 reran worker overlap, verifier exclusion, capacity and session protection. DEV-001 and DEV-002 meet offline checks. A1, A3 and A4 have shared-interface evidence. DEV-003 passed human review. All seven M06 capabilities and A1–A4 meet the planned offline and human review criteria. Formal closure awaits OpenSpec Verify, sync and archive.

F1 reconnect and interruption, G3 pinned setup, H3 offline discovery and J2 synthetic accounting are supporting checks. No new two-checkout publication claim, live tool or provider verification, or visual workspace acceptance. All 17 other worktrees retained their HEAD, index and pending files. Existing M06 scheduling artifacts and code stayed intact.
