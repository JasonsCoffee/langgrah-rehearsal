"""Synthetic delivery boundaries, without invoking a provider or changing Git refs."""
from dataclasses import replace

import pytest

from test_post_review_apply import rig
from test_revision_authority import accepted, snapshot
from unity_coder.delivery_planning import Session
from unity_coder.delivery_archive import hashes, tree, summary, identity


def session(q):
    return Session(q.planning, q.book.root, q.ws.path.resolve(), q.host.root,
                   "specs/001-demo/contract.v4.json", "run1", "demo", q.host.rules,
                   "architect", lambda *_: True, max_cycles=5)


def test_numeric_override_and_restart(accepted):
    q = accepted
    s = session(q)
    before = snapshot(q)
    for action in ("preview", "reconcile", "verify"):
        with pytest.raises(ValueError, match="revision"):
            s.perform(action)
    checks = []
    original = q.host.revision_grant
    q.host.revision_grant = replace(original, authorize=lambda p: checks.append(p) or False)
    with pytest.raises(ValueError, match="revision"):
        replace(s, revision_source=q.source).perform("verify")
    assert checks and checks[-1]["run"] == "run1"
    assert before == snapshot(q)
    q.host.revision_grant = original
    from unity_coder.openspec_verify import require_revision
    for _ in range(2):
        reopened = replace(s, revision_source=q.source)
        require_revision(4, reopened.run_id, q.current.sha256, reopened.revision_source)
    with pytest.raises(ValueError):
        require_revision(4, "run1", "0"*64, q.source)


def test_archived_receipt_is_not_a_grant(accepted, monkeypatch):
    q = accepted
    s = session(q)
    dest = "openspec/changes/archive/old-demo"
    folder = q.planning / dest
    folder.mkdir(parents=True)
    (folder/"tasks.md").write_bytes(b"- [x] done")
    proof = dict(run_id="run1", change="demo", contract=q.current.sha256, contract_version=4,
                 completion="c"*40, pin="d"*64, inputs={})
    record = dict(format_version=1, proof=proof, destination=dest, actor=s.actor,
                  active=hashes(tree(folder)), files={}, sync=False,
                  source="openspec/changes/demo", after={}, settings={})
    pin = identity(record)
    s.once("plan.json", record)
    s.once("archive.json", summary(record))
    assert s.perform("history", pin=pin)["proof"] == proof
    with pytest.raises(ValueError):
        replace(s, permit=lambda *_:False).perform("history", pin=pin)
    from unity_coder import controlled_delivery as delivery
    monkeypatch.setattr(delivery, "destination", lambda *_: "disposable")
    monkeypatch.setattr(delivery, "observe", lambda *_: ("a"*40, None))
    before = snapshot(q)
    for action in ("offer", "transfer"):
        with pytest.raises(ValueError, match="revision"):
            s.perform(action, pin=pin, repository=q.planning, ref="refs/heads/feature/demo",
                      base="a"*40)
    assert snapshot(q) == before
    # Interrupted after move, before receipt. Do not publish a new receipt on stale proof.
    (s.folder/"archive.json").unlink()
    s.once("move.json", dict(format_version=1, actor=s.actor, pin=pin, choice="skip"))
    from unity_coder import delivery_archive
    monkeypatch.setattr(delivery_archive, "policy", lambda _: {})
    before = snapshot(q)
    with pytest.raises(ValueError, match="revision"):
        s.perform("archive", plan=pin)
    assert snapshot(q) == before
    s.once("archive.json", summary(record))
    (folder/"tasks.md").write_bytes(b"tampered")
    with pytest.raises(ValueError):
        s.perform("history", pin=pin)
