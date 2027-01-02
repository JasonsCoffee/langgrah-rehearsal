# Apply verification — diagnose-baseline-probes

## Scope and review

M11.3 tooling correction on 85a4a3d. Both reviews were performed inline by the implementer. No independent review or qualification decision is implied.

1. **Specification compliance.** Checked the two release-baseline requirements before quality review. Timeout classification follows TimeoutExpired, never a duration comparison. Launch, access, exit, decoding, policy and Git failures are distinct. Existing specific Blocked responses take precedence. Study.run retains a caller-selected private record for each fixture invocation. Existing output, linked paths, checkout targets and write interruption block. Successful fresh readback preserves the original manifest pin without a diagnostic flag. Windows wrapper evidence is recorded separately below.
2. **Code quality.** Checked operation nesting, early failures, close-before-publication, exception propagation, exclusive create and redaction. Found and corrected nested Git attribution and a parser regression rejecting the standard uv prefix. Added checks for redirected parents and Windows path aliases. Optional absence is identified explicitly in private records. The private directory must remain operator-controlled throughout use. A crash can leave an incomplete start. No claim of durability under power loss. A closed journal cannot certify the subsequent publication. Check the process result and manifest separately.

## Freeze and preservation

The owner approved the Study.run setup exception, new regression cases and reviewed inventory binding. The three added setup lines generate and supply a unique diagnostic filename. Removing this insertion in memory reproduced the predecessor bytes. No assertion, existing ID, negative control, cost, worker policy or deadline changed. All 210 original module ID digests remain identical. The 251-file inventory grew to 252. Stale and altered in-memory inventories raised inventory drift. The intact runner inputs passed.

| SHA-256 subject | Digest |
|---|---|
| Previous tests/test_release_baseline.py | cb0f2a2dfa393243eb621cf2f7a31b3355683579c43ce541732391383974bcad |
| Frozen tests/test_release_baseline.py | bf346ebbe04f2c541dd33047afb9fcb5401ffaff31fa77479b399328b0d3a3c1 |
| Frozen tests/test_release_probe_diagnostics.py | ea6572e4899b97afffe28eb50c001ca1a30f8422144c5e9ee66d43bac3f7a93e |
| Private sorted JSON hash map of all 225 Python files under tests plus conftest.py | bbd43b3503ecdcdaabe49fb2d58ebd63c0ebf8070510a9ea2ab08baf48e01b6a |
| Previous runner manifest pin | da369c72ef80f1b784034f805bbc755e4ec6a98eae956926f0bda86905d30a6f |
| Revised runner manifest pin | f2c797927fa5e5a8e490c7e8f567a406a250c00b31beeafa6f5c6ab996a60813 |
| Final scripts/release_baseline.py | 416af3d5fe94c6788e473d32ed45962c1b8ee80eab650888baaac61fe843d2f4 |

The first inventory precondition correctly stopped before writing because the historical JSON mixes line endings. Applied only the two reviewed lines. Checked HEAD, staged entries, the eight unrelated pending files, 15 evidence and report files and 214 indexed execution records against the private pre-edit snapshot. No historical records were rewritten.

## Offline checks

Windows, existing M11 Python 3.12 environment selected by UV_PROJECT_ENVIRONMENT, UV_OFFLINE=1, plugin autoload disabled, no Unity or external service required. Each pytest command used a fresh private base directory. Commands below use operator variables for those paths.

- Before editing production code, injected timeout, nonzero subprocess exit, denied access, missing file and value errors into the old handler. All five returned the same generic reason with exit 2. This confirms diagnostic loss only.
- `uv run --offline --no-sync pytest -q tests/test_release_probe_diagnostics.py -p no:cacheprovider --basetemp "$z/red" --tb=short` exited 1 with 10 failed and one passed. The missing safe reasons and unrecognized flag produced the intended failures. RED log SHA-256 f33fc45c7abf2a72625c64f15e2949d1feb5ede8f28e16f0f28643c5936e503f.
- Repeated with base names green, refined, green2 and review. Exit codes 0, 1, 0 and 0. Initial GREEN passed 11. Refinement exposed one uv parsing regression. Corrected production parsing only, then rechecked all 11 after quality review.
- Executed the capture and check commands in docs/release-baseline.md with a disposable Study and independent journal paths. Both exited 0 with identical eligibility pins and 122 journal events each.
- `uv run --offline --no-sync pytest -q tests/test_release_probe_diagnostics.py tests/test_release_baseline.py tests/test_release_identity.py tests/test_release_blockers.py tests/test_framework_test_execution.py tests/test_framework_test_budget.py -p no:cacheprovider --basetemp "$z/suite" --tb=short` exited 0. All 56 passed in 137.77 seconds. The original inventory case retained 12 separate records including ten expected rejections and successful readback. Log SHA-256 3905b111a4dac4d73aa53f60ccd9bb1c56b3428b24da07d5b15bfc74f32631ca.

