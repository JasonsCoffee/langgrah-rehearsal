# Compile production contracts — M05 Apply

## Baseline

Private inventories of HEAD, index entries and all pending paths and hashes for 17 worktrees matched the proposal handoff. M05 is on codex/synchronize-game-design at d1a4a77a177c820ded705f6ef06024d29d6e48b1 with the pending GDM work, correction and collection fix. These uncommitted inputs are part of the baseline.

Offline uv sync --frozen checked 93 packages. uv run pytest -q tests/test_game_design.py tests/test_design_sync_history.py tests/test_contracts.py tests/test_cycle_transition.py tests/test_ledger_grants.py tests/test_verification.py passed 102 tests. Both exited 0.

## Frozen comparison protocol

Fixtures use an isolated demo Harness and the existing tests/fixtures/game_design brief and decisions. Independent expectations map play and bonus to demo:1 and demo:2. A supplies B and C, F to G costs seven duration units, D changes only layout, G integrates and H independently authors checks. Hash real prior fixture outputs during the rehearsal and compare the stored expectations for A–H.

J1–J4 reference at the recorded baseline uses the same fixture counts, synthetic models, local fake tools, fixed clock, no cache, policy, input bytes and V1–V7 obligations for both runs. One deterministic sample per case. Simulated input/output totals for clean 60/35, local diagnostic 90/50, oversized 0/0, interrupted 200/100 reserved, visual revision 120/70. The unbounded comparison trace includes three identical stalled requests at 180/105. The policy stops after two, with protected review capacity. Include failed attempts and holds. No live quota, provider cost, elapsed provider time, accepted feature rate or monetary savings inferred.

## Frozen scenario map

| Scenario | Primary tests |
| --- | --- |
| Register a synthetic discipline | test_specialist_resolution |
| Isolate unavailable or ambiguous matches | test_specialist_resolution |
| Share a foundation | test_journey_shared |
| Reject untraceable work | test_journey_denials |
| Prepare parallel work | test_journey_shared |
| Reject unsafe integration | test_journey_denials |
| Distinguish local and excessive demand | test_local_and_split and test_dimension |
| Stop repeated truncation | test_bounded_repair |
| Reproduce and load | test_canonical_round_trip |
| Refuse incomplete or altered inputs | test_missing_grant, test_changed_bundle and test_missing_checks_or_unsafe_output |
| Classify the intervention | test_compatibility_classify |
| Reuse selectively | test_compatibility_closure and test_contract_rehearsal |
| Widen uncertain impact | test_compatibility_closure |
| Recover one authorized transition | test_compatibility_recovery |
| Deny invalid successors | test_revision_refusal and test_compatibility_recovery |
| Inspect the frozen plan | test_freeze and test_missing_grant |
| Reject altered verification | test_freeze and test_changed_bundle |
| Aggregate mixed verdicts | test_blocking |
| Preserve an authorized alternative | test_authorized_exclusion_and_manual |
| Recheck before acceptance | test_repair_and_final and test_contract_rehearsal |

## RED and freeze

uv run pytest -q tests/test_production_planning.py tests/test_assignment_sizing.py tests/test_contract_compiler.py tests/test_production_checks.py tests/test_production_successors.py tests/test_contract_rehearsal.py --tb=short exited 1 before implementation. All 52 failed with missing production interfaces (1 registry, 11 graph, 9 sizing, 19 compiler, 9 checks, 3 successors). No collection or setup errors. The cause was absence of the six proposed modules.

All 159 tracked and nonignored untracked test files were frozen together. Sorted SHA-256, two spaces, relative slash path, LF per record. Complete manifest SHA-256 ebcfaed3f790ffb63c8c2870b8575428bf6d5237053d1a1c379cced3cd605001. Recomputed before implementation and subsequent edits. New cycle input pins follow.

- f95499cb46e0a0e50807dd2b579ba080e454c260689d9387e3f2e94c729413c5  tests/fixtures/production_contracts/checks.json
- c3da967db85508b696b7f02dce185ae7a586d6c8500bcddde6debee056b7d980  tests/fixtures/production_contracts/journeys.json
- aa2a2bcf466ad22266b972f9e2d533fc1cc2c9f6cf63051b9459e79024f1dcf9  tests/fixtures/production_contracts/policy.json
- c12b039fdc069d0243424b73b1acb5e3d50864f1bbf4cc8fb2375ac6901139cd  tests/fixtures/production_contracts/successor.json
- 450935ffbaed12a3a3cddd670d84fcbd5fc8f28b748a6d353bef39073061c7b1  tests/production_fixture.py
- 668ed1c5948fb3a500b1ebfac71aecc5703311adf22bd9f88a46c1bafc7b783a  tests/test_assignment_sizing.py
- b30c2fd626602eccabb106f5ea56b22aca3289d74eeb741836ef6dbb056d5ce9  tests/test_contract_compiler.py
- 3a527129e1be576f912318a045c2f7e1e3cb04a25e7381d765bb1299a126714c  tests/test_contract_rehearsal.py
- 4a5e3474921effa1f39720debd85441382f304e367e68cf20f2273038d8184b6  tests/test_production_checks.py
- 37e79b49bc6b76f6eb72aa4c981a12d9be57cf11f13d6df789a509800b46594a  tests/test_production_planning.py
- 80e68b443ad66fb395b707162d6cd42a2e2d36d2fbf7851eea4021cae8df11e1  tests/test_production_successors.py

