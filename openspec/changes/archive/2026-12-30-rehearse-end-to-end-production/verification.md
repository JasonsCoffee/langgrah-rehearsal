# M10 Apply log

## Preservation

git status -sb and git rev-parse HEAD (exit 0), codex/rehearse-end-to-end-production at a24b9937db4e4bc7a541727f673dc7cf7f6b52ab. Only six untracked planning inputs in this worktree. Compared HEAD, SHA-256 of git ls-files -s -z, porcelain status and file bytes across all 21 earlier worktrees with proposal snapshot. No differences. Keep all external edits isolated.

```
index df7149f5c03c5eeef50ae03d049fd0026cb7b905199a1dadadd76c26380e3149
uv.lock 715D2D29949361CCDBD8641379FC996602E665149E54EAA249E858A8F6CB58AD
pnpm-lock.yaml E96D6303E71A63BE922F39DAB5908ED2C093700E2A78D2C2369C87B47E9F4F20
.openspec.yaml 13c465e1cbd7d604034f38c8720744eede4bc76cc36ee4faa2b99ee5fecddff0
brainstorm.md b05573e9cfac4d2be871b3f94e5404190fc73aee3fa2e82008c4ca5a794c1b5c
design.md 7487718afbbe6946eda881c0a71b257f9b931d1a431770cfb6ce55ab87d3af23
proposal.md 18a3451b66cb9bcd3776c068a18c8b1e370311c4c965f6b3ed2327a6875c35a6
spec.md 7ee1697da31e667b4617e833db470623da9af65935a19364b4a574086626d275
tasks.md 464cc3155f43442fc8a0e6abf39ff7cde590e213ecedb80a834ef32119011070
```

## Independent test phase

Inline test-author phase before implementation. No external reviewer. The Windows default temporary directory stalled in tempfile.mkdtemp during configuration. Stopped the two affected test processes. Use a fresh short private sibling for each <temp>.

- uv run pytest -q --basetemp <temp> tests/test_rehearsal_matrix.py tests/test_rehearsal_costs.py --tb=short (exit 1). Eight failures. A real ledger reported zero cost per accepted feature with 50,000 input held as unknown. Seven missing API cases are scaffolding failures.
- uv run pytest -q --basetemp <temp> tests/test_rehearsal_journey.py --tb=short (exit 1). Four failures. Real code-only delivery preview did not require visuals. Three missing API cases.
- Frozen set includes conftest.py and every tracked and nonignored untracked test, helper and fixture from git ls-files --cached --others --exclude-standard -z tests conftest.py. Sorted JSON path to raw SHA-256, indent 2, no final newline. Private m10-frozen.json contains 214 entries, SHA-256 2aa4422819f364508a3b0da0b716e29f65edb3457213cc5c8529244fe4332fd1. New files below.

- tests/fixtures/production_rehearsal/protocol.json 306e2d12a0a2f337bdab4072d7a1851a2a393d566bdbbde349e84c7f93c463ea
- tests/test_rehearsal_costs.py 139ef7b1868d6e677babb0d76352993a4ea012bc414ceb1275559663025895af
- tests/test_rehearsal_journey.py 8203d31c17719b2fdc7dff46b9b992c67aef2ab6ad24a1a6c5064c9d20cfc5c3
- tests/test_rehearsal_matrix.py 31eaeae215e56cac67f3c1fd34afb8826dd8d06c4c1f17cc3ad4cb5b9793a136


## Offline measurements

All pytest commands use uv run pytest -q --basetemp <temp> and exit 0 unless specified.

- tests/test_rehearsal_matrix.py passed 5. tests/test_rehearsal_costs.py tests/test_ledger_reporting.py passed 5.
- uv run python -B scripts/production_rehearsal.py pin returned d8cb6ef5b5051cebef986c886caea81832bf43b2f629489d54367442efa06549. compare --pin changed exited 1 before measurement. compare --pin <pin> --reference <clean-d7a76f5-checkout> --output <fresh-private-directory> exited 0. Canonical report digest 616800570e1365c7d9a8581a94c93cca15bcdfe4a1f914c6ff8ec22604e9c6f0. Original external runner verified clean d7a76f59ff0a8a84d456b3339efc1c82d923c9fd source b508e5436008bb3d63af8e327bb7a7c57b5ba578 and runtime origin. No provider receipts.
- One pair each, no variance estimate. Both sides identical simulated input/output bytes. Clean 66/6, repair 148/13 including retry, oversized blocked before dispatch, interruption held 1090/32, visual revision 161/22. Same fake settings and gates, no live efficiency claim.
- Three offline lexical pairs, range zero. Broad 3713/1751, scoped 580/80. Same result 1dc8a28ee9591f0566decd2b68a9b4152f13316b4efb2bae7cfade112b885c80, scoped sibling marker absent, version 1 unchanged. Routine measurement uses no model calls.


## Review and delivery integration

- tests/test_context_efficiency.py passed 5. tests/test_rehearsal_journey.py -k review passed 2. tests/test_rehearsal_journey.py tests/test_delivery_verify.py tests/test_playable_archive.py passed 23. Offline walkthrough tests/test_rehearsal_journey.py tests/test_playable_archive.py passed 20.
- After refactoring, tests/test_rehearsal_matrix.py tests/test_rehearsal_costs.py tests/test_rehearsal_journey.py passed 12. All 214 frozen test inputs unchanged. Repeated both measurements at f5526de3d92e581a89f55fb44194e778a7941a08821dcc5233bc11ad7e12f1a7 (exit 0, report 14449e03014ecf6504ec600a3a3911df194e0292f9c0618e5dcebd4f215545cd). Identical results.
- Owner authorized preparing and testing an isolated synthetic host. No live authorization implied.


## Isolated host preflight

No installed provider or FRAMEWORK_APPLY_HOST in the fresh M10 environment. A private process-only distribution outside the framework exposes m10_synthetic through unity_coder.apply_hosts. No global installation or configuration changes. Private test_host.py frozen at 71141b96788ef5c148c3346bb9bed94d5b1b2f87f92bf28cd262ec79dec95ac5. Private m10_host.py 4fe269df8061e2cae20e219d9622bceb5b8abc7de88d559107c5a9859c030c64.

python -B -m pytest -q --basetemp <private-child> <host>/test_host.py --tb=short failed before registration (exit 1) and passed after (1 passed, exit 0). Real pinned CLI, disposable Git and graph with offline queue fixture only. Unbound session, foreign root and wrong change denied. Four synthetic worker operations, same pending review on repeat, no new operations or checked tasks, lease released. Live provider, project, eligibility, recovery and owner review still pending.


## Live preflight and current limits

Owner approved a private synthetic Pip successor, localized preview, confirmation, cancellation and restart with isolated repositories, Blender if needed, Unity CLI and project-local probes, targeted input, loopback inspection and Windows player. English and German at 960×600 and 1280×800. Warm up 60 frames, measure two windows of 180 frames, p95 limits 50 ms Editor and 33.3 ms player, retain negative controls. No transfer or publication.

Authorized 2 Gemini 4 Neon Medium coders and an independent read-only Codex Judge with 8 coder and 4 Judge calls, 50,000 maximum allocated output per coder call, 2,400,000 total input and 600,000 total output. Protect final review, interrupt between settled work and next admission, preserve charges and unknown reservations. No credit overages or fallback. D-32 dispatch accounting requires a distinct decision. No live generation dispatched at this checkpoint. Local quota reads only. Gemini initially unavailable, fresh read 100% five-hour and 95.03% weekly remaining. Codex 90% weekly remaining. Recheck on admission.

- Isolated 63-file source inventory SHA-256 488d884877513a4de80317faf9e2ac484dbbdfe79b8787e61fb0f8382de7b576. Register imported proposed brief 1ef8a2d168aa095dfa3e4eebd57693c15123e9a6f833ed3d6256c81ca1004d74 and starting reference 247d06b89be77f025ff662ecf7f7efa41090dfd6f83a24adc13fb14664d0ed95. New scope decisions remain separate.
- Integration probe on a standalone declaration. contract_compiler._project projects the production type prefix into the runtime signature. With behavior:class Caption the native adapter returns one interface violation despite no syntax defects. The same declaration passes with class Caption. Resolve before sending implementation tasks. Do not weaken typed graph checks.
- uv sync --frozen --offline and pnpm install --frozen-lockfile --offline exited 0. uv run langgraph dev --allow-blocking --no-reload --no-browser --port <available-port> observed HTTP 200 and unity_coder from POST /assistants/search, then stopped only that test process tree. pnpm exec openspec validate rehearse-end-to-end-production --strict and git diff --check exited 0. Provisional preflight only.


### Owner decisions and admission

D-32 consent recorded for subscription dispatch accounting with Gemini 4 Neon Medium and independent read-only Codex gpt-6.3-astra High under the limits above. Token caps are admission limits, actual overruns stop for reconciliation. Owner approved brief 1ef8a2d1 and starting reference 247d06b8, plus a tested private interface adapter. The register reopened with caption eligible. StageTokenBudgets.for_frozen_run admitted the two implementers, one test review and reserved final review at 50,000 per call. Provider selection accepted both quota observations without dispatch. Private grant SHA-256 51f2ec86caa9c0277a421f70250d88fde80a5cf921a108d4c076b9ff39efe12c. Actual sends require fresh observations and protected ledger capacity.

Private test_adapter.py frozen at 601313cd35f5f4bf3c1b63e992c522ebe32a2363ec9b7fda943cf20e0fc17d94. python -B -m pytest -q --basetemp <private-child> <host>/test_adapter.py --tb=short failed on a valid typed declaration before adaptation and passed after (exit 1 then 0). Negative controls include wrong type, asset role, mismatched name, struct and comment. No changes to framework adapters.


## Task 4.2 held at contract admission

- The private preview-greeting superpowers change passed pinned strict validation. Host discovery resolved open_execution. Starting scope selected caption under the authenticated owner decision. Private pip_adapter.py SHA-256 10407409e41c718e993779ea867a06e4ddd1f900232678e7c979e2178c6360b1. Draft bundle bad6a9013ce618c6546919931577653397dfb57ab1b1e4b7e7afa6c27a032ca4. No publish or execution grant.
- unity open <private-study> --editor-version 6000.7.0f1 --args "-batchmode -logFile <private-log>" --json opened the isolated Editor. Initial import preflight unavailable. After registration both modes ready. python -B <host>/red.py first returned an operational CLI failure after compile. Retried the same request after registration recovered. Compile passed. Both EditMode tests discovered and executed with assertion failures (missing formatter, empty subtitle instead of At rest). Private RED report caf4e5ad8762cdd995abdb0111ac9afa376ef7e7feb4f4d504bea3b7a27ab250, test cd19eae54c8ac856fe6a74691301c23d7d092dcaaf49a38959ca1b227c82d756. This is baseline evidence only.
- python -B <host>/probe_scope.py (exit 0, probe fd65d6b8fec00a7dfc3d991234e77ad41f2b86df87ad5b8e61cd2f6571820b74) exercised the compiled job graph and real authority on two disposable sentinel revisions. Only GreetingText eligible initially. PipPanel waits for a verified dependency. Exact path grant allowed the first base and refused the next. Reopening with a new grant failed policy integrity. Neither synthetic sentinel is live feature evidence. Owner requested a separate corrective proposal. No request sent, no reservations made. Retain 8 coder and 4 Judge calls. Independent plan review, publish, delegation and subsequent live obligations remain pending.
- Historical locator index 4e88255713e0795ba42e65b4df8ac25e907c5e9d764db938f28cdf06e55881c9 covers 122 rows including grouped references. No current pass inferred.


## Regression status at the admission hold

- uv run pytest -q --basetemp <fresh-short-directory> --tb=short returned 1 with 1,456 passed and one failure in 1,745.43 seconds. tests/test_control_interfaces.py::test_handoff[superpowers] expected paused and got blocked at line 17.
- The single case passed in isolation (22.80 seconds). A fresh run of tests/test_control_interfaces.py passed all three tests in 43.77 seconds. Cause unresolved. The full regression gate remains open. No frozen test or production change was made in response.
- authorize-verified-successor-writes is proposed separately. The live rehearsal remains paused at task 4.2 pending correction and revalidation.


