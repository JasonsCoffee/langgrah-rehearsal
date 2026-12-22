# M03 authorized recovery verification

## Baseline

git worktree list --porcelain, git rev-parse HEAD, git ls-files -s -z and git status --porcelain -z -uall captured 15 HEADs, index hashes and SHA-256 of pending files in private session storage. M03 on codex/reconcile-execution-ledger retains 127afdf6934f40d5b81981029e439fa24fda2357 plus the two pending archived changes. All seven test pins and 16-path SHA-256 manifest 85d3879f88b24d507b183ed135beac2c4ce482b6e2330151a773abfd1dcf3c6d match the archived binding verification. Preserve this composite for isolated rollback and reconcile any later effects before use.

uv sync --frozen exited 0. The initial test command included a stray prose argument and collected nothing. Corrected uv run pytest -q tests/test_executor_operational_resume.py tests/test_production_effect_recovery.py tests/test_production_terminal_recovery.py tests/test_ledger_binding.py tests/test_progress.py --tb=short exited 0 with 27 passed in 43.13s. Offline uv, credentials scrubbed, unique short sibling --basetemp via PYTEST_ADDOPTS. Control settings and independent counts pinned in tests/fixtures/resume/control.json.

## RED and freeze

uv run pytest -q tests/test_resume_worker.py tests/test_resume_effects.py tests/test_resume_resources.py tests/test_resume_authority.py tests/test_resume_repairs.py tests/test_provider_routing.py tests/test_resume_compatibility.py tests/test_resume_milestone.py --tb=short exited 1 twice. Initial 45 failed, two passed. After adding operational proof, resource and human repair cases, 48 failed and two passed in 28.07s. An empty status read created a progress guard and directories. New coordinator, route and recovery interfaces were absent. Retry history and the ledger control already passed. The following ten inputs are frozen before production edits.
- tests/test_resume_worker.py DF4F6770E13A60467841230060C39A2DE0B481FD031A490F0CA50C14996B4DBF
- tests/test_resume_effects.py 4ADD7F72CCEE84F0C13672AA713E51EB82B3BC4E77D3AD5E19EBEE21903C2C10
- tests/test_resume_resources.py D92EC2B426877712690D688A24FC3D7FBF6F46D2CCE6B4AE1DEA8AC1DBC1DE17
- tests/test_resume_authority.py A058C9F585E96855596810C88970E19F9976C08678234B8A8925904B421D5B15
- tests/test_resume_repairs.py 03652B4DBB8FA5B20725DE9AA2414963D9F1702E9D13DD1B7D7BBA1DBC41440F
- tests/test_provider_routing.py 4540BEA620B2A4D5C0515AB2F7C85D7E17CC74588150E9F03460F955378E1E5B
- tests/test_resume_compatibility.py 3F97434757B33A7281D398D96C208350C2BF1E141BC0566F0E74933D2E7CF32B
- tests/test_resume_milestone.py 362BD187FA1E3F934098D18378BDFDDED0D34B8FAF6F5A422F3528E0E3567FDE
- tests/resume_worker.py FC569905D7700F59EED19BF9A4E60C1DC5CCBA689D4DE683EF1CA5826F67F0BC
- tests/fixtures/resume/control.json 3603D9467320977367765799BB665A5206DD37796A9D9F1401755BD8C74BA1F1

## Implementation checks

Python 3.12.16 with the same offline settings. Each row is `uv run pytest -q <files> --tb=short`. All exited 0 except the intermediate 2.1 checks noted below.