## Specialist resolution and fixture diagnostic

uv run pytest -q tests/test_production_planning.py -k specialist --tb=short passed 1 (exit 0). uv run pytest -q tests/test_production_planning.py -k journey --tb=short exited 1 with 11 setup errors. The earlier missing graph import masked an omitted keyword-only sources mapping in tests/production_fixture.py. The graph was never reached. Return the helper to planning for correction. No assertion or runtime API change is needed.

## Authorized fixture correction

Owner authorized only the synthetic helper correction. Passed brief-v1.bin and owner-d1.bin as the explicit source mapping to discover_context. Disposable setup and context.validate passed with two tasks and two pinned sources. No assertion, API or other test change. Compared all 159 entries to the previous manifest and refroze before resuming.

- 7710367daaaf99a4dddc0aaa19c8081c37f9429cfc1b438483bd6a11fb43d285  tests/production_fixture.py
- Updated manifest SHA-256 982041487775fb27158331a1258556d521626ec3fab243220136d7baac670c1f

## Graph and sizing

All focused pytest commands use uv run pytest -q with --tb=short. After refreeze tests/test_production_planning.py -k journey exited 1 with ten denials passing and one positive failure. Shared G legitimately needs B and C, while each journey owns only one of those branches. Restricted journey traversal to its feature, retaining global dependency validation. Rerun 11 passed, full tests/test_production_planning.py 12 passed. tests/test_assignment_sizing.py 9 passed. All reruns exited 0.

J comparison on pinned synthetic counts, one sample per trace. Offline assessment replay exited 0. Clean 1 call 60/35, diagnostic 2 calls 90/50, oversized 0, interrupted 1 hold 200/100, visual 2 calls 120/70. Same totals as baseline in each. Stalled repair stopped after two failed requests at 120/70 against a scripted three-request 180/105 reference. No candidate loss or ceiling increase. Review reserve and required checks unchanged. Simulated counts only, no live requests or accepted products. Variance unavailable with one sample. The reference describes an unbounded synthetic trace, not measured historical provider performance.

## Bundle and gate evidence

uv run pytest -q with --tb=short passed tests/test_contract_compiler.py -k canonical (1), tests/test_production_checks.py -k freeze (1), tests/test_contract_compiler.py (18) and tests/test_production_checks.py (8), all exit 0. Two roots and reversed declaration order produced equal plan, export and runtime bytes. Legacy load succeeded. Rejected missing grants, unavailable resolution, changed documents, future, truncated and missing bytes. Verified frozen policy, mixed verdicts, preserved automation evidence and distinct final human decisions.

## Successor evidence

uv run pytest -q with --tb=short passed tests/test_production_successors.py -k compatibility (3), tests/test_production_successors.py tests/test_cycle_transition.py tests/test_ledger_grants.py (17), and tests/test_contract_rehearsal.py -s (1), exit 0. Actual BudgetLedger with input limit 1000 at feature level retained 8 consumed, 4 unknown and 988 remaining. The synthetic window illustrated 96 available out of 100 with a 120 parent bound and 50,000 output ceiling. Both clean execution and interruption after ledger update followed by two resumes yielded the same invocation identity, operations and one version 2 transition. No live grant renewal.

## GREEN and refactoring

uv run pytest -q tests/test_production_planning.py tests/test_assignment_sizing.py tests/test_contract_compiler.py tests/test_production_checks.py tests/test_production_successors.py tests/test_contract_rehearsal.py --tb=short passed 52 before and 52 after refactoring (exit 0). SHA-256 manifest 982041487775fb27158331a1258556d521626ec3fab243220136d7baac670c1f unchanged. Refactoring separated capacity validation, normalized unordered feature membership, detected duplicate asset producers, verified the version and predecessor chain and bound simulation receipts to the authorized grant.

## Inline specification self-review