## Task 4.2 revalidation after both authority corrections

- Recomputed the 372-file source pin independently from HEAD a24b993 and file bytes. It matches scripts/production_rehearsal.py pin at 377051eba46c522a01e96d535d6fa26fbca749a194015dfbbde5017a0cd2b7f0. All 218 frozen test inputs match the corrective freeze. The source treatment changed, so the earlier measurement alone is insufficient.
- Repeated compare against a clean private local checkout of d7a76f59ff0a8a84d456b3339efc1c82d923c9fd. Report 5c4fa48a10eb26e0e83ac55402d44d4bdd3e6755bc9b05fc24562d3caac02a88. Both sides matched on every simulated case. Clean passed (1 call, 66/6), repair passed (2 calls, 148/13), oversized blocked (0), interrupted held (1 call, 1090/32 held), visual passed (2 calls, 161/22). Each of three lexical pairs reproduced broad 3713/1751 and scoped 580/80, range zero, same result 1dc8a28e, version 1, no sibling marker in scoped output. These are offline measures only.
- uv run pytest -q tests/test_context_efficiency.py tests/test_no_op_refactors.py tests/test_successor_handoff.py with a fresh short basetemp passed 21 tests. The private registered host refused a temporary project outside the authorized host directory. Rerunning test_adapter.py and test_host.py inside that directory passed both tests. No boundary relaxation.
- Target strict validation passed. The compiler reproduced bundle bad6a9013ce618c6546919931577653397dfb57ab1b1e4b7e7afa6c27a032ca4 byte for byte. Contract c68e378ae2a3266762665b325c611f954333a3a8f3684c793ded8d639e0866cd maps caption via preview-greeting:1 to both implementers and GreetingTests. The original brief, v1 owner decision, baseline, adapter and seed inventory match. All 63 seed files verified. The working copy adds frozen test and implementation shells, the embedded verification package matching unity/ and its tooling dependencies in manifest and lock. Pinned 121 files plus the exported context and private module seed 3058f702d3b573cee695e8f2ca703335a4612e25 in manifest 3807c469ea89f4066bf25717c0528e19e7eb3188a564e5293c2f716382fbc8a5.
- Rechecked the existing Unity assertion failures against both test links, test bytes, contract, target bytes, environment, profile and presentation. No new Unity execution claimed. GreetingText owns only Runtime/GreetingText.cs. PipPanel depends on it and owns only Runtime/GreetingPanel.cs. The retained partial class supplies the documented fields. The test author owns Tests/GreetingTests.cs. Live locale transitions, persistence, layout, motion and timing remain mandatory.
- Host registered. Gemini policy reproduced. Subscription status only showed Gemini 100% short and 95.03% weekly, Codex 88% in the reported window with the requested High option available. Original grant 51f2ec86 retained. The original Judge policy reference could not be established from the saved digest alone. Independent review packet 3a3f17ef2592d0103199cd401ebac9c0b05030698fea8bcbc960792f830a9431 prepared locally. No live claims, reservations or dispatch at this checkpoint. Publication awaits independent review. Successor policy requires separate authenticated enrollment.


Offline admission control in a separate dryplan state accepted the four required evidence categories, rejected an extra byte and protected a 200,000 input / 50,000 output final Judge reservation. Eight synthetic coder reservations and three preliminary Judge reservations fit. A fourth preliminary review raised ReviewCapacity, then the final review fit (1,784,138 / 600,000 reserved in the dry fixture). No model transport or live ledger used.


## Task 4.2 independent plan review and authority enrollment

The owner authorized the exact successor scope and the replacement Judge binding under the existing limits. Private preflight and admission used the framework interpreter with python -B - and the process-local synthetic host. Offline negative controls rejected a missing issuer, another base revision, a test path, a sibling path, an unrelated path and one extra prompt byte. No model transport was used for those controls. Source pin 377051eb and manifest 3807c469 still matched.

- Preserved grant 51f2ec86. Enrolled greet1 v1 against c68e378a in private module dd8316a8 from 3058f702 on agent/greet1/cycle-1. Scope receipt 68e454522aab92f3c3b0d0602af373406f1eec102cfc85462496718bde16857a expires 2026-12-26 00:49:27 UTC. Two admissions per path including the original write. GreetingText may refactor its own path after Green. PipPanel may implement and refactor its path after verified GreetingText. No revision, transfer, merge, push or release authority.
- Replaced only the Judge binding with 74930e6260d64bb2c45e269790d9ad54b67bed3660d44ace6fbf5d41a1551a7e referencing grant.json. Read-only gpt-6.3-astra High, ChatGPT subscription, dispatch accounting. Quota observation 88% before dispatch. ModelCalls.generate for greet1-v1-plan-review returned normally, exit 0. Input packet 3a3f17ef, bundle bad6a901. Private native receipt a092feb6988f09056ec3a4ef85501a2f1326d06104f1d9c136192dfd3ce486aa.
- Fresh-process readback exited 0. Rechecked authenticated scope, both successor grants, source pins, model, request binding, native thread and turn linkage, usage and decision. Settled 12,037 input and 576 output including 365 reasoning tokens, zero cached input. No unknown holds. Remaining 8 coder and 3 Judge calls, 2,387,963 input and 599,424 output. Final capacity remains protected at 200,000 input and 50,000 output.
- Judge decision **revise**. The Switch language scenario requires a locale change with an active preview. The frozen panel test ends each locale sequence with no pending choice. The live instructions cancel before switching. Inline inspection confirmed the missing transition. Both behavioral RED failures and the ownership and dependency mappings were supported. Return the live acceptance plan to planning. Keep tests and the original RED report unchanged. No publication, delegated implementation, live gameplay result or human acceptance claimed.


## Task 4.2 completed after owner-directed live check correction

- The owner approved the one live language-switch check and the same bounded successor scope. Compiled a fresh private planning snapshot. Compared both full plans and runtime projections. Only the integration scenario and derived digest, version, predecessor and spec pins changed. The additional walkthrough confirms wave, previews rest and switches English to German and back while preview is active. Check the first displayed frame after each switch, unchanged pending rest and saved wave, then cancellation and restart. Run on both hosts at both sizes. This is a mandatory future live check, not an observed gameplay pass.
- Private python -B - operator checks verified manifest 3807c469, original draft c68e378a, original RED caf4e5ad, unchanged test cd19eae5, source pin 377051eb and all 218 frozen framework inputs. Target preview-greeting:1 still maps to GreetingTests, GreetingText and PipPanel. No implementation or test edits.
- unity open <study> --editor-version 6000.7.0f1 --args "-batchmode -logFile <private-log>" --json exited 0. Initial preflight exited 1 before Editor registration. After unity status --json reported ready, the same python -B - verification ladder exited 0 with compilation successful and the two expected assertion failures. The v2 test result object equalled v1. Separate RED 479e3888fd2438537f79763dcb33ffb4654fc146738f8f569b72aabc59ec3517. unity close <study> --if-saved --json exited 0 with no unsaved changes.
- Under RunLease, retired v1 execution rights before enrolling v2. No graph invocation or previous implementation existed. BudgetLedger.begin_cycle bound the second pre-Apply contract to the same greet1 ledger. Original charge retained. Both original write grants now refuse. Rechecked both v2 grants, dependencies and stages, identical seed, repository, two admissions per path, managed branch agent/greet1/cycle-2 and unchanged expiry 2026-12-26 00:49:27 UTC. Scope 0f2bf2f4a1be5fdb314f9683e2c0dedef74e2d005e533b2efbc8831a8a3dcf4a. The configured two-cycle ceiling is reached. No renewal or future revision authorized.
- Independent read-only subscription Judge on a separate thread passed bundle 7085059ad7ee28a3eb7b69e1ca7d85a25a6b6c34e40ce3466df75735dc611b10 with no findings. ModelCalls.generate for greet1-v2-plan-review exited 0. Native receipt 571aeba92d15e961c2e45655e62b9be5e0e034e1b77dd45e551923e44b097df5. Actual 12,313 input and 233 output. Combined 24,350 input and 809 output, two Judge calls, no coder calls or unknown holds. Remaining 2,375,650 input and 599,191 output, eight coder calls and two Judge calls including the protected final review.
- Compiler.publish and fresh-process Compiler.admit exited 0 on private contract 893fbf23f62df40d2490adc44573c54a23b2dbced8fa1b90f882cb6648537c29. Rechecked pinned inputs, both native receipts, reviewer identity, owner scope, frozen tests, tool and baseline, full export bytes and unchanged usage. The private read_v2.py checker requires the trusted operator callback. Pinned openspec validate preview-greeting --strict exited 0. The target implementation task stays open for delegated Apply. No gameplay, visual or delivery acceptance.


openspec/changes/rehearse-end-to-end-production/verification.md


undefined


## Task 4.3 retained stop and private coverage binding

- Preserved greet2 on seed a80e902a, contract 893fbf23, scope cb750f37. The independent test review settled 5,241 input and 130 output. Its prompt 315ec92b omitted the mapped checks. The negative verdict identified panel fit, restart and active-preview language switching. The old executor then requested unauthorized test authoring. The retained v2-step2-prepare transaction is incomplete. Its stopped claim record 4f868880 survives and the resource pool is empty. Never retrofit the new prompt or grant editing rights to GreetingTests.
- Verified the three original subscription decisions, including native response identity, before any replacement. Combined 29,591 input and 939 output across three Judge calls, zero coder calls and no unknown charges. The four-call Judge allowance has one protected final slot remaining.
- Reconstructed the original framework source pin 377051eb in memory. The four verified review changes and two test files account for successor 9807882358d6ecf84827d99a29fae0f42b03a830e8aa6e901d5faf7d548ac7f4. Preserved the historical host and mandate. Private successor admission rechecked the original manifest and issuer, published contract, authority, RED and approved bundle 7085059a.
- Private coverage_session.py 59359123 binds coverage_host.py d711746a to the installed provider. The packet c36e7336 and exact prompt d04f60da contain the pinned test, mapped behavior and pending checks. Offline python -B controls rejected wrong unit, extra files, changed wording and revoked rights. Registered host entry, payload inspection and two reads of one settled negative effect used one fake send and zero charged tokens. A disposable ledger copy admitted the forecast sequence with inherited protections. Live inventory remained 54 files, digest 5af9fae7d69161987ccee6b723fac469122e678d59e92873f70da48d2125b67b.
- Task 4.3 remains open pending replacement authority and a separate test Judge allowance. No live replay, new reservation, implementation or acceptance.


## Task 4.3 controlled restart verified, gameplay verification still open

Owner authorized greet3 on the original v2 contract 893fbf23, seed a80e902a and the two existing write paths. The owner added one test review and retained the independent final slot. A nested lock attempt stopped before enrollment. Under one shared lease the host retired greet2 rights, kept its transaction and claims, and enrolled the replacement. Scope aed9554c7fe2a0ebb79f83db6568a280118c78ec4c55a7cec98d16e768db0a3c. Subscription policies d138b975 (Gemini 4 Neon Medium) and db6bad95 (read-only Codex High). The new Judge policy allows two calls on top of the three settled ones. No credit fallback, transfer, merge or release.

| Operation | Input | Output | Result |
| --- | ---: | ---: | --- |
| Prior runs | 29591 | 939 | Three Judge calls retained |
| v2-step1-prepare-review-GreetingTests | 5754 | 373 | Valid with mapped checks pending |
| v2-step3-code-GreetingText | 15114 | 2375 | 9243c1eb1a33785933a53a770182356b05d2bf1e |
| v2-step5-refactor-GreetingText | 9189 | 1171 | Same verified commit |
| v2-step7-code-PipPanel | 15283 | 2524 | 56859135cbb454fbcf3b64d68c2ab6b19dd28c02 |

