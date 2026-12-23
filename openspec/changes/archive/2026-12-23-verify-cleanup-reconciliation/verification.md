# Apply evidence for verify-cleanup-reconciliation

## Baseline

M08 codex/produce-character-preview HEAD 018468d47af251d80926545ab2e0fc9f7da18433. SHA-256 of git ls-files -s -z was 44c3a513f7120fb2ffcf7d3c2653afcc4395eb3d6f4797fdbcf5ffe0ad968935. Private preflight snapshot covers all 64 pending paths including untracked work. Original integrate-production-retention Verify W1 found that test_retention_partial_cleanup stopped at the hold and the separate probe substituted persistence. No runtime failure was established.

Offline uv sync --frozen checked 93 packages. All 195 prior test hashes matched the archived test-freeze.json (SHA-256 9f993c19187fed365f7604965541d0d3d81226e86d112033e379c4a09d13f314). Both checks exited 0. All test runs used independent short temporary roots, no pytest cache and UV_OFFLINE=1.

uv run pytest -q tests/test_retention_cleanup.py exited 0 with nine passes. Repeated via uv run python - tests/test_retention_cleanup.py using the temporary observer below. Pytest again passed nine, with zero reconciliation calls. The coverage expectation failed with exit 42 as intended. This RED concerns coverage only.

```python
import os,sys,pytest
from unity_coder.production_retention import Store
calls=[]
def trace(frame,event,arg):
    if event=="call" and frame.f_code is Store.reconcile.__code__:
        calls.append(os.getenv('PYTEST_CURRENT_TEST',''))
sys.setprofile(trace)
try:
    result=pytest.main(["-q",*sys.argv[1:]])
finally:
    sys.setprofile(None)
print("pytest",int(result),"reconcile",calls)
if result:sys.exit(result)
if not calls:sys.exit(42)
assert all(any(case in call for call in calls) for case in ('receipt','missing'))
```

## Pending file hashes before Apply

These are the original SHA-256 values used for the final comparison. Only tasks.md is expected to change among these paths.