All 20 mapped scenarios passed in both focused GREEN runs. The following outcomes use synthetic evidence and no live credentials.

| Scope | Observed result |
| --- | --- |
| ARC-002 | External descriptors resolve three versioned roles. Duplicate worker registration affects only the target discipline. Wrong version, operation, format and hook are denied. |
| GDM-001–005 | Original nine controls and ten corrective cases passed at baseline. The composed rehearsal rejects work after the partial-then-removed bonus. Prior GDM-003 owner review remains scoped to synthetic conflict behavior. |
| PLN-001/002 | Journey, integration, scope and ownership controls passed. A is shared, E and F can proceed in parallel and G waits for both. |
| PLN-003, D1/D4 | One small simulated dispatch, no oversized send, separate split responsibilities and a stopped third attempt for both truncation and no progress. |
| PLN-004 | Independent generations and reversed declarations match. Plan, exported specification and version 1 contract are bound together and loaded with frozen tests, trace and grants. |
| PLN-005, B1–B3 | Wrong value stays in repair, termination uses recovery and frozen changes require revision. D revised, G reintegrated and H evidence renewed. Missing and changed A pins widened impact to consumers. No prior human evidence accepted on the successor. |
| B4 | Existing cycle transition restored after interruption, prior accounting retained and the explicitly authorized simulated window replayed. Skips, wrong predecessors, unresolved workers and unauthorized changes denied. |
| VER-001/005 | Independent identity and model checks, V1–V7 coverage, frozen digests, required host attestations and exact candidate verdicts enforced. Missing and failed checks block. An allowed manual alternative preserves the original inconclusive evidence. Targeted checks cannot grant final approval. |

Review scope is the offline compiler boundary. Confirmation of real actors, signed grants, applicable RED evidence, tool availability and actual evidence quality remains the trusted host's job. The compiler does not run production tools or grant human decisions.

## Inline quality self-review

Reviewed all six modules against the runtime boundary and production contract guide. A disposable synthetic verifier returning only an error initially allowed seven observer events. Recorded stalls were also missing from compiler preflight. Required a matching offline echo or explicit passing receipt, rejected errors and fed the assignment history into sizing and total capacity without changing frozen cycle identity. Repeated the same probes with zero events on error, no-progress denial on two stalls, and identical admission hash after one ordinary repair. Current root confinement is checked before publication in addition to the temporary loader. No new dependencies, global route changes or production assertion changes.

After corrections the six-module command above passed 52 again (exit 0). uv run pytest -q tests/test_contract_rehearsal.py -s passed 1 (exit 0). A separate Python probe used the frozen behavioral check against an empty synthetic journey set before granting RED and the complete synthetic set afterwards. Only behavior blocked the empty baseline. Both journeys met the synthetic criterion. Candidate IDs were SHA-256 of sorted journey IDs encoded as JSON. All other results were synthetic receipts. No actual game acceptance implied.

## Final source-to-check trace and successor report

- Original brief v1 166c6ec821b0b42e0abdf29709887411fb59378acdb7bf7f79208a11de30119b. Decision 7e70984c720d7c826841cb1ceefe084d41f17f3be54ade0c0437c7ff0170c0e2.
- play → demo:1 → A, B, D, E, F, G, H. bonus → demo:2 → A, C, D, E, F, G, H. The typed graph binds outputs to these units. Both require inputs, structure, behavior, motion, creative, integration, human-behavior and human-visual evidence. The synthetic host pins illustration version 1 with compose, layout-v1 and inspect. Critical path F → G.
- Plan 24212c6a6bf053ad43bf87046854e0c08df1632d7da46a55a2ff5d4624879b03. Frozen checks dd088ba3735263c9f71539c73c6c134b8ece24ac6d22964e21772740ab3c68dd. Initial runtime contract 545c6021acfd0383a180f0d35903ab210cd466aaec7634d42f62c80ac59857bf.
- Bundle v1 cbb1c9fa56331f138820fb8fd538ccfbd3200d5a309d365fd8e937cd7ed2fc55. Bundle v2 6881b89eec65e9c0b943f1940adb79dad0efbb781ccfcc27fe42e6cc688a940b. The layout instruction changed. Only D and G were sent to offline handlers. These fixture digests identify prior synthetic outputs, not new post-repair evidence.

