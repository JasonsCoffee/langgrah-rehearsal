# Repair measurement verification

## Baseline

HEAD a24b9937db4e4bc7a541727f673dc7cf7f6b52ab, index listing SHA-256 bfeb7787eeb6c5521bf9892642afb78e9e35e2ff3b2aebd369c8f7058423c139. Private rm-before.json records all 1109 tracked and untracked file hashes, inventory SHA-256 1fc1217cfa566cbb8453f37997477d348d242ede7ee57e40f1a03dec38953754. All 237 prior frozen files matched ec64e81a84172cb72a05b4a7086405a424e737f8be1541a608301ae645f63e3a. Ledger SHA-256 c8bd4d4075ba55c411baa92d333da91a60ea9c72003b35de6d3868d2d4511961.
Parent remains 23/27. Task 5.1 W2 recorded six false acceptances in synthetic controls. Paired pins, counts, units, spread or receipts could be substituted while the genuine workload stayed unchanged.

## Independent reference

Python -B offline capture exited 0. Derived three pairs directly from the synthetic worker inputs and replies. Independently counted Unicode words and punctuation, compared the sole replacement in the original bytes, then matched three fresh worker_context_probe.measure pairs and retained a2b98a42 field for field. Broad 3713/1751, scoped 580/80, lexical-v1, zero spread, version 1, marker only in broad. Normalized reference SHA-256 0d268ba6866c7063f7c4579209c36228b1b5921adc145b1f73116d97bad59ef6.

## Owner-approved fixture setup

Only placeholder measurements and required JSON imports changed. Compared syntax trees for assertions, branches, exceptions and raises. Original and replacement raw SHA-256 follow.

- tests/test_assessment_evidence.py b6f246d0bb9727da31efa526159d67dcc82a4fea5adde27801982f11023480d8 99c8f5ac1cf15a4358d31dc13dd6a40be0607b4e1afbb840965b052134c00831
- tests/test_successor_assessment.py 3788f1a5341d8ea98a7241db329213e5a3e8b90480f372673d0188374f296579 2fd1ed7f84f71292145ab9ae89e39bd75f4ba8a3284d643ffe863070d14a83f6
- tests/test_successor_feature_binding.py ea4fa20779305acf9a1a5eac61f2c0419bc7222b09e52c234fefe6b8aa739e55 e4dc2498b8fce49632c2ee6f5cf0779c452f5b78ec4ab7754ee29cc50003e605

uv run pytest -q tests/test_assessment_evidence.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py --basetemp ../rmsetup --tb=short exited 0.

## RED and freeze

uv run pytest -q tests/test_repair_measurements.py --basetemp ../rmred --tb=short exited 1 with 52 failures and 6 passes. Both execution paths missed all six W2 alterations. Other failures include generic diagnostics and malformed scalar handling. Genuine positive and negative votes passed. Sorted test inventory SHA-256 d246eaeb7e050a1dde6515334949a2047c789b301698d4f0dba356e9c06b2d44.

