# W1 Apply verification

## 1.1 Preservation

Read the archived M11.1 warning and current proposal. Private pre-edit inventory covers all 24 checkouts, HEADs, index entries, status and pending file hashes. Saved a private script copy SHA-256 502a9c5068ca523da1c416e0fd4afd3b757c4d38038b25e76c84c7a64c4c307b. Get-FileHash verified both test modules against the archived freeze. No pending work imported.

## 1.2–1.4 RED and frozen tests

uv run --frozen --offline pytest -q tests/test_release_blockers.py --tb=short --basetemp ../w1apply/red exited 1 with 10 failed and 1 passed. The independent main and stable cases returned remote-ref-drift instead of remote-ref-drift-main and remote-ref-drift-default. Registration, concurrent drift and readback lost the expected checkout ID suffix. Owner and inspection cases already passed. Observed exit 2 for the CLI denials. Aggregate comparisons lose the mismatched key and the registration check runs before identity is derived.

Frozen before production edits by Get-FileHash. Synthetic fixtures reside in these modules.

- tests/test_release_blockers.py SHA-256 0cd5a7fed69fc4c50b5e531c2ad6dc2124446e5facfd18e186951ab0d2a069d5
- tests/test_release_baseline.py SHA-256 cb0f2a2dfa393243eb621cf2f7a31b3355683579c43ce541732391383974bcad
- tests/test_release_identity.py SHA-256 9be7b12d9ec030ca348255640b231cfe3b0b88c980dfb6ebc6277554ab10635b

## 2.1 Ref attribution

uv run --frozen --offline pytest -q tests/test_release_blockers.py -k ref --tb=short --basetemp ../w1apply/refs exited 0. Seven passed. Distinct fixed roles, missing and duplicate observations, shared default, reordered conflicts, untrusted data, disconnected history and a second-pass mismatch were checked.

## 2.2 Checkout attribution

uv run --frozen --offline pytest -q tests/test_release_blockers.py -k checkout --tb=short --basetemp ../w1apply/checkout exited 0. Four passed. Two unavailable checkout IDs, owner and inspection failures, concurrent drift order, changed readback and wrong pin covered.

## 2.3–2.4 GREEN and operator guidance

uv run --frozen --offline pytest -q tests/test_release_blockers.py --tb=short --basetemp ../w1apply/green exited 0 with 11 passes. Extracted the ancestor check to distinguish disjoint history from Git errors and tightened malformed-observation fallback. Repeated with --basetemp ../w1apply/after, exit 0, 11 passed.

Private Python -B interoperability probe used tests/test_release_baseline.py Study. Each writer ran python -B <script> capture --repo <fixture> --policy <policy> --out <new-record>. The other ran python -B <script> check with identical options and --pin <writer-digest>. Old 6f3cc273d51f and new 2fe61048fa24 both returned eligible and cross-checked with exit 0. Removing only the observed timestamp yielded equal records. Earlier CLI emitted remote-ref-drift in both fault cases. Corrected CLI returned remote-ref-drift-main and remote-ref-drift-default respectively, exit 2 and no manifest. Git state unchanged. Updated docs/release-baseline.md to match the exercised reason forms and explain fallback and redaction.

## 3.1 Specification compliance self-review

Reviewed the two modified release-baseline requirements before quality review. Scenario mapping in spec order follows.

| Scenario | Evidence |
| --- | --- |
| Related tips | test_refs_custody_round_trip and bidirectional readback preserve ref and delta evidence. |
| Remote uncertainty or divergence | test_refs_stale_missing_and_divergent, test_ref_shared_default_and_disconnected_history and test_ref_second_pass retain denial. |
| Independent ref failures | test_ref_individual and test_ref_observation_order_and_privacy distinguish main, default, symbolic HEAD, M10 and audit. |
| Multiple or untrusted remote observations | Duplicate, reordered and malformed rows in test_ref_observation_order_and_privacy preserve exact comparison and avoid raw values. |
| Separate work in progress | test_refs_custody_round_trip and the interoperability probe preserve staged, working and untracked state. |
| Unresolved checkout | test_custody_missing_and_drift and test_checkout_owner_and_inspection identify custody failures. |
| Distinct unresolved checkouts | test_checkout_unavailable and test_checkout_deterministic_drift exercise distinct IDs and deterministic priority. |
| Changed checkout on independent readback | test_checkout_independent_readback verifies correct attribution, wrong pin precedence and unchanged earlier record. |

