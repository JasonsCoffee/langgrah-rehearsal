"""Exercise a registered acceptance with original compiler inputs kept immutable."""
from dataclasses import replace
import shutil

import pytest

from test_post_review_apply import rig
from unity_coder import delegated_apply as api
from unity_coder import openspec_verify as target


@pytest.fixture
def accepted(rig, monkeypatch):
    q = rig
    assert q.run()["result"]["outcome"] == "awaiting_human_review"
    q.request = q.finals[0][0].request
    for component in ("behavior", "visual"):
        q.s.review.decide("user", q.request, "accept", findings=(), component=component)
    assert q.run()["result"]["outcome"] == "pass"
    q.planning = shutil.copytree(q.host.root, q.root / "checked")
    tasks = q.planning / "tasks.md"
    tasks.write_bytes(tasks.read_bytes().replace(b"[ ]", b"[x]"))
    raw = api.instructions(q.planning, "demo")
    raw["root"]["path"] = str(q.planning)
    for task in raw["tasks"]:
        task["done"] = True
    monkeypatch.setattr(api, "instructions", lambda *a, **kw: raw)
    q.args = (q.planning, raw, q.book.root, "run1", q.ws.path)
    q.source = lambda: (q.host, q.b)
    q.run_folder = q.book.root / ".agent/runs/run1"
    return q


def snapshot(q):
    return (tuple(q.calls), tuple(q.judges), (q.planning / "tasks.md").read_bytes(),
            {p: p.read_bytes() for p in q.book.root.rglob("*.json")})


def test_unbound_and_cli(accepted, capsys):
    q = accepted
    before = snapshot(q)
    with pytest.raises(ValueError, match="revision"):
        target.verify(*q.args)
    with pytest.raises(ValueError, match="revision"):
        target.accepted_pass(*q.args, pending=True)
    assert api.main(["verify", "--change", "demo", "--root", str(q.planning),
                     "--state-root", str(q.book.root), "--candidate", str(q.ws.path),
                     "--run-id", "run1"]) == 2
    assert "host" in capsys.readouterr().err.lower()
    assert before == snapshot(q)


def test_reopen_and_revoke(accepted):
    q = accepted
    grant = q.host.revision_grant
    identities = []
    q.host.revision_grant = replace(grant, authorize=lambda p: identities.append(p) or True)
    assert q.host.admit(q.b) == q.current
    expected = identities[-1]
    fresh = replace(grant, authorize=lambda p: p == expected)
    q.host.revision_grant = fresh
    before = snapshot(q)
    report = target.verify(*q.args, revision_source=q.source)
    assert report["approved_parent"] == q.request.candidate_revision
    q.reopen()
    assert target.verify(*q.args, revision_source=lambda: (q.host, q.b)) == report
    for delta in [dict(expires=0), dict(project="foreign"), dict(run="foreign"),
                  dict(previous="0"*64), dict(candidate="0"*40), dict(source="another"),
                  dict(revision="0"*64), dict(evidence="0"*64), dict(actor="other"),
                  dict(authorize=lambda _: False)]:
        q.host.revision_grant = replace(fresh, **delta)
        with pytest.raises(ValueError):
            target.verify(*q.args, revision_source=q.source)
    q.host.revision_grant = fresh

    def unavailable():
        raise OSError("offline")

    for resolver in (unavailable, lambda: None, lambda: (q.host, q.a),
                     lambda: (q.host, replace(q.b, raw=q.a.raw))):
        with pytest.raises(ValueError):
            target.verify(*q.args, revision_source=resolver)
    assert before == snapshot(q)
    path = q.host.root / "tasks.md"
    path.write_bytes(b"changed original")
    with pytest.raises(ValueError):
        target.verify(*q.args, revision_source=q.source)


def test_cycle_bounds():
    from unity_coder.openspec_verify import require_revision
    for version in (1, 2, 3):
        assert require_revision(version, "run1", "a"*64, None) is None
    for version in (True, 0, 4, 5, "4"):
        with pytest.raises(ValueError):
            require_revision(version, "run1", "a"*64, None)