<details><summary>Frozen files</summary>

    47709c2d1de969252f371c520e9160d230e5207aba3cbfd2bc59d0a7825352a4  conftest.py
    f62f0dbe346eb38420721fd0b9a1245551735caf2a7dbe047d9c57d103095110  tests/asset_fixture.py
    268846eaa1bcbb77c4fbed64fea9dcdbf19482a5488febc2aff424009797461e  tests/control_fixture.py
    3565167a639bba1757c89ec40aa46dcf2deb45b2e4a76ef25cc504f34fe089cf  tests/control_worker.py
    7af26765444249c82670fd56b7f8b7005aaf03a3d4ca56b834fec91bef3ce7d0  tests/fakes.py
    a003f5b2b63ee65453fc517f60ee14d0a2b6249fb0e6f613895a58b01dfb37c9  tests/fixtures/character_preview.json
    943eedc19d2abf12ab6f2d95aac7fb79bc0ccca9d45f68f49a7a32e948452b05  tests/fixtures/contracts/valid.json
    e434bea6e117e95f838b1c9df8c93d07a045ba769adab32e949dd9f53d93bbe8  tests/fixtures/creative_tools.json
    52ad874faa6a212f2a6442eadb00ae5e87173e6861faaac7e293b074130f9bd9  tests/fixtures/csharp/View.cs
    919430a2c818de91746a87db189cf74cff949ec6f2018630ab68215959b255ea  tests/fixtures/execution_ledger/outcomes.json
    38b4844ce654a5a23b3a63c10cff80e1da14cbf15d280b14bd19e02abce112f5  tests/fixtures/framework_compatibility/manifest.json
    aa01400c93b191211df41662b459f3ae6624318389aaf8ae10090d187604a553  tests/fixtures/game_design/brief.json
    601ee2e1f886c9928d090478f662f5e539e34b0e380d4954af983e294cec0fb0  tests/fixtures/game_design/decisions.json
    e36dbcff0ef16c8574e6c9d4ac5ba4b38f14263d8b8d61f7f095b593580bfcf3  tests/fixtures/game_design/expected.json
    4371149be76808ede2e39736bd07c9a9209f1d6207cfb3a530c7a2e84ab1a5a2  tests/fixtures/game_design/reference.png
    0865b8a25c7bfab976cbda0280809d395853bbd0e284bc87ae5a71899c5f8384  tests/fixtures/integrated_media.json
    8d2b7ea682790e6318b4aae3a0f8f9ad27c5fbeac46d39795a84fbc8ceb5bff9  tests/fixtures/playable_review.json
    9449405accb5475d35603a61c9042f78911c3a3b74c3a0303d5ac341fbd4e940  tests/fixtures/production_authority/grants.json
    f95499cb46e0a0e50807dd2b579ba080e454c260689d9387e3f2e94c729413c5  tests/fixtures/production_contracts/checks.json
    c3da967db85508b696b7f02dce185ae7a586d6c8500bcddde6debee056b7d980  tests/fixtures/production_contracts/journeys.json
    aa2a2bcf466ad22266b972f9e2d533fc1cc2c9f6cf63051b9459e79024f1dcf9  tests/fixtures/production_contracts/policy.json
    c12b039fdc069d0243424b73b1acb5e3d50864f1bbf4cc8fb2375ac6901139cd  tests/fixtures/production_contracts/successor.json
    306e2d12a0a2f337bdab4072d7a1851a2a393d566bdbbde349e84c7f93c463ea  tests/fixtures/production_rehearsal/protocol.json
    0d268ba6866c7063f7c4579209c36228b1b5921adc145b1f73116d97bad59ef6  tests/fixtures/production_rehearsal/repair-reference.json
    c2672fcf4aec7527cc7ba09461ccbc4b9e811f37e6ee16950f4add04ca761c85  tests/fixtures/repair_evidence/originals.json
    3603d9467320977367765799bb665a5206dd37796a9d9f1401755bd8c74ba1f1  tests/fixtures/resume/control.json
    9d522f4a2af686dfe19d5d9e4a0048f56fd96f0f429d0d14d0a19e6e227550f6  tests/fixtures/worker_context/repair.json
    f45a60a4b5cae5e3edd9f7c29257f2ac5ffba490f77742ecde5b16d54a4f6f1e  tests/operational_ledger_worker.py
    7710367daaaf99a4dddc0aaa19c8081c37f9429cfc1b438483bd6a11fb43d285  tests/production_fixture.py
    e44a52432f4a422f50ddbc8869d4ce8469bfbd18a1f6373439fa0e8245ad96c5  tests/resume_transition_worker.py
    fc569905d7700f59eed19bf9a4e60c1dc5ccba689d4de683ef1ca5826f67f0bc  tests/resume_worker.py
    e684a7321de48619abc3722e00f0695b66da55da37c12ef5c0ea05c22a8e9163  tests/scheduling_fixture.py
    50dbd5a320a5f9b92739be193e2f46b5f29b4b778219bb88bdc2aaf601aa9fa1  tests/test_abandoned_recovery.py
    de194ed34406b12464653ab4471710916fcdc718ef2304b51685b4b4b5834bf7  tests/test_adapters.py
    0ec336aa4ecaf66ffabc17a9af0867a40dd57118c8b347481591d1d328275bdb  tests/test_ai_effort.py
    8465f1c8e30300adb14dad1987f33e22f0bcc0cdb591910fc1e5aa1abec77240  tests/test_ai_models.py
    35a51056feb1217b147196573c8296cd866fe5e7d95439235f65d8d043454ff4  tests/test_ai_temperature_policy.py
    d03373f9594f8f03405c2d65476df0c9fe1d1a4077174bf4fef7561ce3ce14f1  tests/test_antigravity.py
    ab777f3bc313a7218ca7f84c2841c8603412c41ab52c6c878bc4934d4479440d  tests/test_antigravity_composition.py
    063559246ea0a69a3f3831c3d715f412a6b26034d1fbb92b1e08a9741b173084  tests/test_antigravity_finish.py
    6e653882371f01bd614bcb5583a79faae533d626f22e1614d13aed3d5c5f953f  tests/test_antigravity_schema.py
    a9360d0e5b8bac86d292c64e2b9e4152060bcd1d630598432bf5cb22a52a077e  tests/test_antigravity_usage.py
    2ffac763b02f0d8f731caf4cd789ccb80705e51bc035f3d11ba74e4b91e25996  tests/test_architect_boundary.py
    7355c5ab9b24f7ca398c4f55c1ebd594e12853aab07d34347f7aa230c1deb3d0  tests/test_archive_before_recovery.py
    a543cf3db182cdc80b56ef023d14ac73fb7f4cb9fcb4040d7daf3500f28f98e4  tests/test_archived_media_dependencies.py
    99c8f5ac1cf15a4358d31dc13dd6a40be0607b4e1afbb840965b052134c00831  tests/test_assessment_evidence.py
    339e18aa37e5f9a57da84e4a149a9aee4739b8e37e1d6b47339149076e0b8bf5  tests/test_asset_authorization.py
    a99cb231df0c7e80fa3fe4cba28d6e0a97deb1cbf4c345a17de53bab3d681fc1  tests/test_asset_impact.py
    20275a13b61eb992eff8bdda1544a4cde48254e2116f9ade6748d87cc530ddb9  tests/test_asset_index.py
    5a4db3c7f0f2286a78ad12e93803b0b645c4ab527c93e56e965c04814ec81a84  tests/test_asset_previews.py
    668ed1c5948fb3a500b1ebfac71aecc5703311adf22bd9f88a46c1bafc7b783a  tests/test_assignment_sizing.py
    1f5b8ff934359015a0889ad1aaac8349112213b05aa3a19de10eec8f34fd899f  tests/test_authority_disclosure.py
    c8a74c4b84e27ce8fdf72063020d9b4459d3e4583ef4c6f62232c4fe2f12a950  tests/test_authority_dispatch.py
    5b68bc67c0be423f92e9346aa42a080f82e9bb625cd7c249f5c9635eb91b6605  tests/test_authority_review.py
    84434a15588f2b5f8fd48c441fb314b8326ac4404446479be32a37260175ad21  tests/test_authority_steering.py
    73608ffdcc2a57c0c53118532a9bef7cc7295a87dc03a627d20f40dee29189f1  tests/test_backend_composition.py
    765788fa81dbaed3457415290d81b3fef5c385c95c8db9936fa8abf869bd6063  tests/test_boundary_reconnect.py
    fdb820f1350a2dc234a656b34ac2a62cff95eda9fc2c0a52ccb6e6c29139f30e  tests/test_branches.py
    7d2b8ecf596476d786144f617b259a5e1c07e1d8664a22e3d3bbd2d7ba599c09  tests/test_bridge_discovery.py
    d7233fe240fddca18b994f4c080849b8e5623942025b115543c05a05dd7bbcd1  tests/test_bridge_discovery_reload.py
    896835c92ee6bb8149ae1dfae20203b3c4a28aca2a0767bbdd579ae0373f0ae1  tests/test_bridge_reload_wait.py
    0d7eb84c80633f98c3724060e715ba8d70f998b46533c75985ab888af25a5993  tests/test_budget.py
    94104eb94182eab5262206b4571224e0c0b5687694b8049b25e79952fef73ab4  tests/test_calibration_evidence.py
    2e8af35c93561f879ba919b43c96e99659ddce45561aca64e541028d7e515700  tests/test_candidate_materialization.py
    b04b06bf3dc5700e3081b4c6d8e808a2ec4301cd4b7b36d14d6b7d1b85cfcf59  tests/test_character_integration.py
    c0f0680a5d6f77cea69dc3761e4caa939a1cbb023be09fd8e841d3ce0500cbb2  tests/test_character_media.py
    293f24618ba1a70da55fb37899977e2ff133408a51a71e1e2a3eebf641ba0412  tests/test_character_motion.py
    9e2b463735f52b9619176cd3267961ec3736f91304a0546492bbe8ec992a0a93  tests/test_character_observations.py
    1fce171aba5a420733280e6c16a79a0d9684b411eae934af40753799fe75b0b6  tests/test_character_preview.py
    370c4e46b4c64a309d03f3b8bc9b46e542f0f087b6243de76cb1f7ca0cad0402  tests/test_cleanup_reconciliation.py
    77ddaac3c22314030e39d2afdba167cec6530a0d23ef185acb2e34eb0fdf11e0  tests/test_coder_extension.py
    a885b2c421af3bdc90a1cbc03497e0e113d8ce28ecc38d4bff8a51298f515324  tests/test_codex_backend.py
    62870538ba9d3416bbff9d20e127756c7495c69a4ec1d4f7c2e4e893dc24b689  tests/test_codex_cleanup.py
    000527af98fac726eb238636d44cdda09253ef18d72a092acea353da7be0867b  tests/test_codex_context_staging.py
    92029a849013910bf84f7ce341d43498a68e222994d642587c509eb5f8060156  tests/test_codex_session_deadline.py
    9869bd49a9d9933b7964dc0e38918334a0dc835e1a29ca7eac97af403029ae55  tests/test_codex_stdio.py
    74ed47c7500677661281d02eaff1c041762f1e874ad774f4379a7cb5faefc590  tests/test_compact_edits.py
    c2f9fd4f00d289e4c5bc768a561a11ed177e6d615a0db78fdeaa391eba05e0ab  tests/test_completion.py
    909092cde84d392ca99d4ab0504f89a822e8955d1569f1e1db239afc85f6a007  tests/test_completion_integrity.py
    50683247567e540fd0ca9cca42c682f89a5967799918bcfdc7e5fb07c028d23c  tests/test_constraints.py
    cbc4e0c4faf6de52095782ad71c226fd586b7df2d18b99da7a852b4b7f250809  tests/test_context_efficiency.py
    b30c2fd626602eccabb106f5ea56b22aca3289d74eeb741836ef6dbb056d5ce9  tests/test_contract_compiler.py
    3a527129e1be576f912318a045c2f7e1e3cb04a25e7381d765bb1299a126714c  tests/test_contract_rehearsal.py
    09c46025cfee92cc9ef73b67e65f428cc544e939102b614dd31a3c322bf2e04e  tests/test_contract_snapshots.py
    4ec6e03b158854c037f28b1b1f3e5288879926ace8b0168e2e006d7e99a269a7  tests/test_contracts.py
    6cd55f30d2fcf6393ed33bae4766e96d2a9389776e894a3073ba9b9cb68d8598  tests/test_control_interfaces.py
    fadab6f24a3fc20f03e3b067a2702f84869cf700132540402d47832e3292813e  tests/test_control_observation.py
    8810f9433d5dcf2503cafb96b2d1bb1cb3864ed3527614db9c09f5c41caaa0b6  tests/test_control_onboarding.py
    9815836007a5e07f268add8ce1e4959f3ff5d65fb905bb7b687455428a202b52  tests/test_creative_baselines.py
    76dbe786404d65c95b55fa2b4197ed042e9ee0bd7ddf0c1db9146b5c5d25ae16  tests/test_creative_isolation.py
    bc4ad622d2b089187337a643898a20d40d1d099f8366717244e0d38d91cdc4f9  tests/test_creative_observations.py
    0356598d95326eae2075d5d0d3fd6697f1d6ea93c8eabd491c11da754ddb1703  tests/test_creative_sourcing.py
    baaba42e0e23bccff5b9c231fb3ad5e65331ff90eed5cf43a9eac6d3d01e6e2f  tests/test_creative_tools.py
    e478936c7554331a7b20df02f90a81e0cb990aa6f88158df3aafa76c477ab7e1  tests/test_cycle_transition.py
    df681dc3e5b52fd63d2bc927488f18c48c36737011be021b57e5fa06c2a87808  tests/test_delegated_apply.py
    376c47c2879561d592e9602abd81d035a64b9ad3fffa1bc3c7139443402fd52e  tests/test_delivery_archive.py
    faa546f5d39b588dfdc7d9ad62f6591c4665e5416ab6194ee480ab42e11058dc  tests/test_delivery_transfer.py
    1275cc8769ab5b7a613ca4b58394a25ed01309793b9de15de61ab4cb5ae143b3  tests/test_delivery_verify.py
    4ded4e03b7d0e35bd72d333014fd74c5bf822ad88e55ce6f8f816ff0bc35b5ba  tests/test_dependency_reuse.py
    100c8e352ebaf9910d9711335835a3d06394b2795a245d0fc176a840689784a3  tests/test_dependency_reuse_apply.py
    85e104b0093aee4f8e7b5cd1f2e733b77bb6465664ddaa4fafaaa7f3ae904c6c  tests/test_design_sync_history.py
    f907873dfb633da9d52de334eb53917fb69dcffa0cb87d92d74172095cc73c93  tests/test_direct_deepseek_host.py
    98dfae85450c5f98ca7cbbf9bf6e76b848c5c0af8d9592d10788e97e98da7115  tests/test_direct_usage_breakdown.py
    45940a2fabd2875e7b91a56729fc02d202c1b9c53f6a64b6d86c70ab913df9cb  tests/test_dispatch.py
    ae2745f00a5b5fdbb2350e66c157876a07c2734481f503d4584a4808e7660297  tests/test_dossiers.py
    82c2cae5e8f19bfcb056c318bc9ae5a5e2da6564b00c436ab6c9964de1abbdfd  tests/test_effect_reconciliation_lock.py
    2290655297ec560e909a795702e06a0691615f38e569a8a326b0f923afad68a9  tests/test_encoded_asset_identity.py
    05d4ef25b1fa689e22d5b51d385b81d8b4ea16b3012393738124793d9f1e2ad0  tests/test_executor_cycle_exhaustion.py
    b1316178a6a2b89b6abaa335edf11023bdfa045a859d63e5afd5c7745bfe856d  tests/test_executor_failures.py
    4b305a9cdffdb67074aeaad9bc42259a347ee3028cf86a4a17a80889365f1757  tests/test_executor_graph.py
    5a1b444fd2f3951f9954ffd53dd7304894dd6f138c18770ee4ad628640272dcb  tests/test_executor_integrity.py
    db2a62b582a6a977dbebd628ef0415e6a64c71b45177332b914810c3331cdce8  tests/test_executor_operational_resume.py
    53e87d7822345f12a5f84cca7e0766092857cdc36b06be6ccb6ea9ddf80d6104  tests/test_executor_preparation.py
    a2cc8925780fd1996051e8ba332649f88da6b3c4da6f2943e44cbd9466a6b3e2  tests/test_executor_refactor_regression.py
    7e22a477bdbd0e9bf867b1bfe3accb4b95b92974ca6707b0f6bbc53ac9005222  tests/test_executor_review_resume.py
    02d9ea3973fca06e878c0aeb5d1aaca73a4f6daedf42be3896c77a73f76ad8fe  tests/test_final_review.py
    04104e3bbd611e0d711bf55bf3b57fdb1e8663dd5ef01283e83675670624dbfb  tests/test_framework_baseline.py
    bc3ad9dcc0fa39264e5ee26272d414834f0acb5758b674d4c9bb612348670905  tests/test_framework_compatibility.py
    c07df69d38199146175074376c7467c5b2ec826a6f1974d9220acf5f9a4bf248  tests/test_framework_resilience.py
    ad8c58d31a73ce1d93deed8ada11f3e690a54da19ae60f0620c6b7e68719a616  tests/test_game_design.py
    db1738e3ef7f58ccc03789b8b27c0b7204b551b36e2083849b8f43d9a55bd3ff  tests/test_governor.py
    53166d2ff1b38217b06d7e9d5c83bee7ce5a50b37e726ce3d72e5c31ee18cea2  tests/test_graph_file_loader.py
    35b3d7b737346b459e6f11d155e36d72662072f20415e69efb480db8a8db634c  tests/test_human_review.py
    bcc5e50b7f96b2c0cb1d9f14fa692294105b82105929df0d96848fcae55ac9e2  tests/test_integrated_comparison.py
    8f8845c1eb392fb9e3b6e86881c51fe471ce177b60e42eff84029d69290a785c  tests/test_integrated_journey.py
    f064cd340725f48fe7b76f47df6dbcc680cf7dadae5dadf4876726a082b9a1cc  tests/test_integrated_review.py
    47c09dd039d09e99f287e3628514dfdf35b65d4d491cad91975ac12e50481b3d  tests/test_integration_failures.py
    003f57ad6858aa3ed215ed036ef2d5caf7a682fcc62fb63ab405265f4d6ae4a1  tests/test_ledger_admission.py
    d886e3d8ee6f3b19dd97281b35a19e0f845367834a6eeff0222e9509251a5950  tests/test_ledger_binding.py
    bb9c812bf511c186a246b1fe8f29cc7b33877e0324f3b5e139c5ba0dcf475600  tests/test_ledger_grants.py
    365ce3321e0cd1cec87746cae9487a2ef12cc87df4e6df14830b2358dda5bad4  tests/test_ledger_reporting.py
    ccf1b8c26997f352b7907b36d95e7a435c9366d7c6ad59534cb545f60be969dd  tests/test_ledger_restart.py
    270664232eb0c4bc69bcbd367580a1abac6894d368528b302442aabd1cd9c69a  tests/test_ledger_settlement.py
    ffe89e7ffcde171e496b2f47892a458e68367669276254093efb50eba7d93242  tests/test_local_executor.py
    fb2c06b48fad77160c5fb834496e1437570a479b1aaed4a9ff89e99d6630db71  tests/test_local_invocation.py
    4edca8eeaa50ee701a712431f8ef9366b25e3ec9ad52dee85e4d0cb89976faa5  tests/test_loop_control.py
    5f333187d10ccff04b84892ef2bbd68fdd5370a98730a3a1656712567d3b2f3f  tests/test_materialization_integrity.py
    f520edf9484d9a8d073f40233eefc7b728bf59d4aacca50000240d8b0ff75f19  tests/test_model_calls.py
    52859429423791859fb0fb83681ae12d8c7f25a4a7ef66e3b16175c8cd65bbfb  tests/test_model_coding_workers.py
    30faf5dd7abe3d082ebeaaa93b9673387767669999de2d157905f191a7dd1170  tests/test_model_failure_diagnostics.py
    ee7daebd2270a8347db9d5abc2751a5ef140c09aff72202b74923a9e92e2639f  tests/test_model_workers.py
    345fdde8a895ca3945835ca0b21b687a3fcf30e24937fbde0794101316a3ac9f  tests/test_no_op_refactors.py
    c16dddfd2844ab95684893a2bd291f96ffe876fd6f6739305d795ef47bf635d2  tests/test_operational_ledger_recovery.py
    1c0f09911e5905da87612cead9540c07e36c703182c22f0c4c6ccc6bfb290784  tests/test_pinned_repair_targets.py
    3c427ed5b6128994d443b155ffdf0817fc6e3eb322e96db46dcbcb5b48ef11f0  tests/test_pinned_test_rejection.py
    5982e7e6a34df699829a0c3c95495aebfb683c8ea3d9872a57b6e79873e1cbef  tests/test_playable_archive.py
    b9c26c45151f2e671f9bbca3d4512d852e088741c3824dc38dab537f1e52687e  tests/test_playable_decisions.py
    44ae25749338e94f25a0efa0ad690225e043e4582196b510faeaadf80e476a7e  tests/test_playable_launch.py
    2053c274416785d7622a0e718199fd1c02a9bbb4119d7f798eb765825737d1a8  tests/test_playable_readiness.py
    aac05a710b88b16efd16fe6ca92dbad77fa7b20e89db472c0c810fb8a7d30ae3  tests/test_playable_workspace.py
    fe304610e2532fd00f749b26dbe24b267ca5fb1ff21c410ad6af8ecc7906dd62  tests/test_post_review_apply.py
    f40846948625bb5687ef68141ada020273fd29192aeb76e7bb04e57ed6dd3755  tests/test_post_review_capacity.py
    e8af51a8ded6304c9ab0f55a44dcc194af969ded8aca42690ba5079e2221975b  tests/test_post_review_consumer.py
    5df10ca1fdf08a8a7b85909e37bdd72235434da28ebb595178c5129cc7572192  tests/test_post_review_cycles.py
    9a77a87b8485d7de1b203799d78866bfb5fb07c311fe107529300df638af7245  tests/test_preparation_feedback_boundary.py
    792643bd1b9d392e7470ef7490b2e38cc664291add16fe2e3386e5bc998320e1  tests/test_presentation.py
    6cbc4d25f35c759b5fb8375a9dcc9627e9772290739903075e0bc87921c46fbb  tests/test_presentation_preparation.py
    4116f2e7521b54b39d453c1f193992038503c04f3495bbe37b1ec17002dd31ef  tests/test_production_artifacts.py
    21b518d92a7b601d82764b89bf9ec4c58e26e3b76a2298e573fa42039bd24a25  tests/test_production_assets.py
    356d2e5e7032281bce330d4e11821cf3c1d7c5b8badf90a5191ec471b4251bb9  tests/test_production_authority.py
    4a5e3474921effa1f39720debd85441382f304e367e68cf20f2273038d8184b6  tests/test_production_checks.py
    f44741ec92aa59923230b7a20ff34584be97d8b3a4fc1d4712f99cb316729c9e  tests/test_production_controls.py
    78b75094f374dc00799a8d44b0822b3ebf7b7ba55fe6cbaaa1c589c5bd3da904  tests/test_production_effect_edges.py
    fa85e87115d25fd5ddd5aa6ba3554b3f431bee5fd347041339b77c917b2ffa4a  tests/test_production_effect_recovery.py
    c79a9dd8d9e009c5a0fca26398ef548ee7710f0da8976c9559a600cc3ced16aa  tests/test_production_observation_cancel.py
    37e79b49bc6b76f6eb72aa4c981a12d9be57cf11f13d6df789a509800b46594a  tests/test_production_planning.py
    bac6529551dc58a7ac5fbd9cd8293cdc409fe25c59b0f8c3e5631586e1d8b5f9  tests/test_production_retention.py
    ef2cd944348ad8b5c5056625adf01a72cea8ea905695372d6dbe2a29e1a06e0b  tests/test_production_review_delivery.py
    c6301688801b1f9e3b935a2f9f32585e27de5d1874be43059b99261bfbd3fe0e  tests/test_production_scheduling.py
    9705d9716880a151a9a1f45dc7eb44939794c4a7cfd4856a4879bf36ce2962f1  tests/test_production_streaming.py
    80e68b443ad66fb395b707162d6cd42a2e2d36d2fbf7851eea4021cae8df11e1  tests/test_production_successors.py
    6eaa6cdc46406a10bb15f4f06e05c2ea276e519ec745deb666a089177560db2e  tests/test_production_terminal_recovery.py
    3c7c667c2caa8b9bd25711e9bc4f0b97b0326258d12255b5153b825b9fdd556a  tests/test_progress.py
    4540bea620b2a4d5c0515ab2f7c85d7e17cc74588150e9f03460f955378e1e5b  tests/test_provider_routing.py
    71d37d13a846521edb4b54aacf7f093f9ffdf520f2ca244a827f0ecbe760ab94  tests/test_recovery.py
    478e5464fb2cda2a80f7528d918598349be8facea74588a5f60ba352ea7305b5  tests/test_recovery_plan.py
    139ef7b1868d6e677babb0d76352993a4ea012bc414ceb1275559663025895af  tests/test_rehearsal_costs.py
    8203d31c17719b2fdc7dff46b9b992c67aef2ab6ad24a1a6c5064c9d20cfc5c3  tests/test_rehearsal_journey.py
    31eaeae215e56cac67f3c1fd34afb8826dd8d06c4c1f17cc3ad4cb5b9793a136  tests/test_rehearsal_matrix.py
    78337b396fd89ead83efa6a86a811fd7d0dbc04149ffbcdaf47c77ea059a69fb  tests/test_repair_convergence.py
    e9cd75054e4cabebd9559312fac92d71bdfa0f8044748a885287728f18b322ed  tests/test_repair_dispatch.py
    44a2cd72c27cc9a6d9155e1b68bd05353619d6a495c0a54d97d35e584e025711  tests/test_repair_evidence.py
    cd35df6ce15fae0bcdcbadabd2927ad42157adda6259427ba434c9e76debc543  tests/test_repair_measurements.py
    04b935e21e8276db6170f66347fc97db0a52e8c70ae0a4095c17a650a7622638  tests/test_repair_reviews.py
    9866d361bb6fa4ddbe2776871b9d618e481d09dd593380539c48033f44e8fc77  tests/test_resource_admission.py
    a058c9f585e96855596810c88970e19f9976c08678234b8a8925904b421d5b15  tests/test_resume_authority.py
    3f97434757b33a7281d398d96c208350c2bf1e141bc0566f0e74933d2e7cf32b  tests/test_resume_compatibility.py
    4add7f72ccee84f0c13672aa713e51eb82b3bc4e77d3ad5e19ebee21903c2c10  tests/test_resume_effects.py
    362bd187fa1e3f934098d18378bdfdded0d34b8faf6f5a422f3528e0e3567fde  tests/test_resume_milestone.py
    03652b4dbb8fa5b20725de9aa2414963d9f1702e9d13dd1b7d7bba1dbc41440f  tests/test_resume_repairs.py
    d92ec2b426877712690d688a24fc3d7fbf6f46d2cce6b4ae1dea8ac1dbc1de17  tests/test_resume_resources.py
    758228f1c4ef6319bddd37d5c0fd65ce685b68d01013e82122ab58b594a70235  tests/test_resume_transition_recovery.py
    45ac512b19604ae6770040fa7c0e78c1bbfbbe99dfb7f499faba16ba171a85d8  tests/test_resume_transitions.py
    df4f6770e13a60467841230060c39a2de0b481fd031a490f0ca50c14996b4dbf  tests/test_resume_worker.py
    a525be39535f61bdd64b2109dc820b01fb88d9088b0489654d1f6e78ae706d88  tests/test_retention_cleanup.py
    dfe92e4492dba906f958649105cd61c77997a3acfaf609a0d0921068a1d14d31  tests/test_retention_recovery.py
    f81bef1fdcff6552c585e31bd1bcb5c9d416de0f92d4b3f12573fd592ca49133  tests/test_reuse_references.py
    93b0bf77bb7304de818070fbc5e1fa5ab7bd97fc251d694ea60f040967967b99  tests/test_review_accounting.py
    6e4fd0bd1f661522cabaaf1fb83bc634a23b0f6fbff52f5a536bf3bf33e1f7b8  tests/test_review_compliance.py
    fb32380fc5db5efd61b886fa6e9e85e82c5534cecdfb24e015c21120860ae3f1  tests/test_review_package_observation.py
    a72ccb82b211d0f72c1a7f10e8412df72519f5dad6658983c7c1f944a41fa125  tests/test_review_path_aliases.py
    06ad79732029a5f4e3e14a1c6e07685065c7b58309ac03aa00b4440af30b8c06  tests/test_review_preparation_routing.py
    4a13298e747cbedbc9c82161c42cb78d5ed6563b2b5cbbf65973cca626dbcd03  tests/test_review_rollback.py
    44430cba259ddae011d03e48cd740e011a2a88425145293ad7bf8d61a0799fb7  tests/test_review_shared_routing.py
    8f153c57d134af5fe1da6340fb619d2d1065437d5d244214d97ddd2a446c6d6e  tests/test_review_test_evidence.py
    8d5420aa9ce43f32ce0efcb09b889a0820e94728168f0fafa31d9322d47293d3  tests/test_revision_authority.py
    05497e0ba0bce4fa30f3842cffd23dc059aaee39c897aa6f5425cdc34cba8ec3  tests/test_revision_delivery.py
    afeb535b03d47a8aec712850c34b00cc34086ef1ebd030db2bc42bb60d9364d2  tests/test_scheduled_execution.py
    79454d697d0e91f81638d3a620d7c90530f441ca625a7625079c994ea4438daf  tests/test_scoped_context.py
    2f7abdd8f750dca813b2b56bcc7071ca8df25bca48e655c8272d092d9edda276  tests/test_snapshot_delivery.py
    0622a494792371ae8113fed026745dd65a84fa0f94db6fc61a3e024136ffbf51  tests/test_stalled_assignments.py
    2fd1ed7f84f71292145ab9ae89e39bd75f4ba8a3284d643ffe863070d14a83f6  tests/test_successor_assessment.py
    e0fa694c10614da4ece81bdaa84d210d5f0a1db6ec0ff0792e45468c1b36f369  tests/test_successor_capacity.py
    5f107b5330074ed0ace6fa7601574ec661e8a84645e3fbeedcb1f824afd8592c  tests/test_successor_capacity_restart.py
    e4dc2498b8fce49632c2ee6f5cf0779c452f5b78ec4ab7754ee29cc50003e605  tests/test_successor_feature_binding.py
    b1776411ae24deea66da245a457efefe86aae7815e094f5df9b73720fc36e946  tests/test_successor_handoff.py
    43e86a765a01f3f50faf4bb71653662a9fbd3c3889aeeee1535de9a0190db9a6  tests/test_successor_lineage.py
    efaa0c0da6c552101fc15d7c428f0cb3d019e4f7e03763074be531ff56b825b1  tests/test_successor_recovery.py
    b0665c25e0d0e416ca12050a687a4d759b654016c5ef7f4b83ede810673d5b13  tests/test_successor_writes.py
    00d484894c2815f5e404fdd1de7767310d2935e139be000ef94fd241a06bb58f  tests/test_target_profiles.py
    5a9cd878c9aea7af40cbbfbb5f58870fa977fa93ecbd42b47365d03de97da456  tests/test_tdd.py
    103dee392fb252173fcc827079ff9f1adaa513928089593055e3603aff52da98  tests/test_tdd_integrity.py
    29fb76b3da0cf3a7daa063b66e72b4650dd45c6aced8537b47bb7d9ed5a2946f  tests/test_test_review_coverage.py
    41d7111edab0a4a911af6710538d95fc8ebc087e1f10b6530babaa29ed800349  tests/test_token_limits.py
    59819ea9268344007106d8a545a4eb67b46b17d94ec114ec608342938337232f  tests/test_token_recovery.py
    70626e0f8832593252489a36028b77afd84f8ef9602f478bbc75e209c4fd42ac  tests/test_tool_sessions.py
    ee4f5459b6a945dcd02b69f958e977bba6c7391c7ef0a095abfd2b53c4902695  tests/test_unity_cli.py
    41e01e13f91e8af71f6ec3d324cd2e70ea22a3a68c6989f11162d6aa09b827e2  tests/test_unity_cli_dialog.py
    068d22a3d67512c4fa6a1a90fa7486e83b94a6a0fec0150b0fab6e5617c04af5  tests/test_unity_cli_package.py
    5a80fdb12527769f2f7c923557b439c9bea2b6da9e465069c9bb7d466ea32d22  tests/test_unity_creative_tools.py
    e905b8d7ab81775127e36d396bbf701c6e82564a45c03c9019c7024b82de3075  tests/test_unity_transport.py
    e105e7862b288686e37b5dc2da780f835316fc1bf12ca26c074b6e5d01d435c4  tests/test_verification.py
    1f1b778f79cf616f3e60671fe1d80115e37fb28086e39cf33e5f0b0c25fd818f  tests/test_verification_binary.py
    a45b448ccb7c3af27c0a79fd2ec75b6dc220b37bb0eb271041e3b449fc96643e  tests/test_windows_temp.py
    e3e6de069066cc242e7191e0e90fabd45e7e2abbc5d11825090ecc12f58b6ac9  tests/test_worker_handoff.py
    2d03c9e02f792ff501f729f7926392b84f6414e67f9531c4346fe424b9959a15  tests/test_worker_knowledge.py
    6c798deda20d002f58b728578ea0d7d1485b9852654c18760df469f4f617ee36  tests/test_workspace_bytes.py
    56d5ddb06418603b3aafdca406087bb0cf6a1998bd3e42a1151fdbd65799ab3f  tests/test_workspaces.py
    d85f633fb32b3e0b8fc7c16e47f87c3bcf9ac26d13bc226d646f083429147935  tests/worker_context_probe.py