| Task | Files | Result |
| --- | --- | --- |
| 2.1 | tests/test_progress.py tests/test_production_observation_cancel.py tests/test_resume_worker.py | 11 passed, 4 worker cases still red before 2.2 |
| 2.2 | tests/test_resume_worker.py tests/test_executor_operational_resume.py | 7 passed |
| 2.3 | tests/test_resume_effects.py tests/test_production_effect_recovery.py tests/test_production_terminal_recovery.py tests/test_effect_reconciliation_lock.py | 15 passed |
| 2.4 | tests/test_resume_compatibility.py tests/test_framework_compatibility.py | 12 passed |
| 3.1 | tests/test_resume_resources.py tests/test_workspaces.py tests/test_workspace_bytes.py | 20 passed twice including after host integration |
| 3.2 | tests/test_resume_authority.py tests/test_ledger_binding.py tests/test_ledger_settlement.py tests/test_authority_dispatch.py | 31 passed |
| 3.3 | tests/test_provider_routing.py tests/test_backend_composition.py tests/test_model_calls.py | 23 passed |
| 3.4 | tests/test_resume_repairs.py tests/test_repair_dispatch.py tests/test_repair_convergence.py tests/test_repair_reviews.py | 27 passed |
| 3.6 | tests/test_resume_milestone.py tests/test_ledger_grants.py tests/test_ledger_admission.py tests/test_ledger_reporting.py tests/test_cycle_transition.py tests/test_token_recovery.py | 39 passed |

Repeated the exact 1.10 RED command after integration and again after review edits. Both exited 0 with 50 passed (73.24s, 77.51s). No frozen inputs changed. Task 3.5 examples use synthetic bindings and quotas from the 3.2 and 3.3 groups.

## Scenario review in specification order

Test names below identify functions under tests. Parameterized cases include all variants unless narrowed.

| Scenario | Test IDs | Evidence and excluded effects |
| --- | --- | --- |
| Crash after patch application | test_crash_after_commit_recognizes_apply_and_does_not_recode, test_restart[git] | Recognized applied commit, no second integration or coding. |
| Crash while Unity is still running | test_live_effect_finishes_before_reconciliation_can_inspect, test_verifier_resource_queue | Offline lock and busy/foreign/crashed session doubles. No concurrent verification or session termination. |
| Two reconnects at an effect boundary | test_restart, test_changed_verifier_evidence, test_crash_before_service_receipt_reuses_verification | Completed effects reused. Corrupt evidence stopped before review. |
| Rival or stale worker | test_independent_worker_and_rival, test_missing_host_and_steering | Rival exit 12, revocation stopped red, cancellation made no service call. |
| Review or terminal interruption | test_restart[review], test_restart[terminal], test_completion_commit_recovers_through_production_executor, test_rejected_review_is_not_repeated_after_receipt_crash | No repeated decision or completion commit. Pending stayed pending. |
| Disconnect and inspect | test_observation_never_publishes, test_independent_worker_and_rival | Empty store stayed empty, stale snapshot stayed byte-identical, child advanced from red. |
| Missing host or incomplete evidence | test_missing_host_and_steering, test_operational_stop_needs_bound_proof | Host or owner waits. Changed proof made zero calls. Matching proof permitted one step. |
| Missing managed checkout | test_restore_private_copy | Verified tree at a separate short location, reused twice. Saved checkout retained. Wrong tree and missing clean proof denied. |
| Conflicting checkout | test_foreign_work_stays_intact | Foreign repository, detached branch, untracked file and traversal stopped. Status unchanged and user content retained. |
| Verifier unavailable | test_deferred_heavy_stage, test_verifier_resource_queue | Memory, storage and exclusive session gates. Deferred red checkpoint resumed after capacity returned, no failed unit. |
| Known local effect | test_restart[receipt], test_hold_and_non_dispatch | One receipt reused. Known unused reservation released to zero. |
| Unknown paid result | test_restart[reserved], test_restart[sent], test_hold_and_non_dispatch, test_late_receipt | Full exposure held without fallback. Duplicate settlement charged once. Historical W1 pins retained. |
| Distinct replacement | test_replacement_is_explicit_and_single_use, test_protected_replacement | Accepted prior, changed input, same ID, denied or reused grant and insufficient capacity refused. One approved fresh operation. |
| Mixed findings | test_responsibility, test_disclosure_stays_bounded, test_interrupted_human_repair | Author before freeze, Architect after freeze or missing ownership, code and synthetic asset owners, operations and independent Judge. Denied unrelated or unexplained scope. Restart kept one failure. |
| Repeated identical failure | test_retained_repair_after_restart, test_stall_and_regression_bounds | Escalated at second identical observation, no restart reset. Existing rollback and recheck rules retained. |
| Standard work and escalation | test_preference_and_escalation, test_recheck_at_send | Tool first, then standard, reason required for higher rank. Same-model Judge refused. |
| Unavailable subscription | test_ineligible, test_preference_and_escalation, test_recheck_at_send | Approved alternative before binding only. Missing quota or source, overage, credits, local AI and route drift refused. Quota drop released unsent reservation. |