The trusted operator used the installed host and delegated_apply.dispatch for preview-greeting. Unity CLI reproduced both expected RED failures and passed the first unit at steps 4 and 6. The first process exited waiting before PipPanel. The checkpoint SHA-256 was a784e959deadd6b7da426d6580f12cf73e28ddd20c104f8e746c469428491337. A fresh process revalidated the seed, current authority, frozen files, issuer, dependency proof, six completed steps, clean candidate and shared totals of 59,648 input and 4,858 output with no open charges. Receipt set 08c953b0f92c0b81c192750cab098ecb7581b877279938a97535111fc18afd1b binds each model response, route, claim and native receipt or usage file. A transient quota lookup stopped before spending. Restart used the same checkpoint and charges. Only PipPanel dispatched. Fresh readback confirmed the original receipt set, the fourth operation, exact two-file diff and no duplicate dispatch.

**Operational stop after restart.** The step 8 compile callback matched the request, project and candidate and reported success. Unity CLI returned COMMAND_FAILED before creating the test ticket. No PipPanel test verdict. Rechecked the idle session, empty pool, absent tests ticket, successful compile receipt and clean candidate. Checkpoint 7d92ae4e, result 33dbfc2c, operational evidence 0b679b18. Preserve the original result for reconciliation. Owner recovery approval is required for the verifier retry. Task 4.3 covers the controlled restart only. The target task, panel verification, first playable and later gates stay open.

Cumulative 74,931 input, 7,382 output, three coder and four Judge calls. No active or unknown usage. Final slot intact. Last recorded Gemini quota 99.30% over five hours and 99.83% weekly.


## Task 4.3 recovery and first candidate

The owner approved the step 8 verifier retry on 56859135. Step 9 again recorded successful compilation and COMMAND_FAILED on the subsequent readiness query before any test ticket. Owner approval for step 9 covered a bounded private readiness wait and one recovery on the same candidate. Registered resume retained both operational results. No new implementation request or change in spending during either retry.

- Private control_wait43.py 0d232f67 initially failed on the absent adapter. Six offline controls then passed against readiness43.py f0a4ad59. Only the read-only test readiness query retries COMMAND_FAILED, with five attempts at most inside the original deadline. No repeated submission, including a lost acknowledgment. Busy session, wrong project, deadline and unrelated errors still stop. The verification factory 2efe4ef6 differs from the original by the transport import. Original framework and target pins unchanged. A transient subscription observation mismatch stopped before dispatch and was revalidated.
- Step 10 passed GreetingTests.PipPanel. The authorized v2-step11-refactor-PipPanel used 15,359 input and 1,075 output. Candidate 56859135cbb454fbcf3b64d68c2ab6b19dd28c02 remained unchanged. The only changes relative to the seed are the two authorized runtime files. Frozen test cd19eae5 matches.
- Registered Apply is waiting at v2-step12-final_verify before the independent final review. The host reserved that slot for the owner-directed successor. Separate scheduled Unity CLI check greet3-post-refactor-check passed both EditMode tests on this candidate with full-suite evidence 3e0625ada52a5474bc016649ed0c39bfb854ac246a219aa1610aa1217f1d93b7. One read-only wait was observed. This check grants no final review or acceptance. Closed only the idle batch Editor via Unity CLI with no unsaved changes.
- Fresh-process audit verified all five greet3 requests against provider receipts, policy hashes, usage and bindings. Receipt set 8abe28648233255ad189f1b26a6adc54f3490b53e7d36ef001e6f22a1e352f2b. Cumulative 90,290 input and 8,457 output across four coder and four Judge calls. Zero unknown or active usage. The fifth Judge call remains reserved. Last reported Gemini quota 98.29% five-hour and 98.82% weekly. Historical protections remain recorded in the shared ledger, so remaining nominal caps do not authorize new sends.
- Task 4.4 is next. Create and inspect the first playable before requesting an owner revision. Behavior, visual approval, final review, delivery and milestone closure remain pending.


### Task 4.4 — First playable, greet3

- The isolated Unity project used 86 pinned inputs from the approved fixture and the two verified runtime files at 56859135cbb454fbcf3b64d68c2ab6b19dd28c02. Contract v2 893fbf23, brief 1ef8a2d1, reference 247d06b8 and EditMode proof 3e0625ad remain intact. Input inventory 2b5b3535885fd06182ba09cd0d300063ea8752cae714143b08966b9f8867c4e6. Unity source f13ea58e70c929427de91c479cec1a368c896d537260e322b26d1fb992377a48.
- Unity CLI 6000.7.0f1 built StandaloneWindows64 with exit 0 and success true. The log f5aeea75 records a licensing client validation warning followed by successful entitlement and build. Complete Windows build dcf0175b11e5c089588ca77f4d2d8836861a5e7331406cd712dd0d9c956e5996. Private host record d3264ae6. Four isolated Editor and player sessions exited cleanly.
- Replayed 72 native frames with raw data and sample records, English and German in preview at nine quarter-second poses from 0 to 2 s per host and size. All 18 pairs at 960×600 matched exactly. At 1280×800 the largest channel difference was 1 of 255 across 19 panel pixels per English pair and 15 per German pair. Minimum character margin 14.16 px. These observations do not grant reference promotion or final acceptance.
- Presented the Windows wave and longer German preview with a local gallery of the originals. Private first44/review.json 6fbddf5abb29e0e60d75cde45261ea554fc2029e7efd410357d46cee66dff6eb binds the build, policy, reference, input inventory and four session receipts to evidence bbf174422b2256d00eeff8460d53db72f6d2b9b5ebe1e50ba1a70cb1d34e2e8d. No provider calls. The independent final review remains reserved.


#### Owner revision for task 4.4

The owner requested “Make the greeting 15–20% larger, keeping it centered and inside the panel in both languages. Keep Pip and the controls unchanged.” Operation greet3-first-revision binds request_changes to build dcf0175b and evidence bbf17442. Private decision history c653491302b6ab7c4f50b518fdb4a1b394ab1ccc3ae2086b114cbf1af4fba9ef and revision d748d1001b60448fd64fe1ac62546a4c5586870d23232d40fed95de65aefd8a6 reopened in a fresh process with the original 72 frames. Completion remained blocked.

Use reviewed parent 56859135. Only PipPanel needs revision. Preserve GreetingText, frozen GreetingTests, Pip, controls, the original reference and predecessor evidence. Reintegrate, rerun EditMode and rebuild. Repeat localized layout measurements including preview, interaction and restart checks, calibrated captures, motion and timing on both hosts and sizes. Independent final review, separate behavior and visual decisions, Verify and delivery remain pending. No additional dispatch or spending.


### Task 4.5 — Scoped successor preflight, blocked before dispatch

Owner authorized isolated greet4 from 56859135 with only Runtime/GreetingPanel.cs writable, prior tests and accounting preserved. Two additional independent review calls authorized for plan and coverage, seven Judge calls total including the protected final review. Eight coder calls, 50,000 output per coder call, 2,400,000 input and 600,000 output overall, subscription only, no credit overages. These limits are recorded for future admission. No live grants issued.

- Replayed the prior owner request and native measurements. Preview glyph widths at the red-channel threshold above 120 were 123 and 137 pixels at 960×600 and 163 and 182 pixels at 1280×800 for English and German respectively. Stable across nine poses on each host. The original has scale ratio 1.0 and fails the requested 1.15–1.20 range. Preserve centering, containment, controls and character. Repeat on confirmed and preview strings in both languages.
- Private target command `openspec validate preview-greeting --strict` passed. Two independent draft compilations with Compiler.compile and load_contract agreed on v3 cd5cd67cfe01e676dfaabd08a7284bdec2f8660cad7cfe872a8969b8cb3e6ecd and bundle ece1d9e96c3584ed9979da931bb9241371c4b43c496138675891234ca16186bb. Private preflight 31c82079635bb257a37d7a7216cd8c02bce66a364a3bc1108b3dab8fcbe9075f. Draft only. No live plan approval, grant, successor build or final review.
- Offline scheduling probe with prior passing results 3e0625ad and simulated coverage only. compatibility reports revise for both implementations due to changed context and check digest. TDDCoordinator.record_baseline and freeze set both already_satisfied, yet ready_units offers both GreetingText and PipPanel. Local execution requires work authority for each and cannot reach final review with an unfinished implementation. Formatter c0f57b80 must remain unchanged. No grant expansion, no manual completion and no simulated verdict carried into production.
- Existing run paused at v2-step12-final_verify. Prior cumulative usage 90,290 input and 8,457 output, four coder and four Judge calls. No new calls. Task 4.5 remains open.

### Task 4.5 — Read-only reuse and shared capacity preflight

- After archiving reuse-verified-dependencies, a private Python probe (exit 0) reopened load_contract for v1 through v3, checked all planning and draft pins in 31c82079, and compared the v2 bundle, owned files and configuration against Git parent 56859135. Full-suite evidence 3e0625ad and owner revision d748d100 matched. Called production_successors.compatibility for GreetingText upstream of PipPanel with only structure changed, a placeholder seed and a denying callback. It reached the independent authorization gate and refused as expected. No live seed, reuse approval, current baseline or worker authority inferred.
- Reopened execution_ledger._decode and compared each enrolled state with its budget file. balances reported 8 settled calls (90,290 input and 8,457 output), zero active or unknown, 3 protected and 1 spendable at every shared level. The original call allowance and ceiling remain 12. In memory only, adding greet4 final protection left 0 spendable. A dry _proposal for 12 to 15 failed the ceiling or parent limit. The owner-approved role caps of 8 coder and 7 Judge calls do not change these persisted limits. No amendment, release, new enrollment, model request or Unity run. Task remains open before plan review.

### Task 4.5 — Approved capacity transition and delegated successor

- Owner approved exact plan `3ec6bfa5ee9be6d77c0c0dc9e7d4823ca7514d0b068b5c73ff583bad9424c1c1`. Regenerated the preview under the live lease, reconciled once and reopened the ledger. Prior digest 89f3eab2, transition file SHA-256 b9b2847c. All three predecessor records remained equal to the original snapshot and each failed the current-run check. The 90,290 input and 8,457 output charges survived. Combined maximum 15 calls, eight coder and seven Judge, 2,400,000 input and 600,000 output. One final Judge protected. Subscription dispatch accounting only.
- Private greet4, task preview-greeting:1, brief 1ef8a2d1, reference 247d06b8 and owner revision d748d100 against evidence bbf17442. Recompiled v3 cd5cd67c and bundle ece1d9e9. Seed a8f77698 adds the plan to 56859135. Fresh independent plan and test reviews passed (14,682/259 and 5,871/245 input/output). The seed passed both Unity EditMode tests. Reuse decision bound formatter c0f57b80 and tests cd19eae5 to fresh coverage f38e5c08 and verification a139cec4.
- The private receipt check initially tried to reacquire an assignment lock. Verified both admissions before dispatch and rechecked the actual decisions and receipts under lock. Confirmed the abandoned scheduler slot had no model reservation, effect, provider claim or write before reconciling it. Registered Apply dispatched Gemini 4 Neon Medium for PipPanel only. Green 15,471/6,082, refactor 15,608/1,952. Only Runtime/GreetingPanel.cs changed. Full-suite Unity receipt 02b66e6a passed and refactor retained Git candidate `1379b0dae9a5eee7e15d53078158a26fb41d98df`. Before final review, six coder and six Judge calls settled at 141,922/16,995, zero unknowns.
- Unity CLI 6000.7.0f1 built StandaloneWindows64 from 86 checked inputs plus a private observation probe and its metadata. Retained the initial build failure for a duplicate probe type, renamed that type only and rebuilt. CLI reported a licensing client validation warning but completed successfully. Build log e76add19, input manifest 92469b0d, host receipt dd444cac. Study `5d5417961b636913c3804d901b7489200569796540780e449947194fedf1d460`, player `571132f6005ef0df2508fc0cdf5a4ef073d76ff10bd61b8866f21e56a02241a0`.
- Replayed all 72 paired native frames against the owner-inspected predecessor. Nine poses per host, size and language. Character pixels, anchors, controls, camera and animation geometry preserved. Cue and contact checks passed. Outside the caption band the 960×600 pairs were identical. At 1280×800 up to 21 channel values per frame differed by one level (profile threshold 24). English/German preview widths grew from 123/137 to 145/162 and from 163/182 to 193/215 respectively. All eight strings held 1.18 scale at the original centered anchor with bounds inside the panel.
- Supplemental direct Editor window and targeted player pointer checks at both render sizes matched all 48 events to the first pre-render sample in the same frame. English → German → English preview preserved pending rest and saved wave. Cancel restored the confirmed greeting. Four fresh processes reloaded wave. Sizes describe native render targets, with pointer coordinates mapped from the test window.
- Both five-step locale journeys passed on each host with real restarts (20 steps). Unity CLI and player observation set `979efe759d72fb2de8fa4737d36af3ffa3f43f6efc94817a9f22c4b8aafc3eda` binds the host, build log, handoff, prior scope, checks, comparison results and session receipts. Capture evidence `40c8918fc9c89b58536ac14fb9b34b09b9fc500a2e5e4346fc5b1e3d3ce8e6e6`. Policy 8d2b7ea6, timing profile 0865b8a2. GTX 1080 Max-Q, Direct3D12, 60 warm-up frames followed by two 180-frame windows. Nearest-rank p95 in ms, without capture.

