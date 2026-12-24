# Production retention

Q10 assigns protection by evidence and authority. A directory name, a timestamp or an archive action never establishes ownership. Configure separate private roots for one project's production files, durable packages and each restore. Keep them outside source control and importer directories. Limit access to the trusted operator. This is local recovery, with no remote replication or automatic deletion.

## Lifecycle

The producer records a revision and references with Store.register. The preview runner does this on successful publication. Existing packages can be registered under host-verified digests. Repeating the same record is harmless. Changed bytes need a different revision. Imported files never become engine-owned scratch. Unknown or incomplete inputs stay protected.

- Operational records cover in-flight candidates, reservations, active checkpoints and unresolved holds. Writers must register dependencies before use. Keep uncoordinated work on hold.
- A host verifies the exact owner decision before retain_decision. Acceptance protects the full dependency set immediately. Decisions, baselines and cumulative accounting stay permanent. Acceptance alone gives no transport or cleanup authority.
- Rejected work stays historical. Reuse of a shared source preserves its strongest protection. Older acceptance records remain available.
- Only Store.scratch creates disposable files exclusively for reclamation. Host-provided reference checks must return an explicit negative before any removal.

## Preservation and recovery

Store.preserve requires an accepted revision, independent destination authority and a disjoint local vault. Objects are content-addressed. A package becomes available after verification and publication of its manifest. Retain the returned full digest separately in trusted storage. A failed attempt leaves source protection and prior packages intact. Retry a reconciled copy with identical inputs and compare the resulting digest. Never replace a damaged stored object with unverified data.

Version 1 catalog and package records have independent purposes. The catalog binds local root identity. The package preserves relative locators, decisions and hashes. Restore with the trusted package digest into a fresh destination. Inspect historical capture origins as recorded. Original host replay still requires original locations. A restored tree grants no execution or delivery rights. Unsupported or corrupt records are held for diagnosis. Disable reclamation before rollback and keep the last verified package and receipts. There is no in-place migration or fallback to a weaker audit.

## Operator workflow

Run `uv run python scripts/production_retention.py report --summary` with RETENTION_ROOT, RETENTION_PROJECT, RETENTION_RUN and RETENTION_ACTOR supplied by the local trusted host. Use `preview` without the summary flag for relative names, reasons and the plan digest. Logical totals include repeated references. Physical totals count each known file once. Shared bytes are repeated attribution. Unknown locations are counted separately. Reports cover catalogued production data, excluding catalog overhead, vault copies and unrelated files.

Use `preserve --pin <revision>` with RETENTION_VAULT or `restore --pin <package>` with RETENTION_VAULT and RETENTION_DESTINATION. The trusted host supplies RETENTION_GRANT as the operation followed by a colon and the subject digest. Compute subjects with core.production_retention.identity on an ordered list. Preservation binds scope, revision and resolved vault path. Recovery binds resolved vault path, package digest and resolved destination path. Keep grants outside worker input and limit them to one invocation. Environment variables convey local operator choices and do not authenticate a remote caller.

The isolated CLI holds every disposable file unless the host independently confirms one unused relative path in RETENTION_UNUSED. Keep that workspace exclusive. Shared production deployments must supply live reference and permission callbacks under the same writer protocol. Inspect the exact selection and hashes before granting `execute:<plan>` for `execute --pin <plan>`. Recheck after any changes. Verification and archiving grant nothing.

If interrupted, inspect the pending record and actual files. A separate `reconcile:<plan>` grant for `reconcile --pin <plan>` closes only explained effects. Unexplained loss or replacements require investigation. Never infer reclaimed bytes from missing files. A new selection needs fresh preview and approval.
