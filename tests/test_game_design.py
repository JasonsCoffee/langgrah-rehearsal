"""Frozen synthetic Harness. Production modules are imported inside each case."""
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

FIX = Path(__file__).parent / "fixtures/game_design"


def read(name):
    return json.loads((FIX / (name + ".json")).read_bytes())


def register(tmp_path, init=True):
    from unity_coder.core.design_sources import Register

    rules = SimpleNamespace(normalise_path=lambda path: path)
    result = Register(tmp_path / "private", tmp_path, rules,
                      lambda actor, scope, digest: (actor, scope) == ("owner", "demo")
                      and digest in approved(tmp_path))
    if init:
        result.initialize()
    return result


def approved(root):
    return (root / "grants").read_text().splitlines() if (root / "grants").exists() else []


def put(r, key, rev, data, previous=None, grant=True):
    kind = {"art": "image", "brief": "document", "owner": "decision"}[key]
    raw = data if isinstance(data, bytes) else json.dumps(data).encode()
    digest = sha256(raw).hexdigest()
    name = f"{key}-{rev}.bin"
    (r.inputs / name).write_bytes(raw)
    if grant and key == "owner":
        with (r.inputs / "grants").open("a") as stream:
            stream.write(digest + "\n")
    return r.put(key, rev, kind, name, digest, previous)


def seed(root):
    r = register(root)
    put(r, "art", "v1", (FIX / "reference.png").read_bytes())
    put(r, "brief", "v1", read("brief"))
    put(r, "owner", "d1", read("decisions"))
    return r


def test_source_revision_and_restart(tmp_path):
    r = seed(tmp_path)
    old = r.history()
    for record in old:
        assert put(r, record.key, record.rev, record.data) == record
        assert record.digest == sha256(record.data).hexdigest()
        assert record.locator == f"{record.key}-{record.rev}.bin"
    assert r.history() == old and len(old) == 3
    new = put(r, "brief", "v2", dict(read("brief"), complete=False), "v1")
    assert register(tmp_path, False).history() == (*old, new)
    put(r, "brief", "v1", read("brief"))
    assert r.history()[-1] == new


def test_source_integrity_and_confinement(tmp_path):
    r = seed(tmp_path)
    before = r.history()
    for path in ("../escape", "brief-v1.bin"):
        with pytest.raises(ValueError):
            r.put("brief", "v2", "document", path, "0" * 64, "v1")
    for rev, prior in [("v1", "v1"), ("v2", "missing")]:
        with pytest.raises(ValueError):
            put(r, "brief", rev, b"changed", prior)
    assert r.history() == before
    manifest = next((tmp_path / "private").rglob("*.json"))
    manifest.write_bytes(b"{}")
    with pytest.raises(ValueError):
        register(tmp_path, False).history()
    assert manifest.read_bytes() == b"{}"


def test_intent_mixed_and_provenance(tmp_path):
    from unity_coder.core.design_intent import extract

    history = seed(tmp_path).history()
    view = extract(history, "brief")
    expected = read("expected")
    assert sorted(view.items) == sorted(i["id"] for i in read("brief")["items"])
    assert {x.type for x in view.items.values()} == set(expected["types"])
    for key, item in view.items.items():
        assert key in expected[item.category]
        assert item.scope == "demo" and item.source == history[1]
        assert item.anchor == key and item.text
    assert view.items["play"].needs == ("board", "icon")
    assert view.items["icon"].media == history[0]
    with pytest.raises(ValueError):
        extract(history[1:], "brief")


def model(r):
    from unity_coder.core.design_decisions import reconcile

    return reconcile(r.history(), "brief")


def conflict(r):
    decision = dict(read("decisions"), actions={"bonus": "exclude"}, supersedes="d1")
    return put(r, "owner", "d2", decision, "d1")


def test_conflict_authority(tmp_path):
    r = seed(tmp_path)
    conflict(r)
    prior = r.history()
    answer = dict(read("decisions"), actions={"bonus": "confirm-exclusion"}, supersedes="d2")
    for data, grant in [(dict(answer, actor="stranger"), True), (answer, False),
                        (dict(answer, supersedes="d1"), True), (dict(answer, revision="old"), True)]:
        with pytest.raises(ValueError):
            put(r, "owner", "bad", data, "d2", grant)
    assert r.history() == prior
    assert model(r).conflicts.keys() == {"bonus"}