| Host | 960×600 | 1280×800 | 75 ms stall control | Ceiling |
| --- | --- | --- | --- | --- |
| Editor | 16.718 / 16.712 | 16.722 / 16.723 | 79.985 / 78.931 rejected | 50 |
| Windows | 16.712 / 16.722 | 16.706 / 16.717 | 76.367 / 76.136 rejected | 33.3 |

Final Unity full suite passed on the same Git revision, effect 26343973. The registered host required both current subscription routes. The initial incomplete route binding stopped before dispatch. With both routes bound the host sent the exact code packet and the sealed synthetic observations to the independent read-only Codex Judge (gpt-6.3-astra High). Final review `9de53fb4e42523c9b98481d1c50d317a48ef59147bed4429709e49134b00bfa2` returned zero findings for preview-greeting:1 at 8,710 input and 189 output. Fresh ledger read confirmed all predecessor records unchanged, 13 settled calls (6/8 coder, 7/7 Judge), 150,632 input, 17,184 output and no pending or unknown holds. Task 4.5 passed. The human gate is pending with both decisions empty. No acceptance, delivery or release.

### Task 4.6 — Reopened human review and completion authority

- Fresh private replay of observations 979efe75 checked the four capture sets against their predecessor, both hosts, all eight captions, saved state, timing and negative controls. The native build and both evidence references matched the review offer 226b0e13 for source 1379b0da, study 5d541796, Windows 571132f6 and evidence 40c8918f. At initial inspection the playable history was empty and the executor was awaiting human review. The original request for changes remains on the predecessor.
- Reopened the enrolled policy 9f927559 with the original grants. Authority.decide for engine / * / complete / finalize / agent/greet4/cycle-3 returned refuse (missing or conflicting grant). The private operator omitted this grant at enrollment. The policy hash includes every grant and the authority record is unique per run and contract. Changing the grant list on reopen would invalidate the mandate. No completion request consumed. Existing ledger 360727d9, 150,632 input and 17,184 output, 6/8 coder and 7/7 Judge, no holds. Keep the existing review and ledger intact. Target Verify requires an accepted completion. No sync or transfer.

### Task 4.6 — Behavior accepted, localization revision requested

The owner accepted behavior on source 1379b0da, Windows 571132f6 and evidence 40c8918f and requested Mandarin Chinese in place of German, with everything else unchanged. Replayed the original evidence before recording both decisions. Playable history f34e40d9 records behavior followed by request_changes. Execution review 8c7878e7 retains behavior acceptance and returns the language requirement to planning. No visual approval, completion, Verify, sync or delivery. The two decisions agree on the exact parent. The earlier missing completion grant was not consumed.

Private draft 62cfd3ca maps the greetings, preview prefix, control labels, language switch and startup subtitle. Simplified Chinese is the proposed written form. Microsoft YaHei on this Windows machine covers all 22 distinct non-ASCII characters in the draft. Unity rendering has not been verified. Preserve English, the panel implementation, scale, layout, motion, audio, interaction and storage. Recheck only through an isolated successor with locale-specific expectations and a fresh human review. Existing frozen inputs and ledger 360727d9 unchanged.

### Task 4.6 — Simplified Chinese successor preflight

Owner approved the locale-only revision and three additional subscription Judge calls. Intended limits are 8 coder and 10 Judge calls cumulative with unchanged token and per-call limits, no credit overages or fallback. Keep one Judge call for final review. No new dispatch, no change to the live ledger and no transfer of prior acceptance.

- Prepared private greet5 planning inputs `56f5b90103f3f7179ea3eab70c3f50e51c59d90f44d10905bce87eab1f83e54d` against 1379b0da. Copied design history, added brief v2 and decision d2 for Simplified Chinese. Strict validation of preview-greeting passed. Frozen expectations 52cd2edd differ from cd19eae5 only in the second locale's four strings. Both implementations remain identical to the parent. Draft mappings pin the original control labels, locale identifiers, switch and startup subtitle. Draft only, no new Unity build.
- Compiler.compile with previous contract cd5cd67c rejected cycle 4 at the loader's default ceiling of three. The existing reuse check rejects an unchanged downstream panel when the upstream formatter changes. Keep the panel read-only.
- A temporary copy of the live ledger with a synthetic fourth cycle rejected preview_successor for greet4 → greet5 with an incompatible review obligation. The final Judge was already dispatched and settled at 8,710 input and 189 output. No unresolved or active exposure. The existing policy explicitly rejects converted finals. The private copy is diagnostic only. Live ledger SHA-256 360727d97aa6400482322db41a29952b114682f847a3357814793627f7921135 remained unchanged at 150,632 input, 17,184 output, six coder and seven Judge calls. No ceiling increase has been installed. Task 4.6 stays open.

### Task 4.6 - Fourth-cycle authority and capacity preflight, 2026-12-27

After archiving revalidate-revision-authority, the private host rechecked the three contract hashes, clean parent 1379b0da, 12 reviewed files, both owner records, 16 observation receipts, full test result, final Judge request binding, verdict and provider usage. The visual decision remains a request for localization. No acceptance or completion transfers. The prior run's grants expired. All four run projections agree with live ledger 360727d9. All 13 calls settled with 150632 input and 17184 output, no unknown or active holds. Current usage is 6/8 coder and 7/7 Judge. Read-only subscription checks returned available quota and the requested Judge model. Recheck both routes before dispatch.

Draft 56f5b901 passed target strict validation and all 30 planning pins matched. The test delta contains exactly four second-locale expectations. Seven planned host substitutions matched pinned files. Keep the original panel assignment for downstream verification and the implementation byte-identical. No Unity files changed. Chinese rendering remains unverified.

The private deny-only compiler captured greet5 proposal 0a7bb988 for contract 1d843137, bundle 185d1f95 and owner request 962938fa, expiring 2026-12-28 08:00 UTC. Two isolated projections of the same contract gave exact plan a38313ad and combined record 4f26f53d. With 8 coder and 10 Judge calls cumulative, two coder and three Judge calls would remain. Protecting the final Judge leaves four other calls with 2049368 input and 532816 output before narrower limits. No live enrollment, reconciliation, provider generation, target Verify or sync. Require the exact fourth-cycle grant and reconciliation approval before use. Revalidate provider and execution authority separately.

### Task 4.6 — approved fourth cycle and shared budget, reuse blocked

The owner authorized grant 0a7bb988 through 2026-12-28 08:00 UTC and exact plan a38313ad. The private compiler reproduced contract 1d843137 and bundle 185d1f95 for revision 962938fa from 1379b0da. The draft remains unpublished. Only GreetingText.cs is in the proposed coder scope. Preserve English and the unchanged panel.

The private host reproduced 4f26f53d and matched the live plan under the run lease before reconciling. Reopening ledger 5cafda66 verified the exact handoff, all five projections and unchanged prior rows. The only difference from the in-memory projection was the expected transition receipt, with matching before and after state hashes. All 13 settled calls remain at 150632 input and 17184 output. Two of eight coder and three of ten Judge calls remain, including one protected final review. No model calls or acceptance transfer.

The downstream reuse preflight rejected the compiler's presentation_ref and coding_profile_ref changes. Each alone reproduced the rejection in isolated comparisons. Keeping both old references passed that structural check only. No substituted inputs were published or used for execution. Resolve reference validation before dispatch, then revalidate current authority. No successor Unity checks, acceptance or target Verify yet.

### Task 4.6 — downstream validation corrected, execution scope preview

On 2026-12-27 two fresh private projections reproduced grant 0a7bb988, draft 1d843137, bundle 185d1f95, preview seed b27e7063 and tree 29fb1641 from the clean parent 1379b0da. The three prior contracts and all 30 planning pins matched. Rechecked the parent decisions, reviewed files, 16 observation receipts, final Judge evidence and usage. The downstream comparison passed with the compiler references. Only the frozen test, two reference files and three bundle paths differ in the proposed seed. Neither implementation file changed. The seven control substitutions still match their source files and remain unapplied.

Shared ledger 5cafda66 matched its projections, settled predecessor rows and approved handoff a38313ad. Usage remains 13 settled calls, 150632 input and 17184 output. Zero unknown or active holds. Two coder and three Judge calls remain, one Judge protected. Before individual limits 2049368 input and 532816 output remain spendable outside the protected review. Subscription availability was observed without generation. Refresh before dispatch.

Private preview 6b8eea8a binds policy fa68ed1e and independent plan packet 1dafccf3. Disposable authority checks allowed the specified operations and refused panel and test writes, substituted parent, wrong completion branch and delivery. Earlier execution grants expired. The proposed completion operation requires fresh human decisions. No live enrollment, dispatch, target publication or Verify from this preview. Task 4.6 remains open.

### Task 4.6 — localized successor ready for owner review

Enrolled approved scope 6b8eea8a under policy fa68ed1e for greet5 through 2026-12-28 08:00 UTC. Revalidated contract 1d843137, bundle 185d1f95 and seed b27e7063. Private publication used seven approved host substitutions, localized frozen expectations and unchanged panel dependency 5bab32aa. Independent plan and test reviews passed. Both EditMode tests failed on German text as expected (71d619d2). Gemini changed only four strings in GreetingText.cs and returned a no-op refactor. Both final tests passed. Independent final Judge passed the source and suite without findings. Subsequent player images were evaluated separately.

Source 9fe21eb2, tree d0bd0104, handoff 8a9eed8a, Unity source d6113ae9, Windows x64 build b37d5d98. Evidence fe4e61db (private record 4e861a7e) binds 26 replayed sessions, six additional player captures and the previous study. Editor and player passed 20 journey steps across English and Simplified Chinese plus repeated switches, saved wave restoration and cancellation. All eight captions retained centered scale 1.18. Direct player inspection confirmed translated glyphs including the rest preview. Across 72 wave samples against 1379b0da, pose, framing and cue checks passed. Outside label regions maximum channel deltas were 0 at 960x600 and 1 at 1280x800. Worst p95 over both sizes was 16.85 ms Editor (rounded up) and 16.89 ms player. Injected stalls exceeded both limits as required. Unity reported a licensing client warning during the successful build. The first supplemental window check stopped before input on a DPI mismatch. Physical client dimensions were verified on the next launch.

Ledger c8bd4d40 retained all 13 earlier charges exactly. This cycle used 61701 input and 4406 output. Totals are 212333 input and 21590 output over 8/8 coder and 10/10 Judge calls. No unknown or active holds. No remaining calls. Await separate owner decisions before completion and target Verify. No sync, archive or transfer.

### Task 4.6 — owner accepted, local completion passed, target Verify blocked

On 2026-12-28 the owner explicitly accepted behavior and visual presentation for greet5 source 9fe21eb2, Windows build b37d5d98 and evidence fe4e61db. Replaying 26 sessions reproduced 4e861a7e. Reopened both owner votes in the playable book and the accepted graph record b2c34525 against binding 5504205f. The initial dispatch stopped before execution on missing subscription routes. Restored both current routes and resumed local finalization without generation. Completion ff8da2b709edb426d56a9a62326716cf3b2315a9 has exactly the reviewed parent and identical tree d0bd0104. Clean worktree. Ledger c8bd4d40 remained byte-identical, with 18 settled calls, 212333 input, 21590 output and no holds.