## 3.2 Code quality self-review

Inspected scripts/release_baseline.py against the private pre-edit copy. Exact row equality still detects multiplicity. Unequal checkout lists still block, including reorder-only differences. The checker still requires the independently supplied pin and exact canonical bytes. A reason never confers eligibility. IDs are derived from local canonical names. Registered inputs, policy and pinned data stay private.

Found a consistency gap during review. The initial collision fallback covered drift but did not cover registration or ownership. Applied a common suffix check without changing success output. A private Python -B probe with a constant checkout ID verified stage-only denial for ambiguous paths and an untrusted supplied ID was not reflected. Exit 0. Repeated the two-way Study probe on the final script. Old and new captures 3aa014db8173 and f00c973989dd both verified under the other reader. Only timestamps differed. Both failure cases remained blocked and Git state matched. No independent reviewer or live origin was used.

## 3.3–3.4 Final verification

- uv run --frozen --offline pytest -q tests/test_release_blockers.py tests/test_release_baseline.py tests/test_release_identity.py tests/test_framework_baseline.py tests/test_framework_compatibility.py --tb=short --basetemp ../w1apply/final exited 0 with 36 passed in 147.57 seconds. All three release module hashes matched their freeze.
- pnpm exec openspec validate identify-baseline-blockers --strict, pnpm exec openspec validate --all --strict and git diff --check exited 0. All 29 OpenSpec items passed. Inspected untracked files separately. Private inventory comparison confirmed 24 worktrees with only five expected file changes in M11. The original archive, capability spec and unrelated pending edits are unchanged.
- Final scripts/release_baseline.py SHA-256 87516d0759e8ad2bb412dbe25d506a3cbbc21d9ce32787723da84ac9ca8e07f9.

All eight scenarios covered. W1 addressed in Apply. The original warning remains part of the archived historical review. This is a tooling-only correction. No new live baseline, full framework qualification, promotion, spending, Unity run or delivery is claimed. OpenSpec Verify and any sync or archive remain separate.

## OpenSpec Verify — 2026-12-30

**W1 resolved. Ready for archive.** No critical issues, warnings or suggestions. The earlier report remains a historical record of the original defect.

**Completeness.** All five Superpowers artifacts and 12 tasks complete. Reviewed both modified requirements and eight scenarios against the current scripts/release_baseline.py, docs/release-baseline.md and the scenario map in section 3.1. The script digest and all three test hashes match Apply.

**Correctness.** Repeated the five-suite command from section 3.3 with --basetemp ../w1verify/run. All 36 tests passed, exit 0. Strict validation passed for the active change and all 29 pre-sync items.

- Pin the handoff and observed branches. Related tips and unchanged Git state passed. The targeted tests cover divergence, missing observations, duplicate rows, hostile input and deterministic priority. A separate local Study probe repeated the reported W1 faults. The original script returned remote-ref-drift for both main and stable. The corrected tool returned remote-ref-drift-main and remote-ref-drift-default. Changing symbolic HEAD separately returned remote-ref-drift-head. All denials exited 2 without a new manifest.
- Account for every checkout. Staged, working and untracked data remained distinct. Tests identified different unavailable registrations, owner failures, inspection errors and simultaneous changes. Fresh-process readback of a pre-correction record after a change to one detached checkout reported manifest-drift with exactly its expected 16-character ID. The original record survived unchanged. Wrong pin, supplied identifier and simulated ID collision controls preserved safe denial.

**Coherence.** Checked branch_roles, ref_failure, lineage, registered, custody, checkout_failure and readback_failure. Raw observations are compared before diagnosis. Checkout identity is derived locally. The CLI retains the blocked envelope and emits no raw paths or stderr in the exercised cases. In the private Python -B probe the old and new writers produced records f4c74c6de6ec and 19a90ce57498. Both readers accepted the other writer's record with the retained digest. The decoded records matched except for observation time. No schema migration or action authority was introduced.

This was offline verification of a maintainer tool. No new live observation, release qualification or approval is implied.

### Sync validation

The first merged version passed ordinary spec validation but strict validation flagged two paragraphs over 500 characters. Shortened only the added clauses in the delta and main spec. Kept each original requirement sentence, every scenario, deterministic failure attribution, privacy and the stage fallback. No executable or test changes.
