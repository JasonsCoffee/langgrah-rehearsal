# OpenSpec Verify — verify-controlled-delivery

| Dimension | Result |
| --- | --- |
| Completeness | Superpowers, 5/5 artifacts and 21/21 tracked tasks complete. Six added requirements mapped. |
| Correctness | 6/6 requirements, 15/15 scenarios covered by implementation and evidence. |
| Coherence | Existing host authority, private evidence, portable paths and local Git recovery conventions retained. |

## Implementation and scenario checks

1. **Reconcile only accepted tasks** (1–2). src/unity_coder/delivery_planning.py:64–84 and 145–193 restrict the operation to the trusted Architect session and current grant. src/unity_coder/openspec_verify.py:22–59 checks unique source locations and identities. tests/test_delivery_verify.py:80–160 covers two schemas, replay, omitted or duplicate tasks and concurrent edits.
2. **Verify the complete record** (3–4). src/unity_coder/openspec_verify.py:66–130 and delivery_planning.py:86–144 check the parent, clean completion, contract chain, mapped tasks, scoped votes, suite and Judge. The same tests check lost decisions, wrong reviewers, revision changes and interrupted proof publication. Reopening reused the exact proof without inference.
3. **Honor the authorized archive plan** (5–7). src/unity_coder/delivery_archive.py:68–128 and 157–215 use the pinned schema preview, independent choice and archive authorization, guarded sync and checked move. tests/test_delivery_archive.py:25–92 covers conflicts, missing authority, sync interruption and explicit skip. The operator authorized and accepted the disposable queue archive.
4. **Resolve historical evidence** (8–9). delivery_archive.py:131–154 checks the external plan pin, retained objects and archived files under inspection rights. The archive tests reject substituted tasks and malformed records. Fresh isolated replay resolved all 34 entries with only the archive and private delivery directory. Altering the copied Verify object blocked access. The original was never modified.
5. **Restrict feature transfer** (10–12). src/unity_coder/controlled_delivery.py:26–99 and delivery_planning.py:64–84 check the repository, occupied refs, protected state and exact action. tests/test_delivery_transfer.py:35–61 covers staged edits, foreign targets, alias checks and ungranted effects. No merge, push, release or cleanup occurred.
6. **Reconcile interrupted operations** (13–15). controlled_delivery.py:100–122 persists intent and requires the feature tip and private witness together. tests/test_delivery_transfer.py:73–114 covers pre-effect interruption, unproven matching tip, competing processes and repeated receipt recovery. A fresh read confirmed a single reflog advance from cae69546 to 430bcb05, the matching witness, one receipt 9041b492 and unchanged protected state 139dc29a.

## Evidence and limits

Inline verification. Fresh strict change validation passed. The 210-path test freeze matched f349261d5490606f3e5d5f70d3934e4976b5fd034b26a4b71e3de8f79dc3a5d6. `uv run pytest -q tests/test_delivery_verify.py tests/test_delivery_archive.py tests/test_delivery_transfer.py` exited 0 with seven passes in 197.38 seconds. The 1,445-test offline run, graph discovery, operator decisions and induced process exit are Apply evidence in verification.md.

The retained Pip demonstration and its two corrections supply DEV-004, DEV-005 and E5. All 1,576 previously inventoried study files matched. Prior review warnings are addressed by revalidate-playable-reviews and validate-archived-media-dependencies. No new Unity run or model judgment was requested. The separate queue fixture used simulated workers, Judge and code decision with real local Git, pinned OpenSpec and actual operator decisions on archive and transfer. DEL-002, DEL-003 and DEL-004 are satisfied within those boundaries. No game transfer or release authority follows.

## Assessment

No critical issues, warnings, suggestions or skipped checks. Ready for sync and archive. M09 exit criteria are met on successful sync and archive of this change. The M10 whole-lifecycle rehearsal remains separate.