Strict target validation and trusted fourth-cycle accepted-pass preflight passed for preview-greeting:1. The independent Judge confirmed all eight captions, preview precedence, confirmed fallback, language refresh and 1.18 scale. The separate live checks covered restart and preservation beyond the Judge suite.

Controlled planning preview failed before reconciliation in Session.evidence at load_contract with Artifact hash mismatch for specs/001-preview-greeting/spec.md. Original contracts 1 through 4 reference that same name with distinct hashes 8061fff9, 37258bc6, f2dea715 and eb3e8bb6. Each matched only its own original in a four-by-four comparison. Presentation and coding profile also changed at the same names in cycle four. The single runtime root cannot resolve this history. Preserve authenticated inputs per cycle and recheck current revision authority before resuming. No proof pin, checkbox reconciliation, Verify receipt, sync, archive or transfer. Task 4.6 remains open.

### Task 4.6 — verified accepted completion

On 2026-12-29, following archive of resolve-versioned-contract-dependencies, the owner renewed authority to resume this task. Scoped grant a883391c through 04:00 UTC covers inspection, private snapshot import and read, exact reconciliation and Verify only. Preserved the expired grant. Reopened the original compiler publication from a checked copy isolated from task edits. Replayed the sealed sessions, build, ledger and both owner decision records. The four original spec digests 8061fff9, 37258bc6, f2dea715 and eb3e8bb6 resolved separately across 24 versioned inventory entries.

The trusted host preview bound 39 inputs, the owner behavior and visual decisions in both gates, source 9fe21eb2 and completion ff8da2b709edb426d56a9a62326716cf3b2315a9. Separate scoped operations reconciled only preview-greeting:1 and verified the same proof twice in a fresh process. Proof 02b9c39d3b6aed37b6eed04cac472b60a1e50f6210a403f75465d07dacca051a. Verify receipt 4a5ea891. Target strict validation passed and tracking reports 1/1.

The independent Judge found no defect in the eight captions, preview precedence, language refresh and restoration of confirmed state. Both mapped tests passed. Panel identity and restart persistence were outside that review. Direct Git comparison against 1379b0da confirmed unchanged panel bytes. The separate Editor and player observations cover persistence, switches, bounds and motion. No outstanding findings. Ledger c8bd4d40 unchanged, 18 settled calls and no new dispatch. Target sync, archive and transfer remain separate decisions.

### Task 4.7 — target sync, archive and independent recovery

On 2026-12-29 the owner approved both target sync and archive with private retention for plan c12c97fc21d28425d087549bf4966b9d9fe78d8afb171b91b03795586789f771. The registered host reproduced Verify proof 02b9c39d and the exact plan for completion ff8da2b7 before applying the two permissions. Only the new greeting-caption spec was added. Its SHA-256 221e3508ca8f1ea63fdbce7a0b10bb937655ec6db0e276f29e537080aa2566a0 matched the preview byte for byte. Strict validation passed for the active change before sync and for the target specifications after sync. The target now lists no active changes.

The archive receipt ef7a26be points to openspec/changes/archive/2026-12-29-preview-greeting in the isolated target. After the active path disappeared a separate process reopened history with inspection rights only. All 61 inventory entries matched, including original sources, task records, four version manifests, tests, the independent Judge verdict, both review surfaces and Verify receipt 4a5ea891. Reloading contracts from retained bytes alone reproduced spec hashes 8061fff9, 37258bc6, f2dea715 and eb3e8bb6 in order. The clean candidate remained at ff8da2b7 and ledger c8bd4d40 stayed byte-identical. No generation, build or transfer. Task 4.8 requires separate transfer authority.

### Task 4.8 — isolated feature transfer

On 2026-12-29 the owner authorized creation of feature/preview-greeting in the remote-free synthetic module at b27e7063 and one local transfer before 04:00 UTC. Reopened the original compiler admission, all four snapshots, playable observations, archived history c12c97fc and Verify 4a5ea891. The live offer matched operation 9fcab584d987ea56b5595b705a29e4debede8a41af84f8a9cf4c21a82c076e90 on destination cdd7f2db. Controlled delivery advanced that feature and created its private witness atomically at ff8da2b709edb426d56a9a62326716cf3b2315a9.

A fresh process revalidated the archive, proof and live inputs, checked one admission, one receipt 72c9491c matching intent, both destination refs and all 14 unrelated refs against inventory ce1c3c3b. The checkout stayed on fixture/seed. The session rejected merge, push and release. Ledger c8bd4d40 was unchanged. No game repository or external destination was involved.


### Task 5.1 — open finding, restart across approved successors

Compliance review on 2026-12-29 found a blocker for the live restart and revision requirement. Task 4.3 interrupted greet3 between settled formatter work and panel admission. The delivery proof names greet5. Reopened the ledger and found greet3 among the sources for greet4, then greet4 as the source for greet5. Confirmed the three prior greet3 operations at steps 1, 3 and 5 have actual usage and local receipt files.

A read-only diagnostic supplied journey with the recorded checkpoint a784e959, those settled IDs, no holds and an identical copy as the resumed control, against the actual greet5 Verify proof. This isolates the first predicate and does not substitute for independent restart evidence. It raised Unreconciled restart before evaluating the revision. The run equality guard in core/rehearsal.py cannot represent this history. Both reopen and assess in scripts/production_rehearsal.py depend on that guard. Relabeling the checkpoint would misattribute work. No readiness decision. Return to planning for narrowly verified predecessor evidence, then recheck compliance and quality against the corrected candidate.

### Task 5.1 resumed — successor finding resolved, matrix freshness open

On 2026-12-29 the separate successor correction was verified, synced and archived. The source pin b5c79ccedb854905f6088f8f436aa36501067ac1e1f482eb6380cebc022c216d matches the 1642-test run. Repeated the private inspection under current rights. Exit 0. Both readings agreed on a784e959, the two authorized revisions resolved to completion ff8da2b7, the feature trace joined caption to preview-greeting and the normalized digest matched fd823534. All 18 charges remained intact (212333 input, 21590 output). See the archived correction for its 44 fresh focused checks. No production replay or renewed action rights.

Repeated uv run python -B scripts/production_rehearsal.py compare --pin b5c79ccedb854905f6088f8f436aa36501067ac1e1f482eb6380cebc022c216d --reference ../ref10 --output ../slcmp against clean d7a76f5. Exit 0. Measurement digest 791870d0bb21dac209816d787b2678dab77a241baae332e2e978ac10f8eba6eb. All five matched simulated cases passed comparison including intentional holds. Three deterministic lexical pairs reproduced 3713/1751 versus 580/80 and identical result 1dc8a28e with no scoped marker. These are offline units only. uv run pytest -q tests/test_context_efficiency.py tests/test_rehearsal_matrix.py tests/test_ledger_reporting.py --basetemp ../slwatch --tb=short exited 0 with 12 passes.

Inline compliance review. Matched comparisons, usage attribution, restart, revision and destination controls have supporting evidence. The full matrix and readiness requirements still have a blocking gap. No per-ID readiness or milestone decision is claimed.

W1. The assessment resolves matrix evidence once in scripts/production_rehearsal.py:216. The recheck at lines 192–198, 220 and 224 covers successor and ledger state only. A synthetic 122-row probe through assess used the test_successor_assessment.packet and example fixtures with the real measured input and in-memory matrix records patterned on test_rehearsal_matrix. The resolver withdrew ART-002 when reading the last key G4. The simulated owner callback ran with ART-002 unavailable. The first result was accepted with ART-002 PASS. The next call on the same evidence rejected acceptance with ART-002 and Q6 BLOCKED. Removing the same bytes in the simulated decision callback instead produced the same stale acceptance. Both probes exited 0. No real votes or records changed.

Require current matrix proof and exclusions at the decision boundary and invalidate a positive result on drift. Preserve single-run and successor checks. Return to planning for regression coverage before implementation. Keep 5.1 open pending resolution, quality review and fresh affected checks.

### Task 5.1 resumed — matrix W1 resolved, repair measurement finding W2 open

On 2026-12-29 OpenSpec Verify, sync and archive of revalidate-assessment-evidence passed. All 83 focused tests passed on source c7ff8dfd. Both independent W1 controls now block stale acceptance. Initial withdrawal prevented any decision and withdrawal during approval invalidated the result after a single simulated vote. Diagnostics included ART-002 and Q6. Seven archived files matched and validation passed all 25 active items.

Compliance review. The 122-row matrix and owner gate now have boundary rechecks. Fresh uv run python -B scripts/production_rehearsal.py compare --pin c7ff8dfd2d393685ebf70a72250b71bbf8f9d485cf21bd4a803326496aaa5f46 --reference ../ref10 --output ../m10c51 exited 0. All five matched cases and three repair pairs reproduced the prior private measurement exactly, digest a2b98a42bc1b3415ffa26db13f460a29ed192699822d70134e31638d5d7bd9c5. The authorized Python -B private lineage inspection exited 0. Both checkpoint readings matched a784e959, both revision links and 24 snapshot entries reopened, and the reviewed completion ff8da2b7 reproduced record fd823534. All 18 charges reconciled to 212333 input and 21590 output. No new spending or delivery. The readiness decision and complete per-ID assessment remain pending.

Inline quality and boundary review. W2 affects Compare matched workloads, especially Misleading improvement, and J3. In scripts/production_rehearsal.py:41–49 and 220–224 the operator validates the source and reference and checks the five compatibility pairs. The separate repair validation checks relative reductions, equality within and across pairs, markers and version. It does not bind the measured inputs and outputs to the pinned workload or revalidate units, variation and individual prompt and response receipts when reading a report. Generation itself checks the expected edit in tests/worker_context_probe.py:67–80.

Read-only reproduction (Python -B, exit 0). Used the existing synthetic successor packet and example with real coverage, 122 in-memory row controls and a simulated positive decision. Started each case from a deep copy of the genuine measurement. Altering just one result correctly raised Repair regression. Six independent variants reached the callback and returned accepted: replacing both result digests across every pair and lowering scoped output to 1, similarly replacing both original digests, relabeling lexical measures as provider tokens, setting all scoped input and output to 1, setting spread to 999, or omitting the scoped response digest throughout. No genuine owner decision or result was altered. The original digest matched after all probes.

Keep task 5.1 open for a scope decision. Verify measurement provenance and counting rules before presenting any purported saving. Prevent stale or inconsistent measurement data from being reauthorized by a new report digest. Preserve original frozen tests, production records and usage. Repeat the affected comparisons and controls after correction.

### Task 5.1 resumed — repair W2 resolved, compatibility readback W3 open

2026-12-29. Inline self-review. Verified, synced and archived revalidate-repair-measurements. All seven files survived the move. Strict validation passed 26/26 items. Fresh focused run (the six suites recorded in the correction, --basetemp ../rmverify --tb=short) passed 121/121, exit 0.

Compliance review. The matrix and decision boundary controls passed in the focused run. The ledger controls cover unresolved reservations, deduplication, failures and zero acceptance. Read-only inspection from the private host with the M10 interpreter (-B ../lineage-inspection.py, exit 0) rechecked 24 snapshot entries, identical restart readings a784e959, both owner revisions and archived feature transfer ff8da2b7. Record fd823534, 18 calls, 212333 input and 21590 output unchanged. No live replay, new votes or delivery. This evidence does not satisfy the remaining fresh setup, per-ID assessment or owner readiness tasks.

uv run python -B scripts/production_rehearsal.py compare --pin 740cbc85b506f15adda4fe24a0108184e0606e916516ef075c23c9bf81a1c802 --reference ../ref10 --output ../rm51 exited 0. Reproduced all five simulated pairs and three deterministic repairs, digest 05b4e006d376ae2b7bb051e55cc86e67749b6677c24208771cd2fb26e1aba860. W2 rerun in a fresh Python -B process exited 0. The genuine control reached one simulated positive vote. All six altered repairs and the one-sided control failed before voting. Counts 3713/1751 against 580/80 remain lexical only, with no variation.

