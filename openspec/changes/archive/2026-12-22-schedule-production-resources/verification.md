# Apply evidence — schedule-production-resources

M06 first change on codex/schedule-production-resources at 7769817ebc90d220718c5ca54d55423661abced5. Offline evidence only. The other 17 worktrees matched their original HEAD, index and pending file inventories. M06 retained its HEAD, index and original planning artifacts except for task progress and this report.

## Test boundary

- Before implementation the four new modules initially failed collection (exit 2). Deferring new API imports allowed all tests to collect. The intended RED run then failed 33 cases on missing scheduling APIs (exit 1).
- Freeze includes all 165 tracked and nonignored untracked files under tests/ returned by `git ls-files --cached --others --exclude-standard -z tests`. Sort paths and hash the UTF-8 concatenation of lowercase file SHA-256, two spaces, path and LF for each. Original SHA-256 `f3c52bfd86277feeb5d450da7a86b1e77081a2ccec4d3e2c915ed5155bfa3212`.
- Integration initially passed two denial tests but failed both successful paths after human review was reached (exit 1). The synthetic collector held requests, while full_suite_verified belongs to results. The owner authorized correcting only tests/test_scheduled_execution.py. The test retains three verifications, checks the full-suite request and checks its matching result. The result now provides the candidate revision as well. No production API or acceptance requirement changed for this correction.
- Only that test changed from `cf668d7f3acf097c7849c99c73211c3f86e43093d927dfaa26c3bcc6b863f784` to `afeb535b03d47a8aec712850c34b00cc34086ef1ebd030db2bc42bb60d9364d2`. All other 164 hashes matched. Authorized refreeze SHA-256 `167272fcce6b41e9cd994be2985ae28e1a807411acb522f53cd3b5524dc56fe0` matched after all checks.

## Commands

All final commands exited 0. The graph check records the probe exit after controlled shutdown.

| Command | Result |
| --- | --- |
| `uv run pytest -q tests/test_resume_resources.py tests/test_production_planning.py tests/test_executor_graph.py tests/test_delegated_apply.py --tb=short` | 41 baseline passes |
| `uv run pytest -q tests/test_tool_sessions.py --tb=short` | 12 passed |
| `uv run pytest -q tests/test_production_scheduling.py --tb=short` | 6 passed |
| `uv run pytest -q tests/test_resource_admission.py --tb=short` | 11 passed |
| `uv run pytest -q tests/test_scheduled_execution.py --tb=short` | Initial exit 1 described above, both schemas subsequently passed in combined runs |
| `uv run pytest -q tests/test_scheduled_execution.py tests/test_delegated_apply.py tests/test_resume_resources.py` | 25 passed after refreeze |
| `uv run pytest -q tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short` | 33 passed after refreeze |
| `uv run pytest -q tests/test_production_scheduling.py tests/test_resource_admission.py tests/test_tool_sessions.py tests/test_scheduled_execution.py --tb=short tests/test_delegated_apply.py tests/test_resume_resources.py tests/test_executor_graph.py tests/test_production_planning.py` | 74 passed after review fixes |
| `uv sync --frozen` | 93 packages checked offline |
| `uv run pytest -q` | 1,151 passed in 962.98 seconds with no warnings |
| `uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral>` | PYTHONUTF8=1, POST /assistants/search returned 200 and unity_coder. Only the owned server tree was stopped. Listener closure confirmed |
| `pnpm exec openspec validate schedule-production-resources --strict` and `git diff --check` | Both passed |

## Inline specification review

| Scenario | Offline evidence |
| --- | --- |
| Optional and incompatible tools | test_discovery_is_operation_scoped distinguishes missing tool, old version, unsupported command, mode, permission and stale evidence. Independent work stays ready. |
| Capability changes while waiting | Removing the verify command between reservation and check stopped both replay runs before use. |
| Independent branches and integration | Two disposable compiled plans produced identical traces. With A, D, E and F pinned, B and C held two slots concurrently at a barrier, each verification held one slot exclusively, and G entered only after both passes. Both delegated schemas also exercised real isolated Git workers. |
| Failed or stale input | test_integrator_requires_exact_passes held I while C remained eligible and invalidated old input evidence on candidate change. |
| Limited slots and ambiguity | Reversing the input order still selected B, held A for capacity and exposed C's owner decision. No scheduling model calls. |
| Simultaneous heavy operations | Import and render each need 5 memory units. Supply 10 less 2 reserved permits one. Synthetic response took 1 tick within the 2-tick limit. Render resumed after recovery. |
| Capacity drops mid-run | Memory 6 delayed verification, 10 allowed resume. Quota and authority loss prevented dispatch. A task requiring no provider quota remained eligible in the corrected replay. |
| Competing hosts and interruption | Two contenders for the last slot produced one claim. Restart retained quota, denied unconfirmed reuse and rejected stale release after replacement. |
| Occupied project | Human, shared and unknown sessions denied conflicting access. User bytes and identity stayed unchanged. |
| Cancellation and timeout | Project contention denied a second verifier. Changed process identity prevented lifecycle permission. Confirmed exit released the claim and uncertain timeout retained it. |
| Invalid delegated entry | Both schemas rejected absent host, stale revision and altered policy with no worker invocation or target change. |
| Authorized reconnect | Read-only status preserved the pending operation. Removing the scheduler blocked reconnect. Restoring it resumed v1-step2-red and reached awaiting_human_review with three matching session records and no residual claims. |

## Inline code quality review

A supplementary replay exposed unrelated work waiting when quota dropped below existing commitments. Check headroom only for positive demand on each resource, retaining all existing claims. Repeated traces then admitted the local tool while protecting pending quota. Pending scheduling waits now require a scheduler on reconnect. Successful session admission records include operation, project, session and candidate. Review confirmed short file guards, host probes outside storage locks, exact claim nonces, conservative interruption handling and unchanged legacy offline host entry. No additional dependency.

## Acceptance limits

EXE-001, RES-005, TOL-001, TOL-002 and A2 meet this change's offline scope. A1 covers both delegated entries. A3 and J2 scheduling evidence includes two green and two refactor callbacks, three verifier requests and zero actual provider calls or ledger tokens in the reconnect probe. A4 covers scoped deferral and retained human review. F6 and H2 cover owned recovery, contention and replay. H3 covers pinned dependencies, regression tests and graph discovery.

Host callbacks supply trusted tool, quota, session and capacity observations. Timing is simulated. No live provider, Editor, hardware responsiveness, billing or release claim is made. Full cross-interface acceptance, DEV-001 through DEV-003 and M06 closure remain pending unify-production-controls.