</details>

## Shared validation

uv run pytest -q tests/test_repair_measurements.py --basetemp ../rmcheck --tb=short exited 1 at the intended intermediate stage. All 50 checks outside callback drift passed. Eight decision-window controls remained RED.

## Decision binding

uv run pytest -q tests/test_repair_measurements.py --basetemp ../rmgreen --tb=short exited 0. Measured identity captured before callbacks, tied to the report and rechecked before and after positive votes on both paths.

## Focused integration

uv run python -B scripts/production_rehearsal.py pin returned 740cbc85b506f15adda4fe24a0108184e0606e916516ef075c23c9bf81a1c802 (exit 0). Kept the shared reference reader and validator without further refactoring. uv run pytest -q tests/test_repair_measurements.py tests/test_context_efficiency.py tests/test_rehearsal_costs.py tests/test_assessment_evidence.py tests/test_successor_assessment.py tests/test_successor_feature_binding.py --basetemp ../rmfocus --tb=short exited 0. All frozen files matched.

## Review

Reviewed the six delta scenarios against the operator and 121 passing focused cases.

- Both sides substituted and incomplete receipts. Each sample is compared with the reviewed fixture. A shared wrong digest fails, and errors name the pair, side and field without payloads.
- Cheaper measurements and misleading summaries. Exact field types and values reject booleans, rounded counts and implausible savings. Shape, side order, units and independently calculated spread are checked.
- Stable and changed reports. The initial digest binds the report across matrix resolution and a positive decision. The eight drift cases that failed at the intermediate stage passed on rerun, with no duplicate decision.