| Unit | Action | Reason | Prior output SHA-256 |
| --- | --- | --- | --- |
| A | preserve | compatible pins and output | 466112d72ef8a65cb0597abd2e81c5e766252037967915dda6cf30378484841c |
| B | preserve | compatible pins and output | 1cd93074becd9b79e43298c875a4a8d2396e8bd5883f1b074efdfa10f1b8b017 |
| C | preserve | compatible pins and output | 1297eed79abcfc60a83dea608fcdb7ae246ef56b48d525893295e09e171ae12d |
| D | revise | assignment or interface changed | 63c1299ae290c7f421e1686befe6d4d95f0d6ccbd21db9a6154c06ee2e3db40e |
| E | preserve | compatible pins and output | b75268b170d37c9fc18c2b9a4748c198d049ef4ad049293009cfe6833400f29a |
| F | preserve | compatible pins and output | fb4feed339b0a263da61dc5cd446d25808649ba26c03c0a4cf76f2d2f6dc9c2c |
| G | reintegrate | affected dependencies D | a221e0ac443e48e95fbdfe2170843542f562fcb066830b2a3d7d7b1e602b6b30 |
| H | recheck | renew evidence for changed candidate | b70a1768fa20c54e950a126a126167e0ba451551c25b717be52e837e5f9f048c |

## Integration and M05 disposition

Python 3.12.16. Commands exited 0.

- uv sync --frozen checked 93 packages. Offline uv run pytest -q passed 1,110 in 891.98 seconds, no warnings. Credentials filtered, no live provider or Unity required.
- With PYTHONUTF8=1, uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <ephemeral> listed unity_coder via POST /assistants/search (HTTP 200). The probe closed its own listener and checked shutdown.
- pnpm exec openspec validate compile-production-contracts --strict and git diff --check passed. Checked final line endings and trailing whitespace in all 15 pending M05 source and guide files. The 159-file test manifest matched the authorized refreeze. Only this report and task ticks changed since the tested candidate inventory.
- All 16 other worktrees matched initial HEAD, index and pending file inventories. The M05 HEAD and index are unchanged. The only pre-existing paths edited during compiler Apply were the documentation index (added one link) and the compiler checklist. Earlier GDM edits, archived changes and warning fix remain intact.

H1–H3 evidence includes offline negative cases, lease and restart controls, pinned dependencies and graph discovery. For I1–I3 the guide records legacy/current compatibility, future and corrupt input denial and historical revalidation. No in-place migration introduced. Older immutable snapshots stayed readable on separate roots. J1–J4 results are synthetic assessments above, with no real efficiency claim.

All planned M05 offline Apply criteria met. No active D-33 renewal, actual provider or creative-tool verification, real product acceptance, scheduling, delivery, merge or release is claimed. OpenSpec Verify, sync, archive and Git publication remain separate.

### Pending source and guide SHA-256

- 7c3aed8c8e42303bf6b2dfea81007b5898e88c8d62a11201b86579022688e882 docs/README.md
- 7d98a3cf845b7903e8e2f1b513e65645a89fe287a034e514f098f6014e2417b0 docs/game-design-model.md
- 72c0cd015274c767046b2ec50f15f014593e0d888b553a2c72ba289a419eaffd docs/production-contracts.md
- 87d6b85ed14197e60f5464e9f84d19962e4d33a3601d6e13d240b59e114910c2 src/unity_coder/core/assignment_sizing.py
- ab614e3e5b52714428d30d175243044d17fa2693485f13e6447d592d5c8163cb src/unity_coder/core/contract_compiler.py
- 897d65e2bf644af9088ee1f86b35f2a267627a4d85effc7c04dd113c2de442c4 src/unity_coder/core/design_decisions.py
- 5c47350dc783e90077b5d1f56a0d187500a5eea1bf2b288d953668f4ba11b913 src/unity_coder/core/design_intent.py
- a90e5119dc40b65cb89ac34776add0aa581d97bcbea3f251fbd6ac846ffd1b65 src/unity_coder/core/design_scope.py
- 4a6bd91b82a31ce108cdefab961afc0897070e8e1364f623b70e738a859d77f6 src/unity_coder/core/design_sources.py
- 788d01f2c9b61c583c14c31269ecbc29f82633fe4867532c515a482bc23e5b46 src/unity_coder/core/design_sync.py
- bd96b8a9194fd81cd317b669fc6d003eed9e933a1606ad3118917e647dea10c1 src/unity_coder/core/evidence.py
- 211cd9415530db72f0efde207be3ffad1a48b08cad91506ec33182ad20564b6c src/unity_coder/core/production_checks.py
- 89df0485d7cbcda5d1fe805b9f2b1d9e259f9f2659fb9d43d08b69bc5b80b343 src/unity_coder/core/production_graph.py
- 8782401554e9d7096f08e7d15dc889045165817817bb3931d2b67f5c0a9d8556 src/unity_coder/core/production_successors.py
- 8f47627d1116592d1caba2b0632478ac4972231a68702189bcba02310d0915bc src/unity_coder/core/specialists.py
