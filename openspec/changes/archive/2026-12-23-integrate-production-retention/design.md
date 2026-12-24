# Design

## Context

Q10 defines retention semantics. The existing worker-context spec and knowledge_policy.reclaim already restrict deletion. Production still needs trusted records, reference publishers and an operator workflow. The archived calibration correction makes the nested conversion files part of the acceptance fixture. See proposal.md for scope.

## Goals / Non-Goals

**Goals** — Connect production events to tiered retention, verified independent storage, read-only inspection and tightly scoped cleanup. Prove all paths with offline tests and the actual Pip artifacts.

**Non-Goals** — No new backend, repository-wide cleaner, timer, remote backup, gallery, game delivery or changes to settled decisions. Independent local recovery covers loss of a workspace. It does not establish disaster recovery after loss of the storage device.

## Decisions

### Register at production boundaries

Use src/unity_coder/production_retention.py as the trusted host service. Keep portable record validation and tier decisions in src/unity_coder/core/production_retention.py. Wire the existing production decision and publication paths plus scripts/verify_character_preview.py to the same service. Prove at least one normal producer registers outputs without a manual inventory command. For existing runs, provide idempotent import from pinned manifests. An import never confers ownership or acceptance.

Record project, run, immutable revision, relative locator, storage root identity, digest, bytes, producer, kind, tier, decision reference and dependency edges. Keep lifecycle events and manifests authoritative and indexes rebuildable. Use content identity for reuse and physical identity for usage. Two copies with equal bytes still occupy two locations. Distinguish logical totals from unique stored bytes, unknown sizes and actually reclaimed bytes. Hold unknown records outside the eligible set.

Operational protection begins before work starts. Preserve unfinished checkpoints, claims and reservations. An authenticated human decision protects its exact accepted revision immediately, even while copying is pending. Retain required sources, evidence, baselines, decisions and cumulative accounting permanently. Archive significant superseded work with rationale. A later decision never demotes earlier permanent records or deletes shared inputs. Follow live consumers across runs and protect uncertain dynamic edges conservatively.

### Preserve before reclaiming

Use disjoint host-approved roots for scratch, durable storage and fresh restore. Stage verified copies of authorized dependencies, verify digests after copying and atomically publish an immutable package manifest last. Record interrupted attempts and reconcile by identity. Never replace originals, count a partial package as durable, or grant transport through acceptance. A capacity, rights or identity failure holds affected resources. A separate catalog can be rebuilt without rewriting authoritative records.

A restore uses a new empty authorized destination. Validate schema, host trust, relative paths, dependency completeness and object digests before publishing the restored view. Preserve raw capture origins and original manifests verbatim. A separately verified mapping links retained relative locations to the restored tree. Check original origin consistency using trusted historical metadata without dereferencing the old paths. Never change the existing same-host audit to accept a different live origin. Report historical verification separately from authority to run, approve or ship.

### Reuse cleanup policy

Expose inventory and preview as read-only host operations with a thin operator entry at scripts/production_retention.py. Bind a deterministic plan to actor, project, storage roots, exact records, policy version and reference snapshot. Reports explain protection, uncertainty and selection. No cleanup follows from a preview, elapsed time or archive.

Use knowledge_policy.reclaim for reviewed scratch only. Coordinate all managed writers and reference publishers with its existing private guard. Avoid reacquiring that guard inside its callbacks. Keep lock ordering consistent and use current host authorization and reference checks under the guard. Recheck adapter-normalized path identity, aliases, links, content and outstanding work. Block stale plans before effects. Reject uncertain or uncoordinated writers. Never sweep a directory by name, including Library. Journal intent before effects and record per-file outcomes. After interruption, unknown disappearance is a hold, never proof of successful deletion.

### Pip acceptance

Use the approved private study read-only. Confirm the archived decision, review ec034511, replacement 79ea7d67, candidate deb52751, handoff 81f5d8c1 and full build 2809cfbd against their full trusted digests. Prefixes here are labels only. Verify the original audit first. Include editable Blender source, constructor, palette, export, profiles, binding metadata, report and nested calibration files, audio, scene, prefab, project settings, build tree, original receipts and approval provenance. Distinguish supplemental project settings from previously pinned bytes. Refuse unsupported completeness claims.

Use r3 as rejected history, r4 as permanent accepted work and outstanding M08 references as live holds. Exercise the normal producer path in private staging. Preserve the package outside the rehearsal workspace, restore with original and staging reads denied, and verify all required digests and relationships. Confirm the restored set can be inspected independently. Compare source manifests before and after. Only a separately authorized, newly generated scratch object in the isolated rehearsal may be reclaimed. If no such authority exists, report the blocked live effect and demonstrate deletion solely in synthetic tests.

### Ownership and compatibility

Freeze independent tests before implementation. Keep stack-specific discovery behind adapters, use adapter path rules and retain generated-file ownership exemptions. Verification remains blocking. No changes to contract_version, per-unit defects, runtime contract paths, graph semantics or historical grants. OpenSpec records remain planning artifacts.

## Risks / Trade-offs

- Shared references or an interrupted copy could cause loss. Retain source protection until durable verification and hold ambiguous states.
- Private evidence can contain sensitive paths. Keep manifests local, restrict report visibility and publish only portable summaries.
- A simulated success can hide a missing production caller. Require both an observed producer event and independent Pip recovery.

## Migration Plan

Add a versioned sidecar record without modifying older evidence. Support read-only inspection before activation. Verify repeat import and restart on copies. Disable new reclamation first on rollback, preserve audit records and recover using the last verified package. No bulk moves or cleanup.