Code review found no outstanding issue in scope. The same reader checks fresh generation and assessment. No runtime, authority, accounting or dependency changes. An exact copy alone cannot establish execution. Require a fresh comparison with a reviewed source pin before milestone assessment. Strict delta validation passed.

## Fresh comparison and final checks

Independently recomputed the focused integration pin. The clean reference was d7a76f59ff0a8a84d456b3339efc1c82d923c9fd.

`uv run python -B scripts/production_rehearsal.py compare --pin 740cbc85b506f15adda4fe24a0108184e0606e916516ef075c23c9bf81a1c802 --reference ../ref10 --output ../rmcmp` exited 0. Measurement digest 05b4e006d376ae2b7bb051e55cc86e67749b6677c24208771cd2fb26e1aba860. All five compatibility cases and three repair pairs matched the retained comparison. Only the source pin changed.

Fresh Python process, synthetic assessment over 122 rows. The unchanged control reached one simulated positive decision. Altered result, original, units, counts, spread, missing response and the one-sided result control each failed at the corresponding field with zero decisions. Original measurement digest unchanged in memory and on disk.

- `uv run pytest -q --basetemp ../rmfull --tb=short` exited 0. 1734 passed in 2286.31s.
- `uv run langgraph dev --allow-blocking --no-browser --port 20787` listed unity_coder through assistants search and returned its compiled graph with 13 nodes. Discovery probe exited 0 and stopped the temporary server.
- `pnpm exec openspec validate revalidate-repair-measurements --strict` exited 0.
- HEAD, index, ledger and all 239 frozen files matched. Only the operator, operator guide, three authorized setups, two new test inputs (suite and reference), task list and this report differed from the initial inventory.

No live dispatch, spending, delivery or owner readiness vote. Parent task 5.1 remains pending separate Verify, sync, archive and reassessment.

## OpenSpec Verify — 2026-12-29

Completeness passed. All five planning artifacts, 12 tasks, three requirements and six scenarios accounted for. Correctness passed. The reference reader and validator in scripts/production_rehearsal.py:44–100 check both sides, receipts, shape, types and recomputed variation. Assessment at lines 240–310 checks the same envelope and binds the original digest across decisions. tests/test_repair_measurements.py:20–98 covers paired substitution, missing or altered receipts, unsupported savings, summary drift, stable votes and mutation. Coherence passed. Offline controls retain the existing protocol and authority boundaries.

The six focused suites passed again (121 tests, private basetemp ../rmverify). Strict change validation passed. Rechecked the frozen inventory and ledger against Apply. The full regression and graph results above are from Apply. No critical issues, warnings or suggestions. This resolves W2 within scope. Execution provenance still requires fresh comparison and the parent assessment remains separate.
