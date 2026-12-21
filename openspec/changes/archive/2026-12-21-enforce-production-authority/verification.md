# M02 production authority evidence

## Starting state

git rev-parse HEAD returned 45e4b658ead8edbfa6a17347d17666c3800d2d23 on codex/enforce-production-authority. git status --porcelain -uall showed only the expected AGENTS.md and QUICKSTART.md guide edits and six OpenSpec planning files. git diff --exit-code 45e4b65 -- src/unity_coder docs/decisions.md exited 0. Compared all 13 other worktrees to the pre-M02 record by HEAD, branch, logical index, pending status and SHA-256 of each of 39 pending paths. No drift. Rollback uses a fresh isolated checkout at the starting revision with the M01 preservation materials retained. Stop admissions and reconcile live effects first. Do not roll back revocations or usage.

## Frozen tests

uv run pytest -q tests/test_production_authority.py tests/test_authority_dispatch.py tests/test_authority_steering.py tests/test_authority_disclosure.py tests/test_authority_review.py exited 2 before implementation. Five module collection failures identified the missing unity_coder.core.authority boundary. Record the complete SHA-256 freeze below. Implementers cannot change this set.

- tests/test_production_authority.py 356D2E5E7032281BCE330D4E11821CF3C1D7C5B8BADF90A5191EC471B4251BB9
- tests/test_authority_dispatch.py C8A74C4B84E27CE8FDF72063020D9B4459D3E4583EF4C6F62232C4FE2F12A950
- tests/test_authority_steering.py 84434A15588F2B5F8FD48C441FB314B8326AC4404446479BE32A37260175AD21
- tests/test_authority_disclosure.py 1F5B8FF934359015A0889AD1AAAC8349112213B05AA3A19DE10EEC8F34FD899F
- tests/test_authority_review.py 5B68BC67C0BE423F92E9346AA42A080F82E9BB625CD7C249F5C9635EB91B6605
- tests/fixtures/production_authority/grants.json 9449405ACCB5475D35603A61C9042F78911C3A3B74C3A0303D5AC341FBD4E940

## Host fixture compatibility finding

uv run pytest -q tests/test_production_authority.py tests/test_delegated_apply.py --tb=short exited 1 with 22 passing cases and one failure. test_cli_resumes_authenticated_pass_without_marking_tasks in tests/test_delegated_apply.py registers a synthetic CLI host that provides only the legacy executor and planning context. Its expected wait report is absent because the new installed-host authority check stops before execution. The credential used later for final acceptance cannot supply pre-dispatch authority. Keep the original lifecycle assertions, require an explicitly scoped synthetic mandate for the positive case and verify denial separately for missing authority. Task 2.1 remains open pending fixture reconciliation. All six frozen input digests still match.

Owner authorized an explicit synthetic host mandate and a missing-mandate denial case. Original lifecycle assertions preserved. Refrozen before resuming implementation. tests/test_delegated_apply.py SHA256 DF681DC3E5B52FD63D2BC927488F18C48C36737011BE021B57E5FA06C2A87808. Original six hashes unchanged.

## Focused checks and owner decision

All commands below used uv run pytest -q with --tb=short in the isolated checkout.

- tests/test_production_authority.py tests/test_delegated_apply.py passed 24 cases.
- tests/test_authority_dispatch.py tests/test_budget.py tests/test_recovery.py passed 28 cases.
- tests/test_authority_steering.py tests/test_executor_graph.py passed 11 cases.
- tests/test_authority_disclosure.py passed 4 cases.
- tests/test_authority_review.py tests/test_final_review.py -k review passed 18 cases.
- tests/test_authority_review.py tests/test_human_review.py tests/test_production_review_delivery.py passed 35 cases.

The restored-policy byte comparison first failed in three cases because a refusal mutated history. Content-addressed refusal records now sit beside the unchanged original. The first combined Judge run had two expected failures before component decisions existed. The rerun passed. The human review module reports the existing TestResult collection warning.

The five modules from task 1.7 passed 32/32 before and after refactoring and again after the dispatch review. All seven frozen hashes matched. Moved worker authority ahead of durable intent creation and centralized completion admission so recovery follows the same check.

