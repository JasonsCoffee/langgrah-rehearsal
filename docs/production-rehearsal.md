# Production rehearsal

## Acceptance index

Read each scenario at its linked source, including negative controls. Test names below expand to tests/test_<name>.py. Run the indicated family plus the full offline suite. Each decision and engineering row requires its own source check and all listed capability rows, including their test families and methods. Use task 5.3 to reconcile every row. H3 additionally requires 5.2 and live smoke receipts. J1–J4 require the paired reports from 2.4–2.5. A test family is a starting point, never proof by association.

| Scenario | Methods | Apply tasks | Tests or linked rows | Evidence source |
|---|---|---|---|---|
| [Q1 Organization](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q1-organization) | Live, Offline, Review | 5.3 | ARC-001, ARC-002, ARC-003, ARC-004, TOL-001, ART-005, DEV-001 | source check and linked evidence |
| [Q2 Authority](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q2-authority) | Live, Offline, Review | 5.3 | AUT-001, AUT-002, AUT-003, AUT-004, AUT-005, GDM-002, GDM-003, COL-001, EXE-005, TOL-003, VER-001, VER-002, JDG-002, KNW-005, RES-002, DEV-002, DEV-005, DEL-002, DEL-004 | source check and linked evidence |
| [Q3 Design conversion](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q3-design-conversion) | Offline, Review | 5.3 | GDM-001, GDM-002, GDM-003, GDM-004, GDM-005, PLN-001, PLN-003, PLN-004, PLN-005, VER-001, KNW-001, DEV-003, DEL-002, DEL-003 | source check and linked evidence |
| [Q4 Decomposition](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q4-decomposition) | Live, Offline, Review | 5.3 | ARC-002, PLN-001, PLN-002, PLN-003, PLN-004, PLN-005, COL-003, EXE-001, ART-002, ART-004, VER-002, RES-003, DEL-001 | source check and linked evidence |
| [Q5 Collaboration](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q5-collaboration) | Offline, Review | 5.3 | AUT-001, GDM-003, GDM-004, PLN-002, COL-001, COL-002, COL-003, COL-004, JDG-004, KNW-002, KNW-005, RES-003, DEL-001 | source check and linked evidence |
| [Q6 Tools](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q6-tools) | Live, Offline | 5.3 | ARC-001, ARC-002, AUT-003, TOL-001, TOL-002, TOL-003, TOL-004, ART-001, ART-002, ART-003, ART-004, ART-005, VER-004, KNW-003, RES-005, DEV-001 | source check and linked evidence |
| [Q7 Verification](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q7-verification) | Live, Offline, Review | 5.3 | AUT-004, PLN-004, COL-003, EXE-003, TOL-004, ART-002, ART-003, ART-004, ART-005, VER-001, VER-002, VER-003, VER-004, VER-005, VER-006, JDG-003, JDG-005, DEV-004, DEV-005, DEL-001 | source check and linked evidence |
| [Q8 Judges](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q8-judges) | Offline, Review | 5.3 | EXE-003, JDG-001, JDG-002, JDG-003, JDG-004, JDG-005, RES-002, RES-006 | source check and linked evidence |
| [Q9 Execution](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q9-execution) | Offline | 5.3 | ARC-004, AUT-002, AUT-005, PLN-002, PLN-005, COL-004, EXE-001, EXE-002, EXE-003, EXE-004, EXE-005, TOL-002, VER-005, JDG-003, JDG-004, KNW-006, RES-001, RES-004, RES-005, DEV-002, DEL-004 | source check and linked evidence |
| [Q10 Knowledge](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q10-knowledge) | Live, Offline, Review | 5.3 | ARC-003, ARC-004, GDM-001, GDM-004, COL-002, COL-004, ART-001, VER-003, KNW-001, KNW-002, KNW-003, KNW-004, KNW-005, KNW-006, DEV-004, DEL-003 | source check and linked evidence |
| [Q11 Resources](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q11-resources) | Live, Offline, Review | 5.3 | AUT-002, AUT-003, PLN-003, EXE-001, EXE-004, ART-001, JDG-001, JDG-005, KNW-004, RES-001, RES-002, RES-003, RES-004, RES-005, RES-006, DEV-003 | source check and linked evidence |
| [Q12 Developer experience](superpowers/specs/2026-12-21-rehearsal-next-generation-design.md#q12-developer-experience) | Live, Offline, Review | 5.3 | AUT-004, AUT-005, GDM-005, EXE-002, EXE-005, VER-006, RES-006, DEV-001, DEV-002, DEV-003, DEV-004, DEV-005, DEL-002, DEL-003, DEL-004 | source check and linked evidence |
| [ARC-001](framework-capabilities.md#arc-001) Portable core | Offline | 5.2 | adapters framework_baseline framework_compatibility | offline case results |
| [ARC-002](framework-capabilities.md#arc-002) Specialist discovery | Offline | 5.2 | adapters framework_baseline framework_compatibility | offline case results |
| [ARC-003](framework-capabilities.md#arc-003) Repository boundaries | Review | 4.2–4.7 | adapters framework_baseline framework_compatibility | scoped decision records |
| [ARC-004](framework-capabilities.md#arc-004) Durable formats | Offline | 5.2 | adapters framework_baseline framework_compatibility | offline case results |
| [AUT-001](framework-capabilities.md#aut-001) Decision rights | Offline | 5.2 | production_authority authority_review | offline case results |
| [AUT-002](framework-capabilities.md#aut-002) Standing grants | Offline | 5.2 | production_authority authority_review | offline case results |
| [AUT-003](framework-capabilities.md#aut-003) External disclosure | Offline | 5.2 | production_authority authority_review | offline case results |
| [AUT-004](framework-capabilities.md#aut-004) Candidate authority | Review | 4.2–4.7 | production_authority authority_review | scoped decision records |
| [AUT-005](framework-capabilities.md#aut-005) Human steering | Offline | 5.2 | production_authority authority_review | offline case results |
| [GDM-001](framework-capabilities.md#gdm-001) Source register | Offline | 5.2 | game_design design_sync_history | offline case results |
| [GDM-002](framework-capabilities.md#gdm-002) Normalized intent | Offline | 5.2 | game_design design_sync_history | offline case results |
| [GDM-003](framework-capabilities.md#gdm-003) Conflict resolution | Review | 4.2–4.7 | game_design design_sync_history | scoped decision records |
| [GDM-004](framework-capabilities.md#gdm-004) Incremental synchronization | Offline | 5.2 | game_design design_sync_history | offline case results |
| [GDM-005](framework-capabilities.md#gdm-005) Feature selection | Offline | 5.2 | game_design design_sync_history | offline case results |
| [PLN-001](framework-capabilities.md#pln-001) Playable decomposition | Offline | 5.2 | contract_compiler production_planning | offline case results |
| [PLN-002](framework-capabilities.md#pln-002) Interface graph | Offline | 5.2 | contract_compiler production_planning | offline case results |
| [PLN-003](framework-capabilities.md#pln-003) Adaptive sizing | Offline | 5.2 | contract_compiler production_planning | offline case results |
| [PLN-004](framework-capabilities.md#pln-004) Contract generation | Offline | 5.2 | contract_compiler production_planning | offline case results |
| [PLN-005](framework-capabilities.md#pln-005) Successor planning | Offline | 5.2 | contract_compiler production_planning | offline case results |
| [COL-001](framework-capabilities.md#col-001) Structured exchanges | Offline | 5.2 | worker_handoff production_artifacts | offline case results |
| [COL-002](framework-capabilities.md#col-002) Replaceable sessions | Offline | 5.2 | worker_handoff production_artifacts | offline case results |
| [COL-003](framework-capabilities.md#col-003) Artifact publication | Offline | 5.2 | worker_handoff production_artifacts | offline case results |
| [COL-004](framework-capabilities.md#col-004) Change propagation | Offline | 5.2 | worker_handoff production_artifacts | offline case results |
| [EXE-001](framework-capabilities.md#exe-001) Ready work | Offline | 5.2 | production_scheduling resume_transitions | offline case results |
| [EXE-002](framework-capabilities.md#exe-002) Durable execution | Offline | 5.2 | production_scheduling resume_transitions | offline case results |
| [EXE-003](framework-capabilities.md#exe-003) Targeted repair | Offline | 5.2 | production_scheduling resume_transitions | offline case results |
| [EXE-004](framework-capabilities.md#exe-004) Recovery authority | Offline | 5.2 | production_scheduling resume_transitions | offline case results |
| [EXE-005](framework-capabilities.md#exe-005) Unattended progress | Offline | 5.2 | production_scheduling resume_transitions | offline case results |
| [TOL-001](framework-capabilities.md#tol-001) Capability negotiation | Offline | 5.2 | creative_tools tool_sessions | offline case results |
| [TOL-002](framework-capabilities.md#tol-002) Session ownership | Offline | 5.2 | creative_tools tool_sessions | offline case results |
| [TOL-003](framework-capabilities.md#tol-003) Controlled scripting | Live | 4.2–4.5 | creative_tools tool_sessions | tool and build receipts |
| [TOL-004](framework-capabilities.md#tol-004) Runtime observation | Live | 4.2–4.5 | creative_tools tool_sessions | tool and build receipts |
| [ART-001](framework-capabilities.md#art-001) Creative sourcing | Live | 4.2–4.5 | creative_sourcing character_preview character_motion character_integration character_media | tool and build receipts |
| [ART-002](framework-capabilities.md#art-002) Editable 3D assets | Live | 4.2–4.5 | creative_sourcing character_preview character_motion character_integration character_media | tool and build receipts |
| [ART-003](framework-capabilities.md#art-003) Animation production | Live | 4.2–4.5 | creative_sourcing character_preview character_motion character_integration character_media | tool and build receipts |
| [ART-004](framework-capabilities.md#art-004) Scene and UI assembly | Live | 4.2–4.5 | creative_sourcing character_preview character_motion character_integration character_media | tool and build receipts |
| [ART-005](framework-capabilities.md#art-005) Additional media | Live | 4.2–4.5 | creative_sourcing character_preview character_motion character_integration character_media | tool and build receipts |
| [VER-001](framework-capabilities.md#ver-001) Frozen verification plan | Offline | 5.2 | creative_baselines integrated_comparison integrated_journey | offline case results |
| [VER-002](framework-capabilities.md#ver-002) Baseline inheritance | Review | 4.2–4.7 | creative_baselines integrated_comparison integrated_journey | scoped decision records |
| [VER-003](framework-capabilities.md#ver-003) Reference promotion | Review | 4.2–4.7 | creative_baselines integrated_comparison integrated_journey | scoped decision records |
| [VER-004](framework-capabilities.md#ver-004) Repeatable comparison | Live | 4.2–4.5 | creative_baselines integrated_comparison integrated_journey | tool and build receipts |
| [VER-005](framework-capabilities.md#ver-005) Blocking verdicts | Offline | 5.2 | creative_baselines integrated_comparison integrated_journey | offline case results |
| [VER-006](framework-capabilities.md#ver-006) Product verification | Live | 4.2–4.5 | creative_baselines integrated_comparison integrated_journey | tool and build receipts |
| [JDG-001](framework-capabilities.md#jdg-001) Review depth | Offline | 5.2 | integrated_review repair_reviews final_review | offline case results |
| [JDG-002](framework-capabilities.md#jdg-002) Reviewer isolation | Offline | 5.2 | integrated_review repair_reviews final_review | offline case results |
| [JDG-003](framework-capabilities.md#jdg-003) Actionable findings | Offline | 5.2 | integrated_review repair_reviews final_review | offline case results |
| [JDG-004](framework-capabilities.md#jdg-004) Convergence and dispute | Offline | 5.2 | integrated_review repair_reviews final_review | offline case results |
| [JDG-005](framework-capabilities.md#jdg-005) Quality evaluation | Review | 4.2–4.7 | integrated_review repair_reviews final_review | scoped decision records |
| [KNW-001](framework-capabilities.md#knw-001) Rebuildable knowledge | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [KNW-002](framework-capabilities.md#knw-002) Scoped source retrieval | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [KNW-003](framework-capabilities.md#knw-003) Asset registry | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [KNW-004](framework-capabilities.md#knw-004) Progressive previews | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [KNW-005](framework-capabilities.md#knw-005) Scoped learning | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [KNW-006](framework-capabilities.md#knw-006) Tiered retention | Offline | 5.2 | worker_knowledge asset_index production_retention | offline case results |
| [RES-001](framework-capabilities.md#res-001) Hierarchical accounting | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [RES-002](framework-capabilities.md#res-002) Provider routing | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [RES-003](framework-capabilities.md#res-003) Request sizing | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [RES-004](framework-capabilities.md#res-004) Forecast and redistribution | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [RES-005](framework-capabilities.md#res-005) Workstation capacity | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [RES-006](framework-capabilities.md#res-006) Efficiency accounting | Offline | 5.2 | ledger_reporting resource_admission context_efficiency | offline case results |
| [DEV-001](framework-capabilities.md#dev-001) Onboarding | Offline | 5.2 | production_controls playable_workspace playable_decisions | offline case results |
| [DEV-002](framework-capabilities.md#dev-002) Shared operations | Offline | 5.2 | production_controls playable_workspace playable_decisions | offline case results |
| [DEV-003](framework-capabilities.md#dev-003) Milestone interaction | Review | 4.2–4.7 | production_controls playable_workspace playable_decisions | scoped decision records |
| [DEV-004](framework-capabilities.md#dev-004) Visual workspace | Live | 4.2–4.5 | production_controls playable_workspace playable_decisions | tool and build receipts |
| [DEV-005](framework-capabilities.md#dev-005) Guided acceptance | Review | 4.2–4.7 | production_controls playable_workspace playable_decisions | scoped decision records |
| [DEL-001](framework-capabilities.md#del-001) Controlled integration | Offline | 5.2 | delivery_verify delivery_archive delivery_transfer | offline case results |
| [DEL-002](framework-capabilities.md#del-002) Formal Verify | Offline | 5.2 | delivery_verify delivery_archive delivery_transfer | offline case results |
| [DEL-003](framework-capabilities.md#del-003) Schema-aware archival | Review | 4.2–4.7 | delivery_verify delivery_archive delivery_transfer | scoped decision records |
| [DEL-004](framework-capabilities.md#del-004) Controlled delivery | Offline | 5.2 | delivery_verify delivery_archive delivery_transfer | offline case results |
| [A1](engineering-requirements.md#a-manual-operations) | Live, Offline | 5.3 | ARC-002, TOL-001, DEV-001, DEV-002, DEV-004 | source check and linked evidence |
| [A2](engineering-requirements.md#a-manual-operations) | Offline | 5.3 | ARC-002, PLN-002, EXE-001, TOL-002, RES-005 | source check and linked evidence |
| [A3](engineering-requirements.md#a-manual-operations) | Offline, Review | 5.3 | EXE-001, EXE-005, DEV-002, DEV-003 | source check and linked evidence |
| [A4](engineering-requirements.md#a-manual-operations) | Live, Offline, Review | 5.3 | AUT-001, AUT-002, AUT-004, AUT-005, GDM-002, GDM-003, GDM-005, COL-001, COL-004, EXE-005, TOL-003, DEV-002, DEV-003, DEV-005, DEL-002, DEL-003, DEL-004 | source check and linked evidence |
| [B1](engineering-requirements.md#b-contract-maintenance) | Offline, Review | 5.3 | AUT-001, GDM-002, GDM-003, PLN-004, PLN-005, EXE-003, VER-001 | source check and linked evidence |
| [B2](engineering-requirements.md#b-contract-maintenance) | Offline, Review | 5.3 | GDM-001, GDM-004, GDM-005, PLN-001, PLN-002, PLN-005, COL-004, KNW-003, DEV-005 | source check and linked evidence |
| [B3](engineering-requirements.md#b-contract-maintenance) | Offline, Review | 5.3 | GDM-003, GDM-004, PLN-005, COL-003, COL-004, VER-002, VER-003, VER-005, KNW-001, KNW-005, DEL-001, DEL-002 | source check and linked evidence |
| [B4](engineering-requirements.md#b-contract-maintenance) | Offline | 5.3 | PLN-004, PLN-005, VER-001 | source check and linked evidence |
| [C1](engineering-requirements.md#c-judge-feedback) | Offline | 5.3 | EXE-003, JDG-003 | source check and linked evidence |
| [C2](engineering-requirements.md#c-judge-feedback) | Live, Offline | 5.3 | AUT-003, COL-002, TOL-003, VER-004, JDG-002, JDG-003, KNW-002, KNW-005 | source check and linked evidence |
| [C3](engineering-requirements.md#c-judge-feedback) | Offline | 5.3 | AUT-001, COL-001, EXE-003, JDG-003, JDG-004 | source check and linked evidence |
| [C4](engineering-requirements.md#c-judge-feedback) | Offline, Review | 5.3 | JDG-001, JDG-002, JDG-004, JDG-005, RES-002 | source check and linked evidence |
| [D1](engineering-requirements.md#d-oversized-units) | Offline | 5.3 | PLN-001, PLN-002, PLN-003, RES-003 | source check and linked evidence |
| [D2](engineering-requirements.md#d-oversized-units) | Offline | 5.3 | COL-002, KNW-002, KNW-004, RES-003 | source check and linked evidence |
| [D3](engineering-requirements.md#d-oversized-units) | Offline | 5.3 | RES-003 | source check and linked evidence |
| [D4](engineering-requirements.md#d-oversized-units) | Offline | 5.3 | PLN-003, EXE-003, JDG-004, RES-003 | source check and linked evidence |
| [E1](engineering-requirements.md#e-multidisciplinary-production) | Live, Offline | 5.3 | AUT-003, ART-001, ART-005, KNW-003, KNW-004 | source check and linked evidence |
| [E2](engineering-requirements.md#e-multidisciplinary-production) | Live, Review | 5.3 | ART-001, ART-004, VER-002, VER-003 | source check and linked evidence |
| [E3](engineering-requirements.md#e-multidisciplinary-production) | Live, Offline | 5.3 | COL-003, TOL-004, ART-002, ART-003, ART-004, ART-005, KNW-003, DEL-001 | source check and linked evidence |
| [E4](engineering-requirements.md#e-multidisciplinary-production) | Live | 5.3 | TOL-004, ART-002, ART-003, ART-004, VER-004, DEV-004 | source check and linked evidence |
| [E5](engineering-requirements.md#e-multidisciplinary-production) | Live, Offline, Review | 5.3 | AUT-004, ART-004, VER-005, VER-006, JDG-005, DEV-004, DEV-005, DEL-001 | source check and linked evidence |
| [F1](engineering-requirements.md#f-recovery-and-budgets) | Offline | 5.3 | AUT-005, COL-002, EXE-002, EXE-004, DEV-002, DEL-004 | source check and linked evidence |
| [F2](engineering-requirements.md#f-recovery-and-budgets) | Offline | 5.3 | EXE-004, RES-001 | source check and linked evidence |
| [F3](engineering-requirements.md#f-recovery-and-budgets) | Live, Offline | 5.3 | AUT-002, AUT-003, EXE-004, ART-001, JDG-001, RES-002, RES-004 | source check and linked evidence |
| [F4](engineering-requirements.md#f-recovery-and-budgets) | Offline | 5.3 | AUT-002, RES-001, RES-004 | source check and linked evidence |
| [F5](engineering-requirements.md#f-recovery-and-budgets) | Live, Offline | 5.3 | RES-001, RES-002, RES-004, RES-006, DEV-004 | source check and linked evidence |
| [F6](engineering-requirements.md#f-recovery-and-budgets) | Live, Offline, Review | 5.3 | ARC-003, AUT-005, EXE-002, EXE-004, EXE-005, TOL-002, TOL-003, KNW-006, RES-005 | source check and linked evidence |
| [G1](engineering-requirements.md#g-source-consolidation) | Review | 5.3 | ARC-003 | source check and linked evidence |
| [G2](engineering-requirements.md#g-source-consolidation) | Review | 5.3 | ARC-003 | source check and linked evidence |
| [G3](engineering-requirements.md#g-source-consolidation) | Offline, Review | 5.3 | ARC-001, ARC-003, DEV-001 | source check and linked evidence |
| [G4](engineering-requirements.md#g-source-consolidation) | Offline, Review | 5.3 | ARC-003, KNW-006, DEL-003, DEL-004 | source check and linked evidence |
| [H1](engineering-requirements.md#h-framework-verification) | Offline | 5.3 | ARC-001, ARC-002, PLN-004, VER-001, VER-005, JDG-002, KNW-002 | source check and linked evidence |
| [H2](engineering-requirements.md#h-framework-verification) | Offline | 5.3 | ARC-004, EXE-001, EXE-002, TOL-002 | source check and linked evidence |
| [H3](engineering-requirements.md#h-framework-verification) | Live, Offline | 5.3 | TOL-001, TOL-004, ART-005, VER-006, DEV-001 | source check and linked evidence |
| [I1](engineering-requirements.md#i-compatibility) | Offline | 5.3 | ARC-004, GDM-001, GDM-004, KNW-001 | source check and linked evidence |
| [I2](engineering-requirements.md#i-compatibility) | Offline | 5.3 | ARC-004, KNW-006 | source check and linked evidence |
| [I3](engineering-requirements.md#i-compatibility) | Offline, Review | 5.3 | ARC-004, AUT-004, GDM-005, COL-003, VER-003, KNW-001, KNW-005, DEL-002, DEL-003 | source check and linked evidence |
| [J1](engineering-requirements.md#j-efficiency-measurement) | Offline | 5.3 | PLN-003, RES-006 | source check and linked evidence |
| [J2](engineering-requirements.md#j-efficiency-measurement) | Offline, Review | 5.3 | JDG-001, JDG-005, KNW-004, RES-004, RES-005, RES-006, DEV-003 | source check and linked evidence |
| [J3](engineering-requirements.md#j-efficiency-measurement) | Offline | 5.3 | RES-006 | source check and linked evidence |
| [J4](engineering-requirements.md#j-efficiency-measurement) | Live, Offline, Review | 5.3 | VER-006, JDG-005, RES-006 | source check and linked evidence |


## Matched offline measurements

From the framework checkout run `uv run python -B scripts/production_rehearsal.py pin`. Independently review the returned base and file fingerprint against the intended checkout. Then run `uv run python -B scripts/production_rehearsal.py compare --pin <reviewed-pin> --reference <clean-d7a76f5-checkout> --output <new-private-directory>`. A changed pin must fail before writing. Retain measurement.json privately. It contains a single matched pair for each M01 case and three deterministic M04 pairs. Recheck the quality gates with `uv run pytest -q tests/test_context_efficiency.py`. Publish only counts, limits, outcomes and digests. Never pool lexical counts, simulated byte counts and provider tokens. Review the raw inventory before any disclosure.


### Reviewing simulated compatibility

Compare both sides of all five cases with the pinned protocol. Keep calls,
repairs, confirmed and held amounts and the single sample count as JSON
integers. A boolean or a number written as 1.0 fails even if it compares
equal to an integer. Object key order may vary. Array order, outcomes,
units, limitations and the null variation for one pair must match exactly.

If the comparison is absent or invalid, withhold the vote. Retain the report
privately and repeat the pinned offline comparison in a new directory.
Never coerce fields to make a report pass. A simulated hold does not change
a provider reservation. Recovery requires no live calls.

### Reviewing the deterministic repair

The repair section contains three ordered pairs. Each starts with broad
context and full regeneration, followed by scoped context and a compact edit.
The lexical-v1 counter counts Unicode words and individual non-whitespace
punctuation or symbol characters with Python 3.12. The reported spread is
the largest range across repetitions for a single side and field (input or
output). The approved experiment has zero spread. These counts are offline
proxies. Keep them separate from provider tokens and simulated reservations.

The operator checks the normalized SHA-256 of
`tests/fixtures/production_rehearsal/repair-reference.json` and validates the
complete repair section at generation and assessment. The reviewed pairs
use 3713 input and 1751 output units for the broad side and 580 and 80 for
the scoped side. Both sides must match their own prompt and response hashes
and the same original and expected output bytes. The private sibling marker
appears only in broad context. Both use contract version 1.

If a check fails, retain the supplied report. Inspect the reported field,
sample and side privately. Verify the pinned workload and run the fresh
comparison above in a new directory. A matching reference alone cannot
prove a run happened. For an intentional experiment change, obtain review
of the new treatment, independently count the captured synthetic text and
verify the expected edit, gates and paired hashes before authorizing a
new reference. Never update the reference from an incoming report.

Measurements are bound to the proposed report before any review callbacks.
A change detected before presentation or after a positive decision blocks
readiness. Preserve earlier decisions and request a fresh assessment using
verified evidence. This process grants no additional execution rights.


## Rehearsal host and evidence

The trusted operator selects the registered synthetic host and pins its root, source brief, authorized project and task mapping before Apply. Require current dispatch, provider, session, budget and review authority. Operators must supply the existing delivery configuration plus a playable resolver for this route. Never permit a client to choose or omit that resolver. Use a dedicated state root and separate credentials. Interrupt between settled work and the next dispatch. Persist the checkpoint identity, settled operations and holds. Compare a fresh-process read before resuming. Stop on ambiguity. A replacement needs explicit authority.

Obtain an owner request against the inspected predecessor. Record its digest and affected checks. Rebuild the successor from the reviewed Git parent and repeat affected interactions, restarts, timing windows and calibrated media comparisons. Capture the source brief hash, contract, task IDs, run, revision, Git parent, build digest, policy, references and evidence at production. Require independent review and separate authenticated behavior and visual decisions in both review surfaces.

The trusted resolver revalidates raw receipts, credential scope and eligibility on every read. It returns the current Decisions book, binding and content resolver. The binding includes scope, contract, source, tasks, live and two SHA-256 references named provider and tool. Each points to a private, sanitized JSON receipt manifest with kind, live, scope, contract, source and observations. Preserve protected raw evidence under separate access controls. A simulated observation is ineligible. See [controlled delivery](controlled-delivery.md) for distinct Verify, sync, archive and transfer permits.

From a new trusted process use scripts/production_rehearsal.py functions reopen and assess. Supply the archived plan pin, local destination repository and checkpoint comparison with the owner revision. Reopen checks original proof objects and observes both refs without dispatch or transfer. Resolve each matrix record under current rights. Pin the evidence bytes, environment, inputs, policy, expected and observed outcomes, command, cost and measured framework candidate. Supply approved exclusions only. Bind owner acceptance to the exact report digest. The private full report includes ledger attribution. Export a redacted summary only.

### Rehearsing a read-only dependency

Use the scope and attribution checks in [production contracts](production-contracts.md#read-only-producer-in-a-scoped-successor). Supply reuse_source and reuse_coverage when opening LocalExecutionServices. The latter must authenticate current independent coverage for the exact review receipts, test selection, frozen configuration, owner revision and passing dependency evidence. Restore both callbacks on every restart. Keep the Git parent intact. The seed may change only published bundle paths. Preserve the producer as an active unit without work, write, send or integration grants. The verification host must report the producer's passing selection for the current revision to the scheduler.

Run `uv run pytest -q tests/test_dependency_reuse.py tests/test_dependency_reuse_apply.py` offline. Expect only consumer coding and refactoring, full checks over both units and separate behavior and visual decisions pending. An old pass for the consumer cannot satisfy new presentation obligations. The executor records dependency-scope and dependency-decision in the service effects journal. Reopen the same managed workspace under the run lease and reconcile the original operation. Missing rights, changed inputs, unrelated commits or altered receipts block continuation. Restore the original proof or return to planning. A protected finding requires a new scope decision. Do not add write grants to recover a read-only unit.

For the offline walkthrough run `uv run pytest -q tests/test_rehearsal_journey.py tests/test_playable_archive.py`. Expect scoped votes after restart, refusal of code-only rehearsal, wrong revision, unresolved work, duplicate transfer and changed report. This exercises synthetic work and disposable repositories only. No live dispatch or feature publication. Existing authority and archive readers remain unchanged. New proof fields are optional for ordinary sessions. Historical records without them cannot satisfy M10. No storage migration is required.

### Reconcile an exclusive replacement before dispatch

Use this only when one successor replaces every outstanding review obligation on an exclusive accounting path. Keep all runs in the original trusted state root. Stop workers and reconcile active or uncertain requests with authenticated evidence first. A competing feature, incomplete history or converted final review blocks this operation. Ordinary grants and renewal policy still apply elsewhere.

1. Enroll a pristine target with the original path and enrollment terms, the exact prior cycle history and one consecutive contract. Keep dispatch disabled. Do not preallocate a fourth review.
2. Call BudgetLedger.preview_successor with a unique key, authenticated actor, expiry in Unix seconds, source run IDs, cumulative coder and judge limits and the final input_tokens and output_tokens envelope. Inspect each ancestor, contract, prior consumption and retired protection. Preview grants no rights.
3. The trusted host must verify exclusive succession, dormant workers, all owner and parent permissions, current policy, expiry, reviewer independence and the exact preview against independently retained approval. Acquire the target RunLease, which covers the entire state root. Pass the preview, lease and current authorization callback to reconcile_successor. Never approve by comparing against an untrusted request alone. Release the lease after the operation.
4. Reopen report() and check handoffs, roles and resources. Rebind the provider policy and route to the same limits. Check actual subscription availability and execution authority separately before any request. Only a qualifying final Judge request converts protection. A superseded run remains readable and cannot dispatch.
5. Abort before publication on disagreement. After publication, version 2 requires a compatible reader. Recover a pending target mirror under the target lease with BudgetLedger.recover. Reopen and replay the identical approved operation with current authority. Never restore an older spending snapshot or discard missing evidence. Stop if any mirror conflicts.

Run `uv run pytest -q tests/test_successor_capacity.py tests/test_successor_capacity_restart.py` offline. The fixture preserves four calls per role, 90,290 input and 8,457 output. With eight coder and seven Judge calls authorized in total, four coder and three Judge calls remain. One Judge call protects 200,000 input and 50,000 output. Six calls remain spendable subject to other limits. The two retired excess envelopes release unused capacity without refunding usage.

## Post-review revision

Keep the order of verification explicit. For a read-only producer, establish its
passing proof before scheduling the writable consumer. For a read-only consumer,
preserve its assignment, interface and bytes. Pin the reviewed parent and an exact
list of approved test value replacements. Freeze the new expectations and review
coverage independently. Pass consumer_failures only from the trusted host. It
must explain every mapped failure from prior producer values. A failing baseline
neither grants write access nor satisfies the consumer. Unexplained failures,
partial results and changed assertions return to planning.

Schedule only the producer under separate grants. Check both units at integration
and after refactoring. Resolve consumer satisfaction from the integrated full
suite on the current commit. Reopen the original receipts and frozen inputs
before advancing. Stop on drift, rollback, lost rights or findings requiring a
consumer edit. Obtain fresh final review and both human decisions.

### Settled final review

Ordinary transfer still refuses a converted final. For a single reviewed source
on an exclusive path, install BudgetLedger.settled_review on the successor. The
trusted resolver must reopen the bound request and provider settlement, candidate
files, successful full verification, independent verdict and both owner decisions.
Return only their identities and authenticated facts for that source. Require
matching execution and playable revision requests on the same candidate. Refuse
acceptance, cancellation, unresolved usage or a competing obligation. Keep the
evidence immutable under the run lease. Never accept evidence supplied by a worker.

Preview and separately authorize the exact plan before publication. Under the
lease resolve the evidence again and compare against current accounting under
lock. Preserve the converted predecessor and all charges. Only the successor
can spend. For example, with 6 of 8 coder and 7 of 10 Judge calls used, reserve
one of the three remaining Judge calls. With 150632 of 2400000 input and 17184
of 600000 output used, protecting 200000 input and 50000 output leaves at most
2049368 input and 532816 output for four other calls. Check narrower limits too.

Recover an interrupted projection from the shared ledger. Replay the original
operation key and exact plan only. For rollback disable further transitions,
retain version 3 readers and preserve every receipt. Never rewrite a settled
final as unused or replay generation to recover accounting.

## Assessing a restart across revisions

Run `uv run python scripts/production_rehearsal.py pin` from the framework
checkout and retain the printed source digest. Use the operator API in that
script for assessment. The pin identifies measurement inputs only.

For one run, pass the existing before, resumed and revision records to
`reopen`. For a later delivery, also pass a trusted host callable as
`resolve_history`. Never deserialize a callback or trust a submitted chain.
The host must check current inspection rights on every read and raise
PermissionError for denial or KeyError for missing evidence. Use a stable
feature snapshot. The reader returns JSON-compatible values for these keys.

- `before` and `resumed` are independently normalized observations from the
  saved interruption and the new process. Match the original run, checkpoint
  digest, ordered settled operation IDs and empty holds. Never copy one to
  stand in for the other.
- `ledger` is the complete ledger_report.report for the feature including
  handoffs. Validate the original ledger, mirrors and enrollment first.
  Keep all attempts, including rejected work and outstanding reservations.
- `receipt/<run>/<operation>` returns the execution ledger digest of the
  corresponding entry after checking its request, outcome and amounts against
  the native settlement evidence. Do not hash the supplied report as proof.
- `revision/<target>` returns the authenticated transition. Check the owner
  decision, selected predecessor, reviewed source, authorized seed changes,
  resulting candidate, request and invalidations against retained originals.
  Verify the approved handoff under its original authority. Return project and
  feature accounting keys, source and target runs, integer version, previous
  and contract digests, seed provenance, owner decision, handoff and snapshot
  digests, plus revision with parent, candidate, request and invalidated scope.
  Use keys seed, owner, handoff and snapshot for the four evidence digests.
- `snapshot/<target>` independently returns the approved snapshot digest
  after resolving the predecessor chain and exact version dependencies via
  Snapshots.resolve with the enrolled adapter rules and authorized ceiling.

Supply the one complete ledger report and a zero-argument `refresh` callable
to `assess`. It must repeat `reopen` from original storage, including the
current archive, destination and witness checks. Keep private bytes local.
Treat a missing link, access failure or changed report as a blocked assessment.
Record the affected key and restore only authorized access to original evidence.
Do not rebuild history, renew spending or repeat delivery. No assessment
issues a mandate.

When the ledger feature differs from the OpenSpec change, the host must
resolve `trace/<final-run>` from the authenticated production plan. Return
the verified contract digest under `contract` and the original criterion map
under `trace`. The selected criterion must have one matching contract link,
with the same anchor, task and units. Refresh this binding with the rest of
the evidence. Missing or conflicting links block assessment. Keep the ledger
key unchanged when calculating cost per accepted feature.

## Evidence checks at the readiness decision

Use the same authorized readers for the full assessment. The operator takes
a detached copy of the matrix records and evaluates coverage once. If the
report is eligible, it checks the original records and reads evidence and
exclusion rights again before asking the owner. After a positive vote it
checks them once more before returning acceptance. A decline ends review.
An outstanding hold or an initially blocked report never needs a vote.

Readers must supply consistent observations under current rights or signal
uncertainty. Resolve each locator to its current bytes. Return no evidence
when access is unavailable. Confirm each claimed exclusion explicitly on each
pass. Do not cache a prior authorization. Sequential reads cannot guarantee
an atomic snapshot across independent stores. A host that detects concurrent
changes must withhold eligibility.

If the operator reports changed or unavailable evidence, use the listed
matrix IDs to inspect the affected observations and dependent claims under
current permissions. Keep the original report and any vote in the audit
history. Repair access or obtain new evidence under separate authority, then
assess again and request a fresh decision. Never carry a vote over to a
replacement report. No assessment authorizes generation or delivery.
