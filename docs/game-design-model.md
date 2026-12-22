# Game Design Model

Use one private Harness register per design scope. Keep original files in an allowed input directory and the small versioned snapshot in a separate trusted directory. Use the target adapter's path rules. Never expose private state to workers.

## Import

The synthetic example uses tests/fixtures/game_design as the input directory. The caller provides a trusted digest for each file and a decision authorizer backed by independent owner records. The digest covers the exact bytes. Never infer permission from a name inside a document.

```python
from unity_coder.core.design_sources import Register
from unity_coder.core.design_intent import extract

register = Register(private_dir, inputs, adapter, authorize)
register.initialize()  # only for a fresh store
register.put("art", "v1", "image", "reference.png", image_hash)
register.put("brief", "v1", "document", "brief.json", document_hash)
observations = extract(register.history(), "brief")
```

Reopen with the same constructor and omit initialization. Supply the current revision as previous on replacement. Retain immutable revision IDs. Identical imports are idempotent. The register keeps content by digest in its checksummed manifest. It rewrites the complete snapshot on update, so use it for small design inputs.

A structured JSON brief provides scope, a complete flag and items with stable id, type, category, text, optional needs, integer priority and optional media source ID. Use explicit, inferred, proposal, deferred, excluded or technical categories. The fixture contains 15 observations. The play feature depends on board and icon. Icon links to the registered image. No text or image recognition runs. Every observation remains linked to the evidence even when an owner later changes its disposition.

## Review and reconcile

Import decisions.json as key owner, revision d1 and kind decision after the brief. Provide a callable authorize(actor, scope, digest) that verifies the original grant over those exact decision bytes and the pinned source history in this register. Approval from another register is invalid. Use a single ordered decision stream per design document in its own register. Each batch names the source, current document revision, scope, actor, actions by anchor and supersedes (the preceding decision revision, initially null). Use approve, defer, exclude or confirm-exclusion. Confirm only an existing exclusion conflict. Retain all prior batches.

```python
from unity_coder.core.design_decisions import reconcile
from unity_coder.core.design_scope import propose
from unity_coder.core.design_sync import compare

baseline = reconcile(register.history(), "brief")
proposal = propose(baseline, requested=("play",))
# After importing a new revision with previous="v1"
current = reconcile(register.history(), "brief")
impact = compare(baseline, current, downstream_links)
```

Only pass authenticated register history. The returned objects are review data. The host must re-read current evidence before granting any effect. Review the inventory, priorities (smaller first), eligible feature IDs, excluded items, open questions and proposed scope discrepancies. In the synthetic case an owner exclusion of bonus blocks combo while play remains available. Confirming the exclusion preserves both prior sources. A repeated import cannot undo that decision.

## Impact and handoff

Supply reverse links keyed by stable anchors and distinct namespaced downstream IDs. Include empty lists for known leaves. A move edit can reach spec:move, task:1, contract:v1, unit:a, output:s and check:c. Treat all affected checks as stale. Missing links, incomplete imports and ambiguous IDs require wider review. Never claim compatibility for unknown effects. Compare complete revisions for removal decisions. Semantic comparison ignores row order and source positions. The compiler must verify current pins and owner decisions, resolve holds and obtain its own authority before freezing work. No OpenSpec or execution record is modified by these functions.

### Comparing adjacent revisions

Construct each model with `reconcile(register.history(), "brief")` using the complete, authenticated stream from the same register. A partial document is valid evidence. A filtered history cannot establish which identities were known before a gap.

For example, v1 includes bonus. In v2 the author supplies only part of the brief and omits bonus, or supplies two rows with the bonus anchor. Comparing v1 to v2 widens review without declaring a removal. In v3 a complete brief confirms bonus is gone. After reopening the register, compare v2 to v3 using the reverse links that include the removed identity.

```python
links = {key: [] for key in v1.items}
links.update({"bonus": ["task:bonus"], "task:bonus": ["output:b"],
              "output:b": ["check:b"], "check:b": []})
impact = compare(v2, v3, links)
assert impact.removed == {"bonus"}
assert impact.effects["check:b"] == ("bonus",)
assert not compare(v3, v3, links).effects
```

Repeating the same v2 to v3 query gives the same report. Advance the comparison baseline after handling that report. A confirmed absence ends the old presence, so a subsequent return counts as an addition. A return during an unresolved gap is compared with the last known content. Neither recovery of the identity nor comparison grants approval.

Run `uv run pytest -q tests/test_game_design.py -s` offline for the synthetic review. To roll back, stop using this reader and preserve the private register for inspection with the matching version. Existing projects have no migration.