The owner accepted the offline AUT-004 demonstration in this session. Synthetic reviewer1 accepted only visual on candidate1 with contrast polish deferred. The stored decision remained pending, with no behavior decision. Completion failed for the original and changed candidate. Changed evidence blocked a subsequent decision and retained the original record. A separate run with both decisions passed. Only candidate1 to sandbox matched the transfer grant. Changed target, merge, push and release were refused. No downstream operation ran.

The separate reviewer audit identified reader, model-judge, reason independent and hashed material references. The transport observed criteria, spec, evidence and candidate. Optional author notes were withheld. A mandatory restricted capture stopped review. No private payload appeared in that audit.

## Integrated verification

The candidate is the uncommitted M02 worktree on the starting commit above. SHA-256 of the 21 changed source, test and documentation entries is b8c34af04b16cd692f83da6ae20d9f8edcee87017f4d718f1eae87ce2423ab52. Sort the distinct modified and untracked paths under src, tests and docs. Hash their UTF-8 manifest with lowercase file SHA-256, two spaces, Git path and LF per entry. This excludes planning records and the pre-existing guide edits.

Windows x64, Python 3.12.16, uv 0.13.9, OpenSpec 2.0.0. Offline dependency resolution, scrubbed provider credentials, telemetry disabled and private short temporary roots. No Unity or live provider needed.

- uv sync --frozen exited 0 with 93 packages checked.
- uv run pytest -q exited 0 with 785 passed in 831.25 seconds. The sole warning is the existing TestResult collection warning in test_human_review.
- uv run langgraph dev --allow-blocking --no-browser --no-reload --host 127.0.0.1 --port <free-port> listed unity_coder through loopback POST /assistants/search with HTTP 200. First cleanup raced an already exited child. Confirmed all owned processes exited and repeated discovery with verified listener closure.
- pnpm exec openspec validate enforce-production-authority --strict exited 0. git diff --check passed.
- Rechecked the seven frozen files, the unchanged M02 index, the original guides and the 13 protected worktrees including all 39 pending paths. Only tasks.md changed among pre-existing M02 inputs. No commit, stash, push or migration.

## Scenario and traceability review

Each row describes this change's evidence only. Test module names below omit the tests/test_ prefix and .py suffix.

| ID | Evidence and boundary |
| --- | --- |
| AUT-001 | production_authority and delegated_apply demonstrate the owned edit, frozen and foreign refusal, planner, Architect and human referrals, plus refusal before any unbound installed-host effect. |
| AUT-002 | authority_dispatch exercises two sends, replay, revocation, third refusal and independent C. Two contenders for one grant make one call. Revocation after reservation settles zero. Missing receipt holds 1028 input and 32 output. Invalid or restored copies remain byte-identical. |
| AUT-003 | authority_disclosure observes only approved code. Changed upstream, endpoint, unapproved CLI context, missing rights, altered bytes and required missing evidence block. Optional motion is withheld. |
| AUT-004 | authority_review and the human decision above demonstrate partial approval, changed evidence, retained history, scoped completion and destination-specific transfer permission. |
| AUT-005 | authority_steering, executor_graph and the combined process probe below demonstrate status, pause, reconciliation, scope change, run cancellation and independent progress. |
| JDG-002 | authority_review and final_review demonstrate independent identity, session, model and read-only constraints, original material, authorship exclusion and the separate route audit. Judge readiness still waits for human decisions. |
| A4 | Product referral and intervention exercise preserve independent C. Candidate acceptance confers no downstream authority. |
| B1 | Frozen writes stay blocked. The fixture conflict returned to planning. No new correction taxonomy in this change. |
| C1 | No diagnostic serialization claim. Reserved for preserve-repair-evidence. |
| C2 | Partial. Synthetic assertions, capture and motion rights and denial covered. Exact diagnostic propagation and reproduction remain open. |
| C3 | Existing per-unit behavior retained. Shared attribution and finding identity remain open. |
| C4 | Partial. Judge independence and mutation denial covered. Duplicate handling, final capacity and bounded escalation remain open. |
| E1 | External rights and route checks only. No asset discovery or production exercise. |
| E5 | Separate authenticated review decisions only. No Editor or player journey. |
| F1 | Two fresh interpreter restarts reused an admitted receipt and retained cancellation. No recovery of unverifiable work. |
| F3 | Unknown dispatch holds and fallback refusal covered. No live replacement or new recovery policy. |
| F4 | No renewal on resume. Existing ledger limits and charges retained. Successor windows remain separate. |
| F6 | Read-only status, private roots and worktree comparison. No live resource recovery exercise. |
| H1 | Frozen host fixtures, transport spies, deterministic clocks and isolated repositories. No subscription requests or billable tokens. |
| I3 | Refused restored policy is unchanged. Changed evidence cannot spend prior acceptance. Earlier historical material remains separate from authority. |