def test_conflict_review(tmp_path):
    from unity_coder.core.design_scope import propose

    r = seed(tmp_path)
    exclusion = conflict(r)
    put(r, "brief", "v1", read("brief"))
    before = model(r)
    sources = before.conflicts["bonus"]
    assert sources == (r.history()[1], exclusion)
    assert set(before.held) == {"bonus", "combo"}
    assert propose(before)["eligible"] == ["play"]
    decision = dict(read("decisions"), actions={"bonus": "confirm-exclusion"}, supersedes="d2")
    resolution = put(r, "owner", "d3", decision, "d2")
    put(r, "brief", "v1", read("brief"))
    after = model(register(tmp_path, False))
    assert not after.conflicts and "bonus" in after.excluded
    assert after.decisions["bonus"] == resolution
    assert after.history[-2:] == (exclusion, resolution)
    assert propose(after)["eligible"] == ["play"]
    print("GDM-003", [(s.key, s.rev, s.digest) for s in (*sources, resolution)],
          sorted(before.held), sorted(after.excluded), propose(after)["eligible"])


def test_impact_one_of_ten(tmp_path):
    from unity_coder.core.design_sync import compare

    r = seed(tmp_path)
    old = model(r)
    doc = read("brief")
    doc["items"].reverse()
    next(x for x in doc["items"] if x["id"] == "move")["text"] = "Move twice"
    put(r, "brief", "v2", doc, "v1")
    current = model(r)
    chain = read("expected")["chain"]
    graph = {x: [y] for x, y in zip(["move", *chain], chain)}
    graph[chain[-1]] = []
    diff = compare(old, current, graph)
    assert diff.edited == {"move"} and set(diff.effects) == set(chain)
    assert set(current.approved) == set(old.approved) - {"move"}
    assert len(current.approved) == 9
    assert "play" in current.held
    put(r, "brief", "v2", doc, "v1")
    assert not compare(current, model(r), graph).effects


def test_impact_uncertain(tmp_path):
    from unity_coder.core.design_sync import compare

    r = seed(tmp_path)
    old = model(r)
    doc = read("brief")
    doc["items"].pop(2)
    doc["items"].extend([dict(doc["items"][0], id="new"), doc["items"][1]])
    put(r, "brief", "v2", doc, "v1")
    current = model(r)
    diff = compare(old, current, {"piece": ["task:lost"]})
    assert diff.added == {"new"} and diff.removed == {"piece"}
    assert diff.ambiguous == {"play"} and diff.uncertain
    assert "play" in current.held and "piece" in old.items
    put(r, "brief", "v3", dict(doc, complete=False, items=[]), "v2")
    partial = compare(current, model(r), {})
    assert not partial.removed and partial.uncertain


def test_selection_inventory(tmp_path):
    from unity_coder.core.design_scope import propose

    r = seed(tmp_path)
    view = model(r)
    result = propose(view)
    assert result == propose(model(register(tmp_path, False)))
    assert result["eligible"] == ["bonus", "play", "combo"]
    assert result["inventory"]["later"]["status"] == "deferred"
    assert result["inventory"]["play"]["needs"] == ["board", "icon"]
    assert result["inventory"]["play"]["assets"] == ["icon"]
    assert result["inventory"]["play"]["source"] == r.history()[1].digest
    assert result["open"] and "ads" in result["excluded"]
    conflict(r)
    history = r.history()
    blocked = propose(model(r), requested=("bonus", "combo", "ads"))
    assert set(blocked["discrepancies"]) == {"bonus", "combo", "ads"}
    assert blocked["eligible"] == ["play"] and r.history() == history


def test_selection_cycle(tmp_path):
    from unity_coder.core.design_scope import propose

    r = seed(tmp_path)
    doc = read("brief")
    doc["items"][1]["needs"] = ["play"]
    put(r, "brief", "v2", doc, "v1")
    put(r, "owner", "d2", dict(read("decisions"), revision="v2", supersedes="d1"), "d1")
    assert "play" not in propose(model(r))["eligible"]