## Windows control and final checks

`& $python -I -B "$z/windows_control.py"` exited 0. Private harness SHA-256 acf2c9a77d3aeb1edf1ca69d762d66087e837b0ed714c7d728493b309760b2e8. In a disposable Study, the command wrapper invoked Node with short and delayed timers in separate directories. One start and end pair per pnpm probe, empty stderr, no private root in the response or log, both children confirmed exited. The fast child ran 114 ms, the probe took 0.25 s and capture exited 0 in 3.062 s. The delayed child ran 17,010 ms. The 15 s deadline produced TimeoutExpired after 17.14 s and capture exited 2 in 18.344 s with version-pnpm-timeout and no manifest. Log SHA-256 89d88a184c257eea883ac7a8654681edb11b24c29af75a6078ed3ebbe57db5b5.

- `pnpm exec openspec validate diagnose-baseline-probes --strict` exited 0.
- `pnpm exec openspec validate --all --strict` exited 0, 31 passed.
- `git diff --check` exited 0. Also checked new planning and test files for trailing whitespace.

All six corrective scenarios are covered. No full qualification suite, graph service, host B replay or new acceptance decision was performed. The historical host B exception remains unresolved. The wrapper control demonstrates a possible timing mechanism only. Keep M11.3 and sections 4 and 5 on hold. A changed candidate requires a separate review, fresh pins, new authorization and independent measurements.

## OpenSpec Verify — 2027-01-02

| Dimension | Finding |
| --- | --- |
| Completeness | Superpowers reports 5/5 artifacts and 13/13 tracked tasks. The single release-baseline delta adds two requirements. |
| Correctness | Both requirements mapped and all six scenarios covered. No removals or renames. |
| Coherence | Stage-specific attribution, private timing and fixture integration follow the design. The CLI keeps existing response shapes, the prior specific reasons and the blocking checks. No runtime contract or adapter changes. |

Reviewed the observed behavior and source independently of task status. This was an inline maintainer review. No critical issues, warnings, suggestions or skipped applicable checks. Ready to archive within this tooling scope.

- **Timeout and other failures.** In scripts/release_baseline.py, category, Journal.operation, environment and execute preserve the innermost attribution and allow specific handlers to take precedence. Verified retained wrapper records against the control output. The delayed probe returned one timeout after 17.14 seconds and left no manifest. The fast control published. Fresh check-mode injections of TimeoutExpired, CalledProcessError and PermissionError into the pnpm command each produced the expected distinct reason, exit 2, one call at the 15-second limit, no stderr or sentinel leakage and identical original manifest bytes.
- **Compatibility.** Verified the recorded 56-test log digest and the frozen source and test pins. The release blocker and identity modules cover existing reasons and tamper checks. Rechecked optional absence and fresh-process identity with and without recording.
- **Private evidence.** Journal.open, emit and close check placement, exclusive creation, write completion and closure before publication. Tests use a real Study subprocess, redirects, collisions, interrupted recording and independent readback. A journal alone cannot establish publication.
- **Fresh checks.** Repeated `uv run --offline --no-sync pytest -q tests/test_release_probe_diagnostics.py -p no:cacheprovider --basetemp "$z/verifyfresh" --tb=short` with exit 0, 11 passes in 20.08 seconds. Log SHA-256 d61c20c2a1bffd233a54cac3a2407da403bb214dac5415a3403c06961f19d46a. Strict change validation and Git whitespace checks passed.

This closes the diagnostic correction only. The prior OptiPlex failure remains unexplained. No qualification restart, external service, archive of the qualification change or release decision.