```text
135ac0016c5d00b0931be1298a3cf319ae5254a3f2562881aa8f0ecd4e4f8d61  src/unity_coder/production_controls.py
32033c0a56b749d2cfa194639d546a4bf1d4d98193935f64e6ffc3f6e368ffd8  docs/character-preview.md
ef7d15f449325a49341715eaddadebd8d2d54da8b2f33cd5b1386cb178543d0e  docs/production-retention.md
8a41b1be28e60c2749c8743598538a4cf194c6dfb883170338d0391a9a1529e2  openspec/changes/archive/2026-12-23-integrate-production-retention/.openspec.yaml
ccb78d7b0ebbc4898be4ed6f1ec74431914f92be44d31ddfa82f2e67e927127e  openspec/changes/archive/2026-12-23-integrate-production-retention/brainstorm.md
363151a57bae68a216ca6cf7152750303c8e5b655885e74669dbfbf7c69cbc72  openspec/changes/archive/2026-12-23-integrate-production-retention/design.md
22d4152e28b5b39227334658607057c8661ab39ffef5552b2e95d8a75cc86a02  openspec/changes/archive/2026-12-23-integrate-production-retention/proposal.md
1217c46238e8376ed428ae8aab443afd0dc9cd220aca4c6014a8ddc2a2b03ba2  openspec/changes/archive/2026-12-23-integrate-production-retention/specs/production-retention/spec.md
b8f2da17de11f1a256962496ebd4722392eaf33e5d3e25cc732a659dc3b69881  openspec/changes/archive/2026-12-23-integrate-production-retention/tasks.md
9f993c19187fed365f7604965541d0d3d81226e86d112033e379c4a09d13f314  openspec/changes/archive/2026-12-23-integrate-production-retention/test-freeze.json
934c994f84bde0eab847bea27af73477f6dd23ff06fc04d969cbb59c045f52ac  openspec/changes/archive/2026-12-23-integrate-production-retention/verification.md
73211eb027e34ea4bf8ba6ef0d440110118022799529f317bfbe9acf27248cb5  openspec/changes/archive/2026-12-23-integrate-production-retention/verify-report.md
8a41b1be28e60c2749c8743598538a4cf194c6dfb883170338d0391a9a1529e2  openspec/changes/archive/2026-12-23-produce-character-preview/.openspec.yaml
cbac81a3a07d3b40bd0505d8dcab1d9dfae9bc3fd8e6c66297dbba512cf0ac7f  openspec/changes/archive/2026-12-23-produce-character-preview/brainstorm.md
bdc217ffdef64b5d5fe949382705e425decc92b77b01a6f7a83535919823ed5b  openspec/changes/archive/2026-12-23-produce-character-preview/design.md
692b39db9b4af2b890c6290ca5f6d88c00b88697c7ddc1a9d13c7e4e83d5154c  openspec/changes/archive/2026-12-23-produce-character-preview/proposal.md
de976bae32070f8561bf4801e85bcae7ee413bb6f7f3d3bba090b19a6c775bc9  openspec/changes/archive/2026-12-23-produce-character-preview/specs/character-preview/spec.md
59861f2c1ecbd80a0efc325376866d64fe9b3b0cd039d0e1772ba370159f8807  openspec/changes/archive/2026-12-23-produce-character-preview/tasks.md
f0cda9579dd4ef4f888420c8fad381ce459c5e681818cd4e80dc7b4e32fd8016  openspec/changes/archive/2026-12-23-produce-character-preview/test-freeze.json
868ea101c1c17e076c12f4276d1ec63aa65966cc045100c8dc80d541547bca35  openspec/changes/archive/2026-12-23-produce-character-preview/verification.md
6bdf47247290c1041c7292459f881163c4cf83e1b16fd298d2039cae84922581  openspec/changes/archive/2026-12-23-produce-character-preview/verify-report.md
8a41b1be28e60c2749c8743598538a4cf194c6dfb883170338d0391a9a1529e2  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/.openspec.yaml
1f38496d9ac161da52b9b3646a4de4a874f3b1a44fb48d98c5b54c35f6943e4c  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/brainstorm.md
213636d2d6565ed225de0ed92212d7021cb2015619df68df8421e7c5307bb1c2  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/design.md
1e0528b9710ae5c95b097d96a645c67d45c70096ee4347559e96c49463bf1665  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/proposal.md
9d88af4c167474bc9b8f59adc3933b7dd0af3851c62d43c5ff033bb15954eec4  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/specs/character-preview/spec.md
9628fd2eeb0000c2d2f5564ac70ecac06333230ac023c20626fd312af114612d  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/tasks.md
50dc03a67285b72da543604f7500998aaa417537bf7530d1f6909b030e7e9a13  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/test-freeze.json
69881b0cf270166524fc402e82424601aff2429293ffe4d4319ba6d3cffd5e92  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/verification.md
6aaf8397f17e6c18ae26378f5548103e92652eda3ce34a249983af55219acf04  openspec/changes/archive/2026-12-23-revalidate-calibration-evidence/verify-report.md
1777a45c98a5386611a1996c7cf6e44f17ec4a2b533d54e8820e885b81c44126  openspec/changes/verify-cleanup-reconciliation/.openspec.yaml
704bf7fcd6fa4ff5a2afb81d2df4a2cb4a7a70ba38e3ba6e6de7217c40622627  openspec/changes/verify-cleanup-reconciliation/brainstorm.md
c434799908b8a6ba333b0545622e416cf947ee7ce8441e4b3c7ac4de8c92189b  openspec/changes/verify-cleanup-reconciliation/design.md
f498e61e737889ba6534c187d426ea95b04de49cd0b227d79cee4e769fd7d281  openspec/changes/verify-cleanup-reconciliation/proposal.md
71cab4cf0b202398ef1c3492b6f2adf8357c6ed84cff4b597adf3ac73691586c  openspec/changes/verify-cleanup-reconciliation/tasks.md
04148429ec8d68e6a7933a2233db08a52576ca9e48ebf18aa173f721b5a08ca8  openspec/specs/character-preview/spec.md
d10ed88f8ac567bce1c5f3ccdb4330a03bafd90dcaafd4541bf8b48dd08b9eb4  openspec/specs/production-retention/spec.md
ffde85750ff311a97b588df868d38336df10dfcf5fb14d20604bae026c562d5e  scripts/character_fixture/Editor/Assemble.cs
0a95ac1b08c2ba32f31d03669525a42ce19efd43a1acdd499aa4c6359dd04107  scripts/character_fixture/Editor/CreativeFixture.cs
5a7dfec8d64739fd1ee1477e29fe83dc7ffcd798f7e14b4b6a7566f862c4c8b2  scripts/character_fixture/Editor/PipStudy.cs
4ff5e0028a70cfe6876da041f076c96a74af437f586e532d0bf3033453345b12  scripts/character_fixture/Editor/SoundProbe.cs
c1b409ac2c5ed62a486ec738d2ba0cab328f7df45ae7f52199c52033768b28be  scripts/character_fixture/PipCue.cs
e6b44ae4200e2924b58ab95729f4c85977749c45dd485b5ab0e6317ba6db2c34  scripts/character_fixture/PipPanel.cs
7a38180092245c098d8a9ed5267c6e5c75277a7142260d412e1f22b7b6947b08  scripts/character_fixture/construct.py
dec0923767941c88232eb843671d864ccde1569c26b598da5a588790ad065b9d  scripts/production_retention.py
ae89ff7b61993a214ad7a3cfb7b72f732770efd2fb04aaf37c5b98f348d8b1fa  scripts/verify_character_preview.py
547759a3fb72555fd66e418ca7503c368c2c7a56794644951ca6eaeff1d1432e  src/unity_coder/adapters/blender/character_preview.py
597754e05e66a93b0995c21d62305b30f2d2be4e1309ffbfd796e171ab31fcf5  src/unity_coder/adapters/character_media.py
ee8ff41e47ab8e3fcf95f44d348db17029b9ead5abe3c8bd371077ad6d748acb  src/unity_coder/adapters/unity/character_preview.py
a32bff225b95503b12c7f95615a77ec1275a2b6f8791d14dc55d6bca0fbae5f2  src/unity_coder/character_integration.py
3ea77b23f58786b30e46d05208952c9a8fddbc3938bab62cbd0cb3dd65612296  src/unity_coder/core/character_motion.py
08ac57ed922b66ebbe5eb6000d08d41ee94860846e50c2951400fee4b35a2ef7  src/unity_coder/core/character_preview.py
df40bfd4269bbe469566c2ec8da5b4b327e3fadab60b500ca2e299f2ba8b63a1  src/unity_coder/core/production_retention.py
0165d8db58df65cc0a622b3ac48da94b96fcc15dd4bac2e8397face7a4fb618c  src/unity_coder/production_retention.py
a003f5b2b63ee65453fc517f60ee14d0a2b6249fb0e6f613895a58b01dfb37c9  tests/fixtures/character_preview.json
94104eb94182eab5262206b4571224e0c0b5687694b8049b25e79952fef73ab4  tests/test_calibration_evidence.py
b04b06bf3dc5700e3081b4c6d8e808a2ec4301cd4b7b36d14d6b7d1b85cfcf59  tests/test_character_integration.py
c0f0680a5d6f77cea69dc3761e4caa939a1cbb023be09fd8e841d3ce0500cbb2  tests/test_character_media.py
293f24618ba1a70da55fb37899977e2ff133408a51a71e1e2a3eebf641ba0412  tests/test_character_motion.py
9e2b463735f52b9619176cd3267961ec3736f91304a0546492bbe8ec992a0a93  tests/test_character_observations.py
1fce171aba5a420733280e6c16a79a0d9684b411eae934af40753799fe75b0b6  tests/test_character_preview.py
bac6529551dc58a7ac5fbd9cd8293cdc409fe25c59b0f8c3e5631586e1d8b5f9  tests/test_production_retention.py
a525be39535f61bdd64b2109dc820b01fb88d9088b0489654d1f6e78ae706d88  tests/test_retention_cleanup.py
dfe92e4492dba906f958649105cd61c77997a3acfaf609a0d0921068a1d14d31  tests/test_retention_recovery.py
```