Code quality and boundaries. W3 affects Compare matched workloads. Generation at src/unity_coder/core/rehearsal.py:85 compares encoded outcomes. Readback at scripts/production_rehearsal.py:266 uses Python container equality, which accepts boolean and floating-point substitutes for integer fields. A changed digest binds the substituted data without validating its type.

Reproduction (two Python -B processes, exit 0). Used the same synthetic 122-row W2 setup and independent deep copies of the new measurement. The clean candidate accepted true calls, false repairs or 66.0 confirmed input. The summary accepted true or 1.0 samples per case. Calls or samples changed to 2 correctly blocked. On each of the five cases separately, converted candidate calls to a float, also changing interrupted held input to 1090.0 in that case. Generation rejected all five as candidate drift, yet every readback accepted after one simulated vote. Original file and in-memory digest unchanged. No change to actual costs or observed numeric savings.

Keep 5.1 open. Require type-exact validation of the full simulated comparison on readback, including both sides, holds and summary. Freeze negative controls and repeat the comparison and decision checks after a separately scoped correction.

### Task 5.1 completed — 2026-12-29

Inline self-review. Verified, synced and archived revalidate-compatibility-measurements. All seven archived files matched at transfer. Strict validation passed 27/27. The six W3 verification suites passed 210/210 in ../cw3verify. The prior successor, matrix W1, deterministic repair W2 and simulated measurement W3 findings are resolved for this review.

#### Compliance against the six parent requirements

- Full matrix. Python -B inspection verified 122 unique IDs against the operator index, matching capability methods, derived method sets and inverse links for 12 decisions and 41 criteria across 69 capabilities. Every listed test file exists. The matrix and evidence suites exercise incorrect coverage, missing proof, dependency blocking and withdrawal before and during a vote. This checks the review mechanism. Reopening each ID remains task 5.3.
- Matched workloads. uv run python -B scripts/production_rehearsal.py compare --pin 51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557 --reference ../ref10 --output ../cw351 exited 0 on the clean d7a76f5 reference. Measurement 3b07f2b85260f974dcc7e9df5c92a2264489a1c3001d50b13061e21bb9076803 reproduced exactly. Five simulated pairs including intentional holds. Three lexical pairs 3713/1751 versus 580/80, zero spread, exact expected edit, version 1 and no scoped marker. W3 fresh Python -B probe exited 0. All twelve altered copies failed before a simulated vote. The genuine control reached one vote. No provider saving inferred.
- Consumption. Confirmed request deduplication, failures and replacements, unavailable ratios with unknown holds or zero acceptance, and exact successor feature attribution. Read-only ledger reconciliation retained 18 settled calls, 212333 input and 21590 output with no outstanding reservation. No new spending.
- Restart and revision. Authorized read-only python -B ../lineage-inspection.py from the private host exited 0. Both checkpoint reads matched a784e959. Verified 24 snapshot entries and greet3 to greet4 to greet5 revision links 4455058d and f1e19552.
- Delivery identity. Rechecked tasks 4.4–4.8 and the evidence chain through the archived source, independent review, separate decisions, proof 02b9c39d and destination witness. Reopened completion ff8da2b7 and reproduced record fd823534. No additional delivery or restored execution rights.
- Decision scope. Ineligible rows and outstanding holds withhold the vote. Eligible assessments require the separate report decision. Feature approvals confer no milestone, merge, push or release approval. Fresh setup and regression, per-ID proof and the owner decision remain tasks 5.2–5.4.

#### Quality and boundaries

Reviewed the operator, core rehearsal functions and evidence readers after compliance. Protocol and source pins, canonical checks, immutable snapshots and decision-boundary rechecks remain separate from stack-specific tools and authority. No outstanding blocking review finding. uv run pytest -q tests/test_rehearsal_matrix.py tests/test_rehearsal_journey.py tests/test_rehearsal_costs.py tests/test_successor_lineage.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py tests/test_assessment_evidence.py tests/test_context_efficiency.py tests/test_authority_dispatch.py --basetemp ../cw351tests --tb=short exited 0, 97 passed including the previously intermittent Windows admission test. Its earlier guard flush failure did not recur and remains unexplained. No storage fix claimed. HEAD, index, frozen files, accounting and unrelated changes verified against the pre-Verify inventory.

### Task 5.2 completed — 2026-12-29

Verified candidate 51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557 on a24b9937db4e4bc7a541727f673dc7cf7f6b52ab, including the pending framework edits. Private starting manifest s52.json SHA-256 be0047459b852cb93025e1312d8e36b9cc0b439d9b80bdfb04bbec68c45e6559.

- pnpm install --frozen-lockfile --offline exited 0. The locked install was already current. Node 24.22.3, pnpm 11.25.0 and OpenSpec 2.0.0.
- uv sync --frozen --offline exited 0. uv 0.13.9 created a new private Python 3.12.16 environment with 93 packages. UV_PROJECT_ENVIRONMENT pointed to the sibling v52 directory for sync, tests and graph discovery. UV_OFFLINE and UV_FROZEN were enabled.
- uv run pytest -q --basetemp ../p52 --tb=short exited 0. All 1828 tests passed in 2436.22 seconds. Private log p52.log. The intermittent Windows admission error did not recur. Its cause remains unconfirmed.
- uv run langgraph dev --allow-blocking --no-reload --no-browser --port 20791 started on loopback. POST /assistants/search listed unity_coder and GET /assistants/unity_coder/graph returned 13 compiled nodes. Discovery probe exited 0 and stopped only the temporary server. Private log g52.log.
- pnpm exec openspec validate rehearse-end-to-end-production --strict exited 0 before graph discovery and after the full run.

Before recording this entry, HEAD, index and all inventoried tracked and untracked files matched in M10 (1122 files) and the primary framework checkout (425 files). Both lockfiles and all 240 frozen inputs matched. Frozen manifest SHA-256 2b7045e3f51edaaa9673e897b03ae5fa266674a2d75c5e1b4cbd7ab3df7f271c. Usage ledger SHA-256 c8bd4d4075ba55c411baa92d333da91a60ea9c72003b35de6d3868d2d4511961 unchanged.

This satisfies the offline setup, regression and graph checks for H3. No new live calls, production-tool runs or delivery. Reconcile separate live evidence and every matrix ID in task 5.3. Owner acceptance remains pending task 5.4.

### Task 5.3 completed — 2026-12-30

#### Assessment for owner review

The authorized synthetic Windows profile met 122 of 122 rows. The owner has not accepted this assessment. No release, transfer, merge or push follows. No mandatory row was waived. The result covers the tested fixtures, providers, adapters and configurations only.

- Exact assessment SHA-256 for the separate 5.4 decision — `28692516e017114209f39ab1e182c4004f90b08fb79df8ec0244573d82c27adc`
- Redacted JSON file SHA-256 — `706b1e4259ffd7ae3d9c52a00a26b217c50d908891dd2e4175abf925be917816`
- Matrix record digest — `acb350c18e124eb78e030f320a770e89b781e31d2c0356f79938bd355b955700`
- Source pin — `51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557`
- Measurement digest — `3b07f2b85260f974dcc7e9df5c92a2264489a1c3001d50b13061e21bb9076803`

Private sibling e53 contains redacted.json, assessment/report.json, records and per-ID evidence. The redacted file omits raw receipts and request records. The vote must bind the exact assessment. The reader used the renewed read-only grants through 2026-12-31 04:00 UTC for retained synthetic evidence. Check current permissions and revalidate before any decision. No historical record or grant was rewritten. The owner separately accepted ARC-003 on b37fd49 in this session only for the repository-boundary demonstration.

#### Reproduction and applicability

1. Reopened the pinned sources, 240 frozen inputs, 5.2 logs and comparison protocol. Ran `uv run python -B scripts/production_rehearsal.py compare --pin 51b1932115361ba92c3761bb7850541f1dd2e71851aeacd26bd1fb9812070557 --reference ../ref10 --output ../e53/compare` (exit 0). The five outcomes and three repair pairs match 5.1 exactly.
2. On the same offline v52 environment, `uv run pytest -q --collect-only --basetemp ../e53/collect` identified 1828 tests. All three fresh pytest invocations below exited 0. There were 1047 passing executions, 1012 unique test identities in 108 files, with 35 repeated cases. These overlap 5.2 and do not add to the full suite count. Selection and JUnit files are retained privately.

```powershell
$suite = Get-Content ../e53/selection.txt
uv run pytest -q @suite --junitxml=../e53/results.xml --basetemp ../e53/run --tb=short
uv run pytest -q tests/test_production_successors.py tests/test_contract_rehearsal.py tests/test_stalled_assignments.py tests/test_resume_milestone.py tests/test_contract_snapshots.py tests/test_ledger_reporting.py tests/test_ledger_grants.py tests/test_successor_capacity_restart.py tests/test_delivery_transfer.py tests/test_recovery_plan.py tests/test_repair_dispatch.py tests/test_cycle_transition.py tests/test_production_scheduling.py tests/test_production_assets.py tests/test_ledger_settlement.py --basetemp ../e53/more --junitxml=../e53/more.xml --tb=short
uv run pytest -q tests/test_resume_worker.py tests/test_resume_resources.py tests/test_resume_repairs.py tests/test_resume_compatibility.py tests/test_unity_creative_tools.py tests/test_unity_cli.py tests/test_windows_temp.py tests/test_workspaces.py tests/test_workspace_bytes.py tests/test_retention_recovery.py tests/test_abandoned_recovery.py tests/test_compact_edits.py tests/test_coder_extension.py --basetemp ../e53/edges --junitxml=../e53/edges.xml --tb=short
```

3. With the v52 interpreter, `python -B ../e53/reopen.py` rehashed 2174 retained files (exit 0). Historical inventory SHA-256 e72d2efba91af7be253b040cfe78da8e21e00c126da4589a622960f76f24616a. M01 two clean b37fd49 checkouts matched on 505 files, 11 manifests, 39 retained pending files and 82 mapped changes. Both historical test logs recorded 752 passes. Both migration completion records matched. Rechecked the recorded M02, M05 and M06 owner decisions against their archived checks and fresh negative controls.
4. Historical live evidence remains specific to the original experiments. The M07 creative and isolation checks used unchanged methods, including the restricted Wasm example, seven bound outputs, two providers, owner direction and reference promotion. M08 retained the 14-file model review, 1015-entry media inventory and 270-file review index. The later staging helper added optional fixture and prefab overrides. The matched historical inputs remain valid for their original profile. No new Blender or Unity execution is claimed. M09 workspace decisions, dual-resolution receipts and 34 archive objects reopened. Rechecked changed control and delivery paths using current tests and the separate M10 transfer. No unrelated fixture is used to authorize that transfer.
5. Reopened all 24 contract inputs, both checkpoint observations, the two requested revisions, 18 original provider receipts, owner votes, archived Verify proof and the destination witness for ff8da2b7. The initial sandbox process could not open the existing guard. The authorized read-only retry succeeded. The decision scope identifies Git source 9fe21eb2 and Unity input d6113ae9 separately. Both linked to b37d5d98 and fe4e61db. Checked 26 session receipts, six extra glyph captures, 20 journey steps and 72 matched motion samples across English and Simplified Chinese. Worst p95 rounded up was 16.85 ms Editor and 16.89 ms player. The 50 and 33.3 ms ceilings held and injected stalls exceeded both. These results use dedicated Editor input and targeted player input on the approved hardware.
6. `python -B ../e53/assess53.py` used scripts/production_rehearsal.py reopen and assess. `python -B ../e53/negative.py` independently rebuilt the same report, then checked six copies. Both exited 0. Removing ART-002 evidence blocked it and Q6. Reduced output, missing Judge, missing visual decision, missing settlement and a simulated playable claim prevented a vote. Each genuine preview emitted one proposed digest to a recorder returning no approval. `python -B ../e53/publish.py` exported the redacted report (exit 0). Strict parent validation passed.

#### J1–J4 results and limits

