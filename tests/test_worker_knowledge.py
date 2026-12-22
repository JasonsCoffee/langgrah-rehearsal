from dataclasses import replace
from hashlib import sha256
import pytest


def test_index_update_rebuild_access_and_history(tmp_path):
    from unity_coder.core.knowledge_index import Index, Source
    ledger = tmp_path / "ledger"
    ledger.write_bytes(b"private")
    path = tmp_path / "index.sqlite"
    allowed = {"a", "b", "c"}
    gate = lambda row: row.id in allowed
    db = Index(path, "tree", gate)
    a = Source("a", "design", "module", "owner", "order queue", links=("b", "secret"))
    b = replace(a, id="b", kind="decision", links=())
    private = replace(b, id="secret", text="hidden_marker")
    first = db.update([a, b, private])
    assert db.query(first, "module", "queue")[0].links == ("b",)
    assert b"hidden_marker" not in path.read_bytes()
    new = [replace(a, text="current"), replace(b, status="superseded"),
           replace(b, id="c", scope="sibling")]
    second = db.update(new)
    with pytest.raises(ValueError):
        db.query(first, "module")
    assert not db.query(second, "module", "queue")
    assert [r.id for r in db.query(second, "module", history=True)] == ["a", "b"]
    third = db.update([new[0], new[2]])
    result = db.query(third, "module", "current")
    assert result == (replace(new[0], links=()),) and result[0].revision != a.revision
    with pytest.raises(ValueError):
        db.update([a, a])
    assert db.query(third, "module") == result
    with pytest.raises(ValueError):
        Index(path, "other", gate).query(third, "module")
    path.unlink()
    rebuilt = Index(path, "tree", gate)
    assert rebuilt.update([new[2], new[0]]) == third
    assert rebuilt.query(third, "module", "current") == result
    allowed.clear()
    assert not rebuilt.query(third, "module")
    assert ledger.read_bytes() == b"private"


def test_lesson_and_retention(tmp_path):
    from unity_coder.core.knowledge_index import Source
    from unity_coder.core.knowledge_policy import promote, Item, reclaim
    lesson = Source("x", "experience", "module", "owner", "project42 retry", status="proposal")
    for text, proof, review in [(lesson.text, ("proof",), True), ("retry", (), True),
                                ("retry", ("proof",), False)]:
        with pytest.raises(ValueError):
            promote(replace(lesson, text=text, evidence=proof), ("project42",), lambda r: review)
    ready = replace(lesson, text="retry", evidence=("proof",))
    result = promote(ready, ("project42",), lambda r: True)
    assert result.status == "approved" and result.scope == "general"
    assert result == promote(ready, ("project42",), lambda r: True)
    raw = b"keep"
    item = Item("temp", "disposable", "scratch", "engine", sha256(raw).hexdigest())
    records = [item, replace(item, path="live"), replace(item, path="human", owner="unknown"),
               replace(item, path="edit"), replace(item, path="denied"),
               replace(item, path="old", version=2)]
    records += [replace(item, path=k, tier=k) for k in ("operational", "historical", "permanent")]
    records += [replace(item, path=k, kind=k) for k in ("ledger", "approval", "baseline", "checkpoint", "evidence")]
    for r in records:
        (tmp_path / r.path).write_bytes(raw)
    (tmp_path / "edit").write_bytes(b"changed")
    assert reclaim(tmp_path, records, lambda r: r.path != "denied",
                   lambda r: r.path == "live") == ("temp",)
    assert not (tmp_path / "temp").exists()
    for r in records[1:]:
        assert (tmp_path / r.path).read_bytes() == (b"changed" if r.path == "edit" else raw)