## Regression and freeze

- uv run pytest -q tests/test_cleanup_reconciliation.py -k receipt exited 0 on the first run, one passed.
- uv run pytest -q tests/test_cleanup_reconciliation.py -k missing exited 0 on the first run, one passed and one deselected.
- After adding fixture typing and checking that reconciliation authority alone cannot replay a completed plan, uv run pytest -q tests/test_cleanup_reconciliation.py exited 0 with two passes. Fault injection ends before any recovery call and only interrupts a selected private path.
- Recomputed SHA-256 over git ls-files -z --cached --others --exclude-standard -- tests conftest.py. All 195 archived entries matched. Only tests/test_cleanup_reconciliation.py was added. Wrote test-freeze.json exclusively and recomputed all 196 entries successfully. Manifest SHA-256 8217a0d7be53adddfe121ae7fdec3e20027ff1ec39b81238c6dec80ae0ca43dc. No implementation unit or runtime edit required.

## Coverage GREEN and inline review

uv run python - tests/test_retention_cleanup.py tests/test_cleanup_reconciliation.py with the observer above exited 0. All eleven tests passed. Observed three calls to Store.reconcile, two in the receipt case and one in the missing case.

Specification self-review first. The interrupted cleanup scenario in openspec/specs/production-retention/spec.md requires confirmed effects only, lasting holds and no duplicated credit or automatic authority. Both cases check the journal against observed paths and actual byte counts. The receipt case verifies distinct grants in both directions, failure and skip history, one completed receipt, cleared pending state and identical bytes on replay after reopening. The missing case preserves the displaced bytes, unchanged pending journal and blocked execution after reopening. Both satisfy docs/production-retention.md within synthetic storage.