Each J1 case used one matched pair, with the same simulated outcomes on both sides. No estimate of variation is possible. Confirmed and held pairs below are simulated byte and reservation units. The visual case is a style token.

| Workload | Outcome | Calls | Repairs | Confirmed | Held |
|---|---|---:|---:|---|---|
| Clean | Pass | 1 | 0 | 66 / 6 | 0 / 0 |
| Diagnostic repair | Pass | 2 | 1 | 148 / 13 | 0 / 0 |
| Oversized | Blocked | 0 | 0 | 0 / 0 | 0 / 0 |
| Interrupted | Held | 1 | 0 | 0 / 0 | 1090 / 32 |
| Visual revision | Pass | 2 | 1 | 161 / 22 | 0 / 0 |

J3 broad input/output versus scoped lexical-v1 counts were 3713/1751 versus 580/80 on each of three pairs. All four ranges were zero. Same original and expected result 1dc8a28e, version 1, no scoped sibling marker and no renewal. The M06 controlled orchestration trace used zero routine model calls and zero manual shell interventions. This metric excludes production and Judge work. None of these proxies measures live savings.

J2 and J4 use one accepted feature as the denominator. All settled requests are attributed privately by feature, contract, unit, role, stage, attempt and outcome. No current active or unknown reservations. No new calls in 5.3.

| Run | Calls | Input | Output | Treatment |
|---|---:|---:|---:|---|
| greet1 | 2 | 24350 | 809 | Includes first plan revision |
| greet2 | 1 | 5241 | 130 | Rejected test coverage retained |
| greet3 | 5 | 60699 | 7518 | Replacement, restart and verifier recovery |
| greet4 | 5 | 60342 | 8727 | Size revision and review |
| greet5 | 5 | 61701 | 4406 | Localization and final review |
| Total per accepted feature | 18 | 212333 | 21590 | Includes unsuccessful attempts |

Eight Coder calls used 117785 input and 18273 output. Ten Judge calls used 94548 input and 3317 output (55.56% of calls, 44.53% of input and 15.36% of output). Both role allowances were exhausted. Settlement success does not mean the reviewer approved a draft. First submission was not final. Two human revisions and explicit verifier recovery decisions were necessary. Overall intervention count, comprehensive elapsed time, cache, repeated context, reasoning, media/compute cost, escaped defects, currency and remaining subscription quota are unavailable. M08 quality review separately reported 5/5 actionable and upheld, 0/5 disputed and 0/6 duplicates. Do not add these historical reviews to M10 charges. No paired live cost reduction is claimed.

Current controls preserve original diagnostics, required checks, independent final review and separate human acceptance. A missing gate blocks the claim even when usage drops. The earlier intermittent Windows guard error did not recur on the full 5.2 run or the targeted checks. Its cause is still unknown. Before publication the ledger remained c8bd4d40, and both lockfiles, HEAD, index and pre-existing framework files matched. No migration or runtime change.

#### Per-ID closure table

The 69 capabilities use 50 offline, 10 live and 9 review methods. The 12 decisions and 41 criteria additionally require source checks and all linked capability outcomes. Each prefix identifies a private assessment record by ID with full hash in the redacted JSON. Test family names expand to tests/test_&lt;name&gt;.py. Linked dependencies, input digests, observations and limitations are retained with the report.

| ID | Methods | Result | Evidence SHA-256 prefix | Checks or linked rows |
|---|---|---|---|---|
| Q1 | Live, Offline, Review | PASS | b5a0d1adb88b6bbe | ARC-001, ARC-002, ARC-003, ARC-004, ART-005, DEV-001, TOL-001 |
| Q2 | Live, Offline, Review | PASS | 3c9604ff75f0138f | AUT-001, AUT-002, AUT-003, AUT-004, AUT-005, COL-001, DEL-002, DEL-004, DEV-002, DEV-005, EXE-005, GDM-002, GDM-003, JDG-002, KNW-005, RES-002, TOL-003, VER-001, VER-002 |
| Q3 | Offline, Review | PASS | 081c589d030399e6 | DEL-002, DEL-003, DEV-003, GDM-001, GDM-002, GDM-003, GDM-004, GDM-005, KNW-001, PLN-001, PLN-003, PLN-004, PLN-005, VER-001 |
| Q4 | Live, Offline, Review | PASS | 2c138178e9208780 | ARC-002, ART-002, ART-004, COL-003, DEL-001, EXE-001, PLN-001, PLN-002, PLN-003, PLN-004, PLN-005, RES-003, VER-002 |
| Q5 | Offline, Review | PASS | 63539c2a0a2bc44e | AUT-001, COL-001, COL-002, COL-003, COL-004, DEL-001, GDM-003, GDM-004, JDG-004, KNW-002, KNW-005, PLN-002, RES-003 |
| Q6 | Live, Offline | PASS | b9e97fdcb2d09885 | ARC-001, ARC-002, ART-001, ART-002, ART-003, ART-004, ART-005, AUT-003, DEV-001, KNW-003, RES-005, TOL-001, TOL-002, TOL-003, TOL-004, VER-004 |
| Q7 | Live, Offline, Review | PASS | c46b4e532b94a373 | ART-002, ART-003, ART-004, ART-005, AUT-004, COL-003, DEL-001, DEV-004, DEV-005, EXE-003, JDG-003, JDG-005, PLN-004, TOL-004, VER-001, VER-002, VER-003, VER-004, VER-005, VER-006 |
| Q8 | Offline, Review | PASS | e83a298870d9d5a4 | EXE-003, JDG-001, JDG-002, JDG-003, JDG-004, JDG-005, RES-002, RES-006 |
| Q9 | Offline | PASS | 30151a829e4e0f1b | ARC-004, AUT-002, AUT-005, COL-004, DEL-004, DEV-002, EXE-001, EXE-002, EXE-003, EXE-004, EXE-005, JDG-003, JDG-004, KNW-006, PLN-002, PLN-005, RES-001, RES-004, RES-005, TOL-002, VER-005 |
| Q10 | Live, Offline, Review | PASS | 7fe2a8e95c7fa4e9 | ARC-003, ARC-004, ART-001, COL-002, COL-004, DEL-003, DEV-004, GDM-001, GDM-004, KNW-001, KNW-002, KNW-003, KNW-004, KNW-005, KNW-006, VER-003 |
| Q11 | Live, Offline, Review | PASS | 79af7f3b3f19c959 | ART-001, AUT-002, AUT-003, DEV-003, EXE-001, EXE-004, JDG-001, JDG-005, KNW-004, PLN-003, RES-001, RES-002, RES-003, RES-004, RES-005, RES-006 |
| Q12 | Live, Offline, Review | PASS | 99f2ca0fcb57cacc | AUT-004, AUT-005, DEL-002, DEL-003, DEL-004, DEV-001, DEV-002, DEV-003, DEV-004, DEV-005, EXE-002, EXE-005, GDM-005, RES-006, VER-006 |
| ARC-001 | Offline | PASS | a0c942153ca0ffb6 | adapters, framework_baseline, framework_compatibility |
| ARC-002 | Offline | PASS | 2c0305db7e78804f | adapters, framework_baseline, framework_compatibility, production_planning |
| ARC-003 | Review | PASS | 8cec4a532fdecf83 | adapters, framework_baseline, framework_compatibility |
| ARC-004 | Offline | PASS | c603e61013f6e16e | adapters, framework_baseline, framework_compatibility, resume_compatibility |
| ART-001 | Live | PASS | 683b119d4425da15 | character_integration, character_media, character_motion, character_preview, creative_observations, creative_sourcing, production_assets |
| ART-002 | Live | PASS | 3943aec5cea4861b | calibration_evidence, character_integration, character_media, character_motion, character_preview, creative_sourcing |
| ART-003 | Live | PASS | 5942fe7c675d0ad6 | character_integration, character_media, character_motion, character_observations, character_preview, creative_sourcing |
| ART-004 | Live | PASS | 7ac102d52953fac9 | character_integration, character_media, character_motion, character_observations, character_preview, creative_sourcing |
| ART-005 | Live | PASS | debcbcfd5ce6e00f | character_integration, character_media, character_motion, character_preview, creative_sourcing |
| AUT-001 | Offline | PASS | 367bd74cf1ca1509 | authority_review, production_authority |
| AUT-002 | Offline | PASS | 4de31b37f66ca3c1 | authority_dispatch, authority_review, production_authority |
| AUT-003 | Offline | PASS | 5c9b31696e46b7e2 | authority_disclosure, authority_review, production_authority |
| AUT-004 | Review | PASS | 55c38639cc410598 | authority_review, production_authority |
| AUT-005 | Offline | PASS | 44d0982d9ff0b2cd | authority_review, authority_steering, production_authority |
| COL-001 | Offline | PASS | 8e1f3106abf5d06e | production_artifacts, worker_handoff |
| COL-002 | Offline | PASS | c858cc9009bd8068 | production_artifacts, worker_handoff, worker_knowledge |
| COL-003 | Offline | PASS | e152cb15817caf9f | production_artifacts, worker_handoff |
| COL-004 | Offline | PASS | 78588017d08b70ca | asset_impact, production_artifacts, worker_handoff |
| DEL-001 | Offline | PASS | cf81fb16a49148a5 | character_integration, delivery_archive, delivery_transfer, delivery_verify, production_scheduling |
| DEL-002 | Offline | PASS | 943b65d89f9699a6 | delivery_archive, delivery_transfer, delivery_verify, successor_assessment |
| DEL-003 | Review | PASS | 60c1ee7616eb2315 | delivery_archive, delivery_transfer, delivery_verify |
| DEL-004 | Offline | PASS | 7a3a3d1498cb2420 | delivery_archive, delivery_transfer, delivery_verify, rehearsal_journey |
| DEV-001 | Offline | PASS | 8442b8ad539c5bac | control_onboarding, playable_decisions, playable_workspace, production_controls |
| DEV-002 | Offline | PASS | 7f38e2003ef3558e | control_interfaces, control_observation, playable_decisions, playable_workspace, production_controls |
| DEV-003 | Review | PASS | 31e242fb73d49e5b | control_interfaces, playable_decisions, playable_workspace, production_controls |
| DEV-004 | Live | PASS | 2ba4523afb320bc0 | archived_media_dependencies, playable_decisions, playable_readiness, playable_workspace, production_controls |
| DEV-005 | Review | PASS | 82a975d043c2e462 | playable_archive, playable_decisions, playable_launch, playable_workspace, production_controls |
| EXE-001 | Offline | PASS | c91cfa6aa959a504 | production_scheduling, production_streaming, resource_admission, resume_transitions |
| EXE-002 | Offline | PASS | 5bb2019db4b37575 | production_effect_recovery, production_scheduling, resume_effects, resume_milestone, resume_transitions |
| EXE-003 | Offline | PASS | 6da5bb23261e4cde | production_scheduling, repair_convergence, resume_repairs, resume_transitions |
| EXE-004 | Offline | PASS | 491160276a07cecd | production_effect_edges, production_scheduling, resume_authority, resume_transitions |
| EXE-005 | Offline | PASS | a255df54b601749f | control_observation, production_scheduling, resume_transitions, resume_worker |
| GDM-001 | Offline | PASS | 2ff6804b44045606 | design_sync_history, game_design |
| GDM-002 | Offline | PASS | da522a36d29f561d | design_sync_history, game_design |
| GDM-003 | Review | PASS | fe7736e863a45c43 | design_sync_history, game_design |
| GDM-004 | Offline | PASS | 03425b1a3eb7018e | design_sync_history, game_design |
| GDM-005 | Offline | PASS | 265b4c1e1fe3c3eb | design_sync_history, game_design, production_planning |
| JDG-001 | Offline | PASS | 753a0dd46c530fb2 | final_review, integrated_review, repair_reviews |
| JDG-002 | Offline | PASS | ede09f9e74f2add1 | authority_review, final_review, integrated_review, repair_reviews |
| JDG-003 | Offline | PASS | b176a064dab7c576 | final_review, integrated_review, repair_dispatch, repair_evidence, repair_reviews |
| JDG-004 | Offline | PASS | eb766f128588f848 | final_review, integrated_review, repair_convergence, repair_reviews |
| JDG-005 | Review | PASS | a86839495487a294 | final_review, integrated_review, repair_reviews |
| KNW-001 | Offline | PASS | 3105795ac36f1ae5 | asset_index, production_retention, worker_knowledge |
| KNW-002 | Offline | PASS | 87779b36d1758962 | asset_index, context_efficiency, production_retention, worker_knowledge |
| KNW-003 | Offline | PASS | d0c0611b18999ac0 | asset_authorization, asset_impact, asset_index, production_retention, worker_knowledge |
| KNW-004 | Offline | PASS | e801be32393c7698 | asset_index, asset_previews, production_retention, worker_knowledge |
| KNW-005 | Offline | PASS | 2bc60c68227bec30 | asset_index, authority_disclosure, production_retention, worker_knowledge |
| KNW-006 | Offline | PASS | 828845e73fabe44b | asset_index, cleanup_reconciliation, production_retention, retention_recovery, worker_knowledge |
| PLN-001 | Offline | PASS | aac3d015e25f07e9 | contract_compiler, production_planning |
| PLN-002 | Offline | PASS | 2bdd6a89667fde2d | contract_compiler, production_planning, production_scheduling |
| PLN-003 | Offline | PASS | 9b1a2b574e58058e | assignment_sizing, contract_compiler, production_planning, stalled_assignments |
| PLN-004 | Offline | PASS | 3d77714f6218952a | contract_compiler, contract_rehearsal, production_planning |
| PLN-005 | Offline | PASS | 4f18db682879c73d | contract_compiler, contract_rehearsal, production_planning, production_successors |
| RES-001 | Offline | PASS | 29440b9b7c9b8618 | context_efficiency, ledger_admission, ledger_reporting, ledger_restart, ledger_settlement, resource_admission |
| RES-002 | Offline | PASS | 76c6d4baf59b6f54 | context_efficiency, ledger_reporting, provider_routing, resource_admission |
| RES-003 | Offline | PASS | 42978aaac1e151a7 | compact_edits, context_efficiency, ledger_reporting, ledger_settlement, resource_admission |
| RES-004 | Offline | PASS | 8c5a547749997ad8 | context_efficiency, ledger_grants, ledger_reporting, resource_admission, successor_capacity_restart |
| RES-005 | Offline | PASS | 3fc0f2840a0920ec | context_efficiency, ledger_reporting, resource_admission |
| RES-006 | Offline | PASS | 8f63c451ffaae45c | compatibility_measurements, context_efficiency, ledger_reporting, rehearsal_costs, repair_measurements, resource_admission |
| TOL-001 | Offline | PASS | 791e1c74ee8c0af3 | creative_tools, tool_sessions |
| TOL-002 | Offline | PASS | aa3df132b18f1a2c | creative_tools, production_observation_cancel, tool_sessions |
| TOL-003 | Live | PASS | 6a9f3da878fb55c6 | creative_isolation, creative_tools, tool_sessions |
| TOL-004 | Live | PASS | 03f0f8603b41d58e | creative_observations, creative_tools, tool_sessions, unity_cli, unity_creative_tools |
| VER-001 | Offline | PASS | f579ae65bba3d160 | contract_compiler, creative_baselines, integrated_comparison, integrated_journey, production_checks |
| VER-002 | Review | PASS | d8aa062472b11e47 | creative_baselines, integrated_comparison, integrated_journey |
| VER-003 | Review | PASS | 9ddac91dedbb3664 | creative_baselines, integrated_comparison, integrated_journey |
| VER-004 | Live | PASS | d2a795681cf711bf | creative_baselines, integrated_comparison, integrated_journey |
| VER-005 | Offline | PASS | ee940ac3ef9850b0 | creative_baselines, integrated_comparison, integrated_journey, production_checks |
| VER-006 | Live | PASS | 0abd96b4346d6a02 | creative_baselines, integrated_comparison, integrated_journey |
| A1 | Live, Offline | PASS | c6b36af3c814632c | control_interfaces, control_onboarding |
| A2 | Offline | PASS | efd98929fd15bde8 | production_scheduling, production_streaming |
| A3 | Offline, Review | PASS | ea9bd17d1eddf8b5 | control_observation, production_controls, production_streaming |
| A4 | Live, Offline, Review | PASS | de5fac86667dec0f | authority_steering, production_scheduling |
| B1 | Offline, Review | PASS | 895d94a1629b7e15 | production_successors, resume_repairs |
| B2 | Offline, Review | PASS | b5a837a8366f1b6a | contract_rehearsal, playable_decisions, production_successors |
| B3 | Offline, Review | PASS | 09cd30caf311021c | dependency_reuse, production_checks |
| B4 | Offline | PASS | fbb14f198f6417bb | contract_snapshots, ledger_grants, production_successors |
| C1 | Offline | PASS | 8ebc1edfe35692c4 | repair_dispatch, repair_evidence |
| C2 | Live, Offline | PASS | cd5a316848b69999 | integrated_comparison, repair_evidence |
| C3 | Offline | PASS | cf61198f283ec51f | repair_evidence, repair_reviews, resume_repairs |
| C4 | Offline, Review | PASS | 575fb36ae46aed1b | authority_review, repair_convergence, repair_reviews |
| D1 | Offline | PASS | 339c220c32141c7e | assignment_sizing |
| D2 | Offline | PASS | c5a1f0ed3daf23de | context_efficiency, pinned_repair_targets |
| D3 | Offline | PASS | 56aca84911324ac2 | compact_edits |
| D4 | Offline | PASS | f4344c866746e80d | repair_convergence, stalled_assignments |
| E1 | Live, Offline | PASS | 1d802bc6be3243b9 | asset_authorization, production_assets |
| E2 | Live, Review | PASS | cbca4ed9f09b6ee7 | creative_baselines |
| E3 | Live, Offline | PASS | 0db00ba7e07d8c23 | character_integration, character_media, character_motion, character_preview |
| E4 | Live | PASS | 019eb09a680d41e0 | integrated_comparison |
| E5 | Live, Offline, Review | PASS | f2770cd6ba5db680 | integrated_journey, playable_decisions |
| F1 | Offline | PASS | a60571f280e84bfc | production_effect_recovery, resume_effects, resume_worker |
| F2 | Offline | PASS | 596a9f3e107ba0bb | authority_dispatch, ledger_restart, ledger_settlement |
| F3 | Live, Offline | PASS | 44e9d0218e1b7f1a | resume_authority |
| F4 | Offline | PASS | b3d0098b9e139102 | coder_extension, ledger_grants, successor_capacity_restart |
| F5 | Live, Offline | PASS | 6e47baa457513d91 | ledger_reporting |
| F6 | Live, Offline, Review | PASS | e4620280e648097e | resume_resources, windows_temp, workspaces |
| G1 | Review | PASS | efd555b1bda4c897 | framework_baseline |
| G2 | Review | PASS | 921adb91bc0b69eb | framework_baseline |
| G3 | Offline, Review | PASS | 06ecbb8919860568 | framework_compatibility |
| G4 | Offline, Review | PASS | 6206420328511aed | framework_baseline |
| H1 | Offline | PASS | 613e36a81b431e48 | authority_dispatch, framework_compatibility |
| H2 | Offline | PASS | aaaaf9cc9287007e | resume_milestone, resume_worker |
| H3 | Live, Offline | PASS | 2b7e8972e8c6848a | unity_cli, unity_creative_tools |
| I1 | Offline | PASS | 5a49aa405341f639 | framework_compatibility, resume_compatibility |
| I2 | Offline | PASS | 48ca7bc2831eab62 | framework_compatibility |
| I3 | Offline, Review | PASS | acd14aaaf3b1bf24 | delivery_archive, framework_compatibility |
| J1 | Offline | PASS | 5bafaf44c4c9d176 | compatibility_measurements, framework_compatibility |
| J2 | Offline, Review | PASS | bec897512a38459a | ledger_reporting, rehearsal_costs |
| J3 | Offline | PASS | 5121cb19d743229a | context_efficiency, repair_measurements |
| J4 | Live, Offline, Review | PASS | f4fdc340675aeb75 | final_review, rehearsal_costs, rehearsal_journey |