### Combined steering and replay probe

Ran uv run python - against the frozen authority_dispatch and production_authority helpers on a private temporary root. Started B under A, queried A without changing bytes, referred the product decision to the human, paused A and observed dependent B pause. Cancelled B, denied further A and B attempts, then completed independent C before releasing the outstanding B transport. B settled and was quarantined. Exactly two synthetic sends charged 10 input and 4 output. Two fresh Python processes each observed pause, cancel and active respectively. Both rejected B and replayed C with zero sends and unchanged totals.

### Implementation review

Checked installed-host binding and real model clients, contract and ledger identity, reservation and revocation ordering, interrupted receipts, replay, stage recovery and both completion entry points. The operation guard encloses admission and settlement. The authority lock ends before provider I/O. Reservation and revocation do not nest locks. Duplicate stage work uses durable effect receipts. A mismatched ledger or missing receipt requires reconciliation. Decisions and audit references stay separate from model prompts.

The trusted host must authenticate issuers, resolve aliases and contributor identities, provide the dependency map and label original bytes and rights. The private policy checksum detects damage and does not authenticate an untrusted host. Historical unguarded offline callbacks are test seams. Installed production hosts require explicit enrollment. No external host migration, live CLI, model billing, actual transfer or publication was exercised. M02 remains open for preserve-repair-evidence.

## OpenSpec Verify

| Dimension | Result |
| --- | --- |
| Completeness | All five artifacts done, all 19 tracked tasks checked, all six added requirements present. |
| Correctness | All 17 scenarios mapped to implementation and offline evidence. The fresh focused run passed 32 tests. All seven frozen inputs and the 21-file implementation manifest matched the full run above. |
| Coherence | All six design decisions reviewed. Portable core, guarded private records, existing receipt and lease handling, host authentication and independent review follow the established boundaries. |

Paths below are relative to src/unity_coder/core unless specified otherwise. Scenario order follows the delta.

| Requirement | Implementation | Scenario evidence |
| --- | --- | --- |
| Decision rights | authority.py:210-233, execution_host.py:34-46, src/unity_coder/delegated_apply.py:174-207 | Private and protected edits, referrals and unbound dispatch in test_production_authority and test_delegated_apply. |
| Standing grants | authority.py:169-181 and 284-315, model_calls.py:65-121 | Reuse, revocation before and during calls, restart and mismatches in test_authority_dispatch. |
| Disclosure | authority.py:247-283, model_calls.py:75-105 | Code, restricted capture, fallback and invalid evidence in test_authority_disclosure. |
| Human decisions | review.py:83-203, local_executor.py:241-251 | Partial acceptance, revision changes and transfer isolation in test_authority_review and the accepted demonstration. |
| Steering | executor.py:78-93, authority.py:182-209, local_executor.py:374-419 | Status, pause, dependent cancellation and scope revision in test_authority_steering and the process probe. |
| Judge isolation | authority.py:235-275, local_executor.py:495-508, final_review.py:39-49 | Self-review, restricted access and recommendation limits in test_authority_review and test_final_review. |

No critical issues or warnings for the agreed offline scope. One test improvement for the next fixture cycle is to give the negative reviewer cases in tests/test_authority_review.py:38 the same complete packet as the positive case at line 17. That isolates identity rejection from missing-material rejection. Keep the current freeze intact. Live provider and publishing behavior remain outside this assessment.

Strict change validation passed before sync. The new main spec preserved the purpose and all requirements and scenarios. All seven main specs passed strict validation.