Code quality self-review second. The fixture uses distinct lengths and observed order, independent temporary roots and the existing host helper. Only the second selected unlink is interrupted. Real guards, permissions, digest checks, catalog writes and reads remain active. Catalog comparison supplements the public behavior. No blocking findings. W1 has regression coverage for both outcomes. No Pip files, production modules or earlier tests were edited.

## Full regression and discovery

First offline uv run pytest -q exited 1 after 1418.19 seconds, 1318 passed and one failure. tests/test_control_interfaces.py line 17, test_handoff[superpowers], returned blocked instead of paused. The synthetic resource wait preceded the pause. The assertion did not record the reason for the blocked response. uv run pytest --collect-only -q listed 1319 tests. uv run pytest -q tests/test_cleanup_reconciliation.py tests/test_control_interfaces.py passed all five in 49.66 seconds, exit 0. A fresh offline uv run pytest -q using a shorter temporary root passed all 1319 in 1379.48 seconds, exit 0. No test or implementation edits between runs. The failure did not reproduce. Its cause remains undetermined.

uv run langgraph dev --allow-blocking --no-reload --no-browser --port 49846 returned HTTP 200 for POST /assistants/search with unity_coder. Only that spawned listener tree was stopped and a connection check confirmed closure. Discovery probe exited 0. No creative tools or paid services were used.

## Final checks

pnpm exec openspec validate verify-cleanup-reconciliation --strict, git diff --check and git diff --cached --check exited 0. Both manifest digests and all 196 current inputs matched, including all 195 prior entries. HEAD and index matched the baseline. Of 64 existing pending paths, only this change's task checkboxes changed. Added the regression module and this change's verification and freeze records. W1 Apply criteria met. No runtime defect established, no outstanding Apply blocker. Separate OpenSpec Verify and archive remain. No spec sync is needed. M08 still requires verify-integrated-media.
