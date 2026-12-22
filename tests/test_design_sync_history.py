"""Adjacent comparison must survive gaps without restoring authority."""
import pytest

from test_game_design import model, put, read, register, seed
from unity_coder.core.design_sync import compare


def brief(*absent, duplicate=None, complete=True):
    doc = read("brief")
    doc["complete"] = complete
    rows = [row for row in doc["items"] if row["id"] not in absent]
    if duplicate:
        rows.append(next(row for row in rows if row["id"] == duplicate))
    doc["items"] = rows
    return doc


def advance(store, number, document):
    put(store, "brief", f"v{number}", document, f"v{number - 1}")
    return model(store)


def links(view):
    graph = {key: [] for key in view.items}
    graph.update({"bonus": ["task:bonus"], "task:bonus": ["output:b"],
                  "output:b": ["check:b"], "check:b": ["task:bonus"],
                  "stage": ["task:stage"], "task:stage": []})
    return graph


@pytest.mark.parametrize("gap", ["duplicate", "partial", "unanchored"])
def test_confirm_removal_after_restart(tmp_path, gap):
    store = seed(tmp_path)
    initial = model(store)
    graph = links(initial)
    doc = brief(duplicate="bonus")
    if gap == "partial":
        doc = dict(brief(), complete=False, items=[])
    elif gap == "unanchored":
        doc = brief("bonus")
        doc["items"].append({"text": "unknown"})
    middle = advance(store, 2, doc)
    provisional = compare(initial, middle, graph)
    assert provisional.uncertain and not provisional.removed
    reopened = register(tmp_path, False)
    previous = model(reopened)
    final = advance(reopened, 3, brief("bonus"))
    history = reopened.history()
    impact = compare(previous, final, graph)
    assert (impact.removed, impact.effects.get("task:bonus")) == ({"bonus"}, ("bonus",))
    assert not impact.uncertain and not impact.added
    assert impact.effects == {k: ("bonus",) for k in ("task:bonus", "output:b", "check:b")}
    assert impact == compare(previous, final, graph)
    assert not compare(final, model(reopened), graph).effects
    assert reopened.history() == history


def test_independent_absence_is_settled_once(tmp_path):
    store = seed(tmp_path)
    first = model(store)
    graph = links(first)
    second = advance(store, 2, brief("bonus", complete=False))
    third = advance(store, 3, brief("stage", duplicate="bonus"))
    partial = compare(second, third, graph)
    assert partial.uncertain and partial.removed == {"stage"}
    assert "stage" in partial.effects["task:stage"]
    fourth = advance(store, 4, brief("bonus", "stage", complete=False))
    assert not compare(third, fourth, graph).removed
    final = advance(store, 5, brief("stage", "bonus"))
    impact = compare(fourth, final, graph)
    assert impact.removed == {"bonus"} and "task:stage" not in impact.effects
    assert not compare(final, final, graph).effects


@pytest.mark.parametrize("edited", [False, True])
def test_return_does_not_grant_approval(tmp_path, edited):
    store = seed(tmp_path)
    graph = links(model(store))
    middle = advance(store, 2, brief(duplicate="bonus"))
    doc = brief()
    if edited:
        next(row for row in doc["items"] if row["id"] == "bonus")["text"] = "New bonus"
    final = advance(store, 3, doc)
    impact = compare(middle, final, graph)
    assert "bonus" not in impact.added and "bonus" not in final.approved
    assert "combo" in final.held
    if edited:
        assert "bonus" in impact.edited and impact.effects["task:bonus"] == ("bonus",)


def test_media_is_pinned_at_last_observation(tmp_path):
    store = seed(tmp_path)
    graph = links(model(store))
    advance(store, 2, brief("icon", complete=False))
    put(store, "art", "v2", b"replacement", "v1")
    previous = model(store)
    final = advance(store, 3, brief())
    assert compare(previous, final, graph).edited == {"icon"}
    assert "icon" not in final.approved


def test_real_readdition_after_settled_absence(tmp_path):
    store = seed(tmp_path)
    graph = links(model(store))
    advance(store, 2, brief("bonus"))
    middle = advance(store, 3, brief("bonus", complete=False))
    final = advance(store, 4, brief())
    assert compare(middle, final, graph).added == {"bonus"}
    assert "bonus" not in final.approved


def test_ambiguity_alone_never_establishes_presence(tmp_path):
    store = seed(tmp_path)
    graph = links(model(store))
    doc = brief()
    doc["items"].extend([dict(doc["items"][0], id="unknown")] * 2)
    middle = advance(store, 2, doc)
    final = advance(store, 3, brief())
    assert not compare(middle, final, graph).removed


def test_missing_link_keeps_review_wide(tmp_path):
    store = seed(tmp_path)
    graph = links(model(store))
    del graph["output:b"]
    middle = advance(store, 2, brief("bonus", complete=False))
    final = advance(store, 3, brief("bonus"))
    impact = compare(middle, final, graph)
    assert impact.uncertain and "bonus" in impact.effects["task:bonus"]
    assert "uncertain dependency" in impact.effects["task:stage"]