### H2 control and interrupted runs

Independent private directories per case. Child exits 23 at each selected cut, then two fresh processes. Verified each completed probe ref against its original planned commit, verification candidate against the same ID and untouched fixture HEAD against its base. Commit timestamps and private roots vary. Compare exact Git trees, independent exclusive file contents, stage operation IDs, actual usage and outcome. SHA-256 of compact JSON below was identical for control and the seven completed restart cases in each run. An initial read before the repeat control was written was discarded and both sets were measured after exit.

```json
[["v1-step1-prepare","v1-step2-red","v1-step3-code","v1-step4-verify","v1-step5-refactor","v1-step6-final_verify","v1-step7-review"],["code","final_verify","git","prepare","red","refactor","review","send","verifier","verify"],"8abe7f2d9555c1f8fabf1d58d5389cfb949f3707",[5,1],"awaiting_human_review"]
```

Digest `69e807ad58752e936f0c6c474b050e80ed6de91ff68fdd99a92b0e02e324bb30`.
The synthetic Git probe is a separate commit with an unchanged tree. Production effect tests cover real edits. Planning, receipt, Git, verification, before-refactor, review and terminal cuts converged. Reserved and sent cuts remained at prepare/red with zero and one send markers respectively, no Git or verifier effect, and 20 input plus 5 output held **per isolated run**. No actual provider traffic.

### Ledger snapshots and approvals

Control fixture v1 uses run1, clock 10, subscription double, no overage, 500000 input, 100000 output and 10 calls. A completed control charges 5/1 to U1-state, Coder, request, attempt 1 with one protected review call. Separate replacement fixture starts at 5/2 rejected and ends at 10/4 over two calls. Protected denial stays at 5/2. The unknown case retains 20/10 until duplicate owner settlement produces 5/2 once. A future standing replacement is arithmetic only.

| Separate allocation fixture | Ceiling | Current input | Actual | Active | Unknown | Remaining | Protected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Before grants | 500000 | 300000 | 0 | 0 | 0 | 300000 | 0 |
| Two replayed grants and revision, before late receipt | 500000 | 500000 | 180000 | 40000 | 50000 | 230000 | 30000 |
| After duplicated late receipt | 500000 | 500000 | 190000 | 40000 | 0 | 270000 | 30000 |

test_late_receipt_across_window and test_balance show 46 percent ledger capacity, provider quota unavailable, spendable 200000. Forecast 150000/220000/250000 gives gaps 0/20000/50000. Simulated window 200000 leaves 80000 after holds and protection with Coder ceiling 50000. No production renewal. test_breakdown attributes rejected, retry and replacement to feature/one, rev, A, Coder, green, attempts 1–3. One synthetic accepted feature costs 30 input, 12 output and three calls. Separate supplied quota is 72 percent. Missing cache, timing, intervention and quality measures remain unavailable. No inference of actual subscription spend or savings.

## Inline compliance and implementation review

The prior M03 ledger and binding verification remain inputs. Rechecked the single active run lease, checkpoint sequence, executor guard, effect ownership and evidence digest. The host still attests liveness, candidate, session identity and access. No lease reclamation from elapsed time alone. Progress reads no longer acquire a writer guard or republish the snapshot. Review checks compare receipts across the read. Existing adapter case policy and generated exemptions remain intact. Missing managed state needs a proven clean tree and original branch registration. No forced checkout or session termination.

