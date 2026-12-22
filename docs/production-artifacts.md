# Verified production artifacts

The trusted host creates a Registry in a private root scoped to a project and run. Initialize once. Reopen with the same namespace after restart. Never initialize over missing run state. Protect the root with host access controls. Checksums detect damage and cannot authenticate a writer.

## Publish and consume

1. Supply a permit callback that authenticates the actor for the exact Request, including the registry key, operation and pin digest. The host must map these local operations to its mandate. A publication grant carries no acceptance, task closure or delivery rights.
2. Supply a blocking verify callback. Resolve the evidence reference against trusted passing results for the **entire** Artifact, including producer, exact bytes by SHA-256, interface revision, complete dependency list, check identities and limitations. Reject drafts, omitted dependencies, unknown checks or stale evidence. Never trust a producer's self-reported status.
3. Call publish with immutable bytes. Keep the returned Pin in the assignment. Replacement requires the current previous pin. An identical retry returns the same revision. Replacing a dependency holds direct and transitive dependents until verified replacements explicitly bind current pins.
4. Check hold for scheduling and call use at every effect. Only use can hand bytes to the trusted isolated integration callback. It checks permissions and evidence while holding the registry guard. Keep callbacks short, non-reentrant and confined to coordinator-owned isolated destinations. The coordinator retains ownership checks, frozen tests, blocking verification, independent review and human acceptance. Never publish a mutable path or use a historical lookup for execution.
5. Inspect old metadata with separately authorized history. Missing or conflicting pins block reuse. A stale dependency never silently switches to the latest version. Independent checks stay eligible.

## Compatibility and rollback

| Store | Read | Resume | Migration |
| --- | --- | --- | --- |
| Private publication snapshot v1 | Exact authorized history | Current verified pins only | None required |
| Previous assignment and evidence records | Existing readers | No implied publication | No automatic conversion |
| Missing, truncated, future or corrupt snapshot | Refuse | Refuse | Preserve for investigation |

The new private version is independent of contract_version. Use bounded components because atomic updates serialize all stored bytes. To roll back, pause consumers, preserve the original private storage and ledger and return to a separate prior checkout. Never reset a live namespace or reconstruct approvals from history.

Run `uv run pytest -q tests/test_production_artifacts.py -k "publication or propagation"` offline.

## Stop unresolved discussions

Start with an existing Handoff assignment and an open, authorized question ID. Initialize Discussion once with the positive attempt bound and escalation authority selected by the trusted host. Preserve them across sessions. Use the authorized planner for domain conventions, the Architect for cross-domain conflicts and a human for product choices. A model cannot change the route or open a fresh allowance.

Call turn with a stable operation ID and a host callback returning a resolution flag and a concise answer. Require the normal disclosure, model admission and accounting gates inside any paid callback. Inspect the returned status. On escalation, present the private summary to the authorized decision maker and suspend only affected work. No additional call is sent for completed or escalated questions. Record any authoritative resolution through Handoff. A discussion answer never changes a contract, interface, permission or acceptance.

A pending attempt blocks another call even with a different ID. Preserve the snapshot and receipts for owner reconciliation after interruption. Do not reset the limit. Discussion snapshot v1 follows the same compatibility rules as publication v1. Keep raw answers and summaries private. Run `uv run pytest -q tests/test_production_artifacts.py -k discussion` for resolution, restart, revocation and interruption controls.
