# Controlled delivery

Use the trusted planning host in a private, isolated project. Keep the existing delegated Apply and read-only Verify CLI for their current purposes. For the additional operations use the Python interface from that host. Never accept configuration, a callable or a policy decision from a worker, browser or submitted change.

## Reconcile and verify

The installation authenticates the Architect and constructs config. Bind root to the configured planning checkout, state to protected execution storage, candidate to the clean completion worktree and runtime to the source of the original contracts. Use canonical Path objects. Supply run_id, change, contract (relative specs/<NNN-feature>/contract.v<N>.json), adapter rules, actor set to architect and a trusted permit(action, subject) callback. It must recheck the authenticated session, project, active policy, required capabilities and revocation on every call. Deny unknown subjects by default. Keep credentials out of the change. The optional checkpoint callback is for trusted interruption tests only.

Run these Python commands in the host with inspect permission on the change. Inspect the returned task locations, proof, approved parent, completion, decision components and limitations. Authorize reconcile and verify separately for the returned pin. Never grant every pin based on its action name.

```python
from unity_coder.delegated_apply import delivery

preview = delivery(config, "preview")
print(preview["pin"], preview["edits"], preview["completion"])
```

After the scoped decisions are available to the permit callback, run

```python
delivery(config, "reconcile")
proof = delivery(config, "verify")
assert proof == delivery(config, "verify")
```

Require a configured schema, complete set of unique task references, accepted graph result, original runtime inputs and final evidence. For visual work both visual and behavior votes must survive. Missing or stale inputs require a restored trusted record or renewed review. Preserve edits and compare conflicting source bytes before retry. Reopen the same operation after a crash. Never repair a vote by editing the aggregate decision. Keep the independent proof pin outside the material being verified.

## Preview and archive

With an existing verified run and its current verify mandate, run the following in the same registered host.

```python
plan = delivery(config, "plan", sync=True)
print(plan["changes"], plan["destination"], plan["pin"])
```

Review the before and after text, inventory, schema, archive path and completion. The pinned OpenSpec CLI validates and archives an isolated copy to produce the exact preview. Use sync=False only for an explicit permitted skip. The preview stores a single immutable plan with the private run. A changed plan or unexpected main spec requires a new reviewed operation. This path holds destructive spec retirement for separate review.

Keep the plan pin independently. Require current sync (or skip) and archive decisions bound to that pin before any changes. The host must allow retention of the inventory within this grant. Recheck Verify before the move. Supply the approved pin from the operator's record.

```python
receipt = delivery(config, "archive", plan=approved_pin)
history = delivery(config, "history", pin=approved_pin)
assert history["completion"] == receipt["completion"]
```

On interruption reopen with the same identity. Compare each planned before and after digest, then reconcile the recorded move. Keep conflicts on hold. History checks the archived directory and the retained private objects without needing live task paths. It requires current inspection rights. Never infer permission to resume, publish or clean up. Restrictions on individual sources must be enforced by the trusted permit callback before granting inspection of this inventory.

## Local feature transfer

Use a local repository with the verified objects already present and a clean working tree. Provision the unoccupied feature ref at the authorized base in the disposable setup. Do not check it out. The host supports a non-bare repository with its own Git directory, an existing refs/heads/feature/... branch and a fast-forward to the exact completion.

```python
target = dict(pin=approved_pin, repository=repository, ref=feature_ref, base=base_commit)
offer = delivery(config, "offer", **target)
print(offer)
```

Review the repository identity, ref, full base, verified completion and private witness. Obtain a separate owner grant for this exact operation. The registered host supplies config["authority"] as an enrolled Authority over the same state, run and completion with authenticated Architect identity. Use the engine role, delivery unit, transfer operation, offer["operation"] resource and offer["destination"] destination. Use one admission with a bounded lifetime. Reopen the original mandate on restart. The permit callback must still authorize inspection of the linked archive.

```python
receipt = delivery(config, "transfer", **target)
assert receipt["operation"] == offer["operation"]
```

The witness is a private local ref named by the operation digest. Keep it local. If interrupted, inspect the intent, receipt and both refs. Retry with the same approved inputs. A verified pair without a receipt permits reconciliation. A matching feature tip without the witness is ambiguous. Stop on any conflict, changed policy, revoked access or unverified evidence. Preserve the prior base and all user edits. A rollback, removal of private refs or publication requires separate authorization. The host issues no merge, push, release or cleanup command.

### Versioned delivery inputs

Construct Session with snapshots=store using the same protected project, feature and lineage configuration as publication. Keep the original planning root and clean completion. For version four also supply revision_source reopening the compiler and approved bundle on the original publication root. A snapshot cannot replace this callback. The host must preserve enrolled configuration across restarts and refuse changes supplied by a client.

A snapshot proof carries snapshot_format 1. Its inputs include manifests/v<N>.json and runtime/v<N>/<original-relative-path>. Check every cycle in preview, including earlier versions of repeated paths. Authorize reconciliation and Verify against the same proof pin. Missing or corrupt inputs stop the operation. Inspect the reported version and dependency role, restore exact protected bytes from trusted backup under host policy and repeat preview. Never disable snapshots to recover an enrolled run.

Unenrolled legacy sessions retain their flat inventory and verification rules. If original paths conflict, use the authenticated import in production-contracts.md before issuing a new proof. Archived history checks retained bytes and inspection rights independently of the live store. Transfer reopens current evidence and authority separately. No snapshot grants a vote, dispatch allowance, publication right or permission to transfer.