The review identified a fresh-ID race and a callback error path after reservation. The model receipt guard now rejects an occupied replacement identity. Admission and send recheck the same identity and authorization. A callback exception before transport denies the send and reconciles zero. The private claim guard ends before authorization rechecks and transport. No effect is inferred from an incomplete claim. Existing ledger dispatch rechecks capacity under its own guard. Route decisions are pinned before reservation and preserve a destination digest. The trusted host must supply non-sensitive reasons and provenance. Rechecked cancellation and lease immediately before stage advance, operational proof after retry authorization, and compatibility before retiring a reviewed result. All 50 frozen cases passed after these edits.

Additional offline probes via `uv run python -` in separate private temporary directories exited 0.

- Using the unchanged test_delegated_apply fixtures, Superpowers schema and injected local host, dispatch with resume=True waited on the missing checkpoint with zero effects. After one prepare step, two dispatches reached and retained pending human review. A synthetic authenticated acceptance followed by two dispatches returned pass twice. Exactly four worker calls, three verification requests and an untouched planning checkbox. This checks the host entry point without installing a live plugin.
- Using test_resume_authority.shared and test_provider_routing.route, made the owner check unavailable after reserving a replacement. Result not_sent, one original send only, totals 5/2. Both private audits showed 1028/32 forecast and provider quota 80 with no credential.

### Scope judgment

- EXE-002/005 and F1/F6/H2 have offline evidence for bounded host continuation, lease exclusion, unchanged observation, owned reconstruction and deferral. A trusted launcher and resource callbacks are necessary. No persistent scheduler or real session control was tested.
- EXE-003 has per-unit and interrupted repair evidence with the existing M02 regression suite. Asset responsibility uses a synthetic owner. No production asset editor was invoked.
- EXE-004 and F2/F3 retain D-31, W1 and protected final review. Separate owner reconciliation is mandatory. No standing replacement approval.
- RES-001/004 and F4/F5 reuse test_one_winner, test_each_limit_and_identity, test_shared_final_protection_and_transfers, test_extensions, test_renewal_only_in_simulation and the late receipt cases. Production recovery renews nothing. Successor allocation remains a policy simulation under the existing D-33 restriction.
- RES-002 uses an explicit host subscription decision and D-32 consent where hard caps are unavailable. It depends on trustworthy quota observations. RES-006 covers J2 attribution here. J1/J3/J4 matched savings and quality comparisons remain later work.
- I1–I3 reuse test_history_and_authority, test_invalid_inputs_are_read_only and test_migration_and_native_receipt_reuse alongside test_compatibility and test_stale_approval_and_corrupt_records. New evidence is additive. No conversion of existing originals was needed. Readable history grants no current authority.

## Candidate and final gates

Candidate is the uncommitted M03 composite on the baseline HEAD above. The SHA-256 manifest for 39 pending docs, src and tests paths is `8a031b57df694545e050de5d573664f70393cca0c97d1bb2b714b50741c0c234`. Reproduce with sorted unique paths from `git ls-files --modified --others --exclude-standard -- src tests docs`, hashing the UTF-8 concatenation of lowercase SHA-256 of file bytes, two spaces, relative Git path and LF per row. OpenSpec records are excluded so progress updates do not change the candidate. The 16-path baseline manifest above is the rollback reference. Quiesce owned processes and inspect an isolated copy of that composite, retaining later decisions, receipts, charges and holds.

- H1/H3 offline setup and regression passed. `uv sync --frozen` exited 0, 93 packages checked. `uv run pytest -q` exited 0, 910 passed in 962.97s including 50 new cases. One existing PytestCollectionWarning for TestResult imported by tests/test_human_review.py. No provider credentials, paid calls, Unity or game work.
- `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` listed unity_coder at HTTP 200 on POST /assistants/search. Probe exited 0 after stopping its server process tree and confirming the listener closed.
- `pnpm exec openspec validate resume-authorized-work --strict` and `git diff --check` exited 0. All seven previous and ten new frozen pins match. All 15 HEADs and logical indexes match, other worktrees unchanged. Reversing only this Apply's edits in memory recovered the exact earlier hashes of both overlapping documentation files, model_calls.py and the original task checklist. Other pre-existing pending files match directly.
- No outstanding offline Apply blocker. No human product approval, live provider or production tool proof is claimed. H3 live evidence remains separate. OpenSpec Verify, capability sync and archive are subsequent decisions.
