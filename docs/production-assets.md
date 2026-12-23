# Production assets

## Inventory and recovery

The trusted host supplies authoritative records from the selected project and worktree. Keep source and export lineage, approval evidence, native mappings and rights in the owning project or Harness. The local SQLite projection is disposable. Its private directory must be outside source checkouts and inaccessible to workers.

Each Asset includes a stable project ID, verified opaque native key, portable locator, content and import digests, target, kind, technical metadata, provenance, approval and permitted actions. Supply a distinct subasset metadata value for each child sharing a file. A Unity observer must bind the current file hash to the observed import and round-tripped mapping before calling observed_key. Encoded identities require the observed serialized mapping. Never synthesize native IDs from filenames.

The host supplies a complete snapshot on each update, including pinned required dependencies and explicit uncertain dynamic uses. Keep stable IDs across moves. Supply a new stable ID for unrelated content replacing a locator. Only changed rows are reindexed. Missing entries are withdrawn.

```python
from unity_coder.core.asset_index import AssetIndex, impact

index = AssetIndex(private_root, ("game", "draft", "artist"), adapter)
generation = index.update(records)
current = index.read(generation)
affected = impact(previous, current)
```

Here records is the trusted sequence of observations and previous is the previous mapping by stable ID. Inspect impact privately. A replaced texture can invalidate a material, prefab, scene and comparison while leaving an unrelated icon usable. Correct required edges and reverify affected pins before selecting them. Never disclose the raw projection, impact paths or an unauthorized dependency.

After a stale read, obtain the current authorized snapshot. After damage or an unsupported version, rebuild in a fresh private directory from the same trusted pins and compare generations and selected records before switching. Keep the prior store for diagnosis. Rebuilding grants no new rights.

Run `uv run pytest -q tests/test_asset_index.py tests/test_asset_impact.py` to replay rename, selective impact and isolated rebuild checks.

## Authorization across a request

When migrating a host, pass a keyword-only `authorization_revision` reader to Library. It returns an immutable pair of a nonblank policy domain string and a nonnegative integer sequence. Use a new domain if the sequence resets. Existing hosts that omit this callback cannot serve results. The reader must reject unavailable or in-progress state. Missing, malformed or failing reads cause a safe denial.

Bind the reader to the same authenticated authority as permit, current and disclose. Read its revision atomically. Publish policy updates and their sequence changes together. Advance the revision for every relevant change to grants, expiry, rights, dependency eligibility, publication pins, recipient or destination policy. Revocation followed by restoration needs two advances. Keep the domain scoped to applicable decisions where practical. A constant value or the inventory generation cannot detect these changes.

Library captures a revision per request and compares it at decision boundaries. The reader detects changes, while the individual checks establish permission. If the host cannot observe all changes, disable access. A change after the final decision must be enforced again at any subsequent effect, including delivery. The authorization revision stays outside the cache key.

A stale request raises `Denied` with a generic reason and returns no selection, labels, preview bytes or review packet. Do not automatically retry. Start a fresh authorized request after confirming current policy. This can reuse a valid cache entry. Denied results do not count as successful hits. Completed renders remain counted and release capacity. Treat an interrupted renderer as unresolved.

Run `uv run pytest -q tests/test_asset_authorization.py` offline. The synthetic fixture advances a local sequence for each permission or eligibility transition. It exercises revocation while ranking and while checking the last member of a warm sheet.

## Host workflow

Bind the host to authenticated policy for the request, including role, exact asset ID, operation, resource and destination. For reuse and adaptation the resource fingerprints the asset revision and requested target. For metadata, preview and review it identifies the revision. Restrict the grant to the intended project and use. Validate provenance and technical compatibility when supplying the trusted manifest. An alternative target is an adaptation proposal only.

```python
from unity_coder.production_assets import Library

catalog = Library(index, generation, permit, current, schedule, render, disclose,
                  authorization_revision=authorization_revision)
matches = catalog.search("model")
choice = catalog.select("model", "desktop")
sheet = catalog.preview("sheet", ("model", "icon"))
packet = catalog.review(("model",), "judge")
detail = catalog.preview("native", ("model",))
```

This example uses the synthetic IDs from tests/asset_fixture.py. Keep the Library, AssetIndex and raw callbacks private to the host. Treat the selection as advice. Validate all inputs again at any subsequent effect. For published-only inventories construct current with published_current(registry, pins, consumer), mapping asset revisions to trusted publication pins. For mixed inputs route published records through that check and other observations through the current manifest and approval evidence. Use Registry.use for actual integration. Search cannot authorize a write.

Supply the existing Schedule with an approved preview job and a renderer that resolves only the supplied members against verified pins. Require supported tool and session evidence for live work. For sheets the renderer composes ordered, labeled thumbnails. For native inspection it returns the requested inspection evidence. Treat unexpected interruption as an outstanding resource claim requiring host reconciliation. The offline renderer emits deterministic labeled bytes.

Use explicit View settings in production. The cache key covers the private namespace, operation, ordered IDs and revisions (including import and dependency pins), camera, lighting, dimensions, renderer, environment and layout. A valid hit avoids the render call. A failed checksum triggers a fresh authorized render. Keep this cache host-owned. A checksum alone cannot authenticate a hostile writer.

For review, disclose checks exact packet bytes against their digest, scope and recipient. It must be a local policy check with no transport. Independently authorize any later send through the existing disclosure and accounting boundary. The host returns selected bytes only. It never transmits a packet. Inspect stats and the safe denial audit for the current instance. Counts describe callbacks and cache use, not provider quota or token savings.

Run `uv run pytest -q tests/test_production_assets.py tests/test_asset_previews.py` offline. On the example inventory the compatible model wins. Reopen the same library and repeat the three preview requests with unchanged inputs to observe three hits and zero renders. A missing required texture holds its consumer. Uncertain runtime use needs inspection. Review for an unapproved recipient must stop even on a hit.

If a host cannot provide the revision guarantee, disable the host entry. Keep affected operations disabled on rollback. Leave source records, existing stores, private evidence and pending work intact.
