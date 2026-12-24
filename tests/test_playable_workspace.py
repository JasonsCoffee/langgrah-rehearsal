"""Frozen control parity, permission, browser and original-media cases."""
from hashlib import sha256
import json
from pathlib import Path

import pytest

from control_fixture import ask, bundle, cli_request, inventory, local, project, rig, workspace
from test_ledger_admission import enroll


@pytest.mark.parametrize("rig", ["spec-driven", "superpowers"], indirect=True)
def test_review_snapshot_matches_cli(rig):
    rig.active = True
    before = inventory(rig.executor.root)
    status = ask(rig, "status")
    assert status["state"] == "running"
    view = ask(rig, "review")
    assert view["state"] == status["state"]
    assert view == cli_request(rig, "review")
    for key in ("usage", "revision", "run", "schema", "candidate", "next_action"):
        assert view[key] == status[key]
    assert view["review"]["history"] == [] and view["review"]["pending"] == []
    assert "do-not-disclose" not in json.dumps(view)
    rig.executor.lease.assert_held()
    assert not rig.workers.calls and not rig.effects and before == inventory(rig.executor.root)
    rig.authorized = False
    assert ask(rig, "review")["state"] == "blocked"


def test_review_snapshot_unbound_or_changed_route(rig, monkeypatch):
    from unity_coder import delegated_apply as api
    assert ask(rig, "review", revision="other")["state"] == "blocked"
    (rig.root/"openspec/config.yaml").write_text("schema: unknown\n")
    assert ask(rig, "review")["state"] == "blocked"
    monkeypatch.setattr(api, "installed_host", lambda: None)
    assert cli_request(rig, "review")["state"] == "blocked"
    assert not rig.effects and not rig.workers.calls


def test_snapshot_capacity(tmp_path):
    from unity_coder.core.playable_review import capacity
    book = enroll(tmp_path)
    book.protect_final(30000, 100, judge_calls=3)
    book.reserve("spent", "A", 180000, 30, role="coder")
    book.reconcile("spent", 180000, 25)
    book.reserve("open", "A", 40000, 20, role="judge")
    book.reserve("lost", "A", 50000, 20, role="coder")
    book.uncertain("lost")
    row = capacity(book.report())
    assert row["input"]["remaining"] == 230000 and row["input"]["percent"] == 46
    assert row["input"]["spendable"] == 200000 and row["provider_quota"] is None


def test_deny_revoked_and_substituted_media(tmp_path):
    from unity_coder.playable_review import Media
    data = b"original"
    p = tmp_path/"source"
    p.write_bytes(data)
    rights = [1]
    media = Media(tmp_path, {"opaque": ("source", sha256(data).hexdigest())}, lambda key: rights[0])
    assert media.read("opaque") == data
    rights[0] = None
    with pytest.raises(ValueError):
        media.read("opaque")
    epochs = iter([1, 2])
    with pytest.raises(ValueError):
        Media(tmp_path, media.files, lambda key: next(epochs)).read("opaque")
    rights[0] = 2
    p.write_bytes(b"changed")
    for key in ("opaque", "../source", "source"):
        with pytest.raises(ValueError):
            media.read(key)


def test_session_scope_and_bundle():
    from unity_coder.playable_review import Session
    session = Session("127.0.0.1:45678")
    origin = "http://"+session.host
    assert session.valid(session.host, origin, session.token)
    for bad in (("other", origin, session.token), (session.host, "null", session.token),
                (session.host, origin, ""), (session.host, "", session.token)):
        assert not session.valid(*bad)
    session.close()
    assert not session.valid(session.host, origin, session.token)
    for name in ("index.html", "review.js", "review.css"):
        assert (Path(__file__).parents[1]/"src/unity_coder/review_workspace"/name).stat().st_size


def test_native_evidence_pair():
    from unity_coder.core.playable_review import compatible
    frame = dict(asset="pip", candidate="a", host="player", locale="en", size=[960,600],
                 time=.25, state="wave", camera="studio", digest="a"*64)
    second = dict(frame, candidate="b", digest="b"*64)
    assert compatible(frame, second)
    for key in ("asset", "host", "locale", "size", "time", "state", "camera", "digest"):
        assert not compatible(frame, second | {key: None})
    assert not compatible(frame, dict(second, size=[1280,800]))
    assert not compatible(frame, None)