### Task 5.4 completed — owner acceptance

On 2026-12-30 the owner selected “Accept this exact M10 assessment” after reviewing the scope, limitations and report identity. Recorded at 06:53:58 UTC. This completes the M10 Apply decision for framework readiness within the documented synthetic Windows study only. It does not grant feature approval, delivery, merge, push or release authority. Earlier gameplay, visual and ARC-003 decisions remain separate.

- Accepted assessment SHA-256 — `28692516e017114209f39ab1e182c4004f90b08fb79df8ec0244573d82c27adc`
- Redacted pre-decision view SHA-256 — `706b1e4259ffd7ae3d9c52a00a26b217c50d908891dd2e4175abf925be917816`
- Separate private owner54.json receipt SHA-256 — `2040069afb42fb27fadf9e056b1115115dc58f09982a3d2133102f6aab8c0411`

The v52 interpreter ran python -B ../e53/assess53.py before presentation (exit 0). All 122 outcomes and evidence prefixes agreed with the redacted view and published table. After the owner decision a private Python -B invocation reopened the assessment and called scripts/production_rehearsal.py assess with an exact-digest decision callback (exit 0). One positive decision, accepted true. Post-decision matrix, lineage, ledger and report checks reproduced the same assessment. The original preview retains its pending label as historical evidence. This entry and separate receipt record the subsequent decision.

Scope includes the limitations in 5.3, including unavailable cost and quota telemetry and the unexplained intermittent Windows guard error. The 240 frozen files, source, HEAD, index and ledger c8bd4d40 matched before recording. All 18 existing charges remain intact, with zero additional calls or holds. Framework OpenSpec Verify, sync and archive remain separate.

## OpenSpec Verify — 2026-12-30

**Ready to archive.** No critical issues, warnings or suggestions within the approved scope. The limitations recorded in tasks 5.3 and 5.4 still apply.

**Completeness.** All five Superpowers artifacts and 27 tasks are complete. Rechecked all 122 outcomes and evidence prefixes against the exact assessment and separate owner receipt above. The ledger digest remains c8bd4d40 with all 18 charges. No new model or production runs.

**Correctness.** Reviewed all six requirements and twelve scenarios against src/unity_coder/core/rehearsal.py, scripts/production_rehearsal.py and the following evidence. Test names below refer to tests/test_<name>.py.

| Requirement | Checks and evidence |
| --- | --- |
| Full matrix | inventory and coverage reject broken links and stale or missing observations. rehearsal_matrix and assessment_evidence cover failure and decision boundaries. See 5.3. |
| Matched workloads | compare, check_repair and assess enforce equivalent pairs and reference measurements. repair_measurements and compatibility_measurements exercise altered results, units and pins. See 5.1. |
| Consumption | reconcile retains failed attempts and unresolved holds and guards the zero denominator. rehearsal_costs and successor_feature_binding cover accounting and attribution. See 5.3 for unavailable metrics. |
| Resume and revise | journey checks settled checkpoint equality and successor identity. production_successors and rehearsal_journey cover refusal, recovery and drift. See 4.3–4.6 for the actual restart and revisions. |
| Isolated delivery | reopen and journey check proof, observed completion and one matching receipt. successor_assessment and rehearsal_journey cover changed links. See 4.7–4.8 for fresh-process confirmation. |
| Readiness | assess and accepted_report require current evidence and the exact owner decision. assessment_evidence covers drift and refusal. The receipt grants no operational authority. |

**Coherence.** The five design decisions remain consistent with the implementation. Offline measurements and live evidence are reported separately. Private records stay outside the framework. Rechecked source, 240 frozen files and task 5.2 log digests for the 1828-pass suite and 13-node graph. Only the checklist and this log differed from the 5.2 inventory. Reran the nine suites above using the same frozen environment with python -B -m pytest -q -p no:cacheprovider and a private temporary root. All 223 passed. Strict change validation, all 27 pre-sync OpenSpec items and git diff --check passed.
