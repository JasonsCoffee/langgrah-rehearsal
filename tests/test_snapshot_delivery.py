"""Offline historical resolution, accepted graph and archive retention."""
from dataclasses import replace
from hashlib import sha256
import json
import shutil

import pytest

from production_fixture import compiler, approve, make, Rules
from test_contract_snapshots import store
from test_post_review_apply import rig
from test_post_review_cycles import grant
from test_revision_delivery import session
from test_delivery_verify import call, case, project, local, bundle, workspace, needs_cli
from test_delivery_transfer import setup_offer
from unity_coder import delegated_apply as api
from unity_coder.core.contracts import load_contract

NAME = "specs/001-demo/contract.v4.json"


def test_original_versions(tmp_path):
    roots, specs = [], []
    old = None
    for i in range(1, 5):
        root = tmp_path/str(i)
        roots.append(root)
        host, grants = compiler(root)
        if i == 4:
            host.revision_grant = grant(old)
            for name in ("presentation.json", "coding-profile.json"):
                (root/name).write_bytes(b'{"id":"new"}')
        b = make(host, previous=old)
        approve(b, grants)
        old = host.publish(b)
        specs.append(b.spec)
    assert len(set(specs)) == 4
    first = (roots[0]/NAME.replace("v4", "v1")).read_bytes()
    with pytest.raises(ValueError, match="Artifact hash mismatch"):
        load_contract(first, roots[-1], Rules())
    print("Reproduced flat-root Artifact hash mismatch")
    private = tmp_path/"vault"
    snapshots = store(private)
    snapshots.recover(roots, NAME, old.sha256, Rules(), max_cycles=4)
    snapshots.recover(roots, NAME, old.sha256, Rules(), max_cycles=4)
    with pytest.raises(ValueError):
        snapshots.resolve(NAME, old.sha256, Rules())
    for root in roots:
        (root/"presentation.json").write_bytes(b"later")
    contract, inventory = store(private).resolve(NAME, old.sha256, Rules(), max_cycles=4)
    assert contract == old
    assert all(inventory[f"runtime/v{i}/specs/001-demo/spec.md"] == spec
               for i, spec in enumerate(specs, 1))
    assert inventory["runtime/v3/presentation.json"] != inventory["runtime/v4/presentation.json"]
    assert inventory["runtime/v1/environment.json"] == inventory["runtime/v4/environment.json"]
    assert len(list((private/"objects").glob(sha256((roots[0]/"environment.json").read_bytes()).hexdigest()))) == 1
    with pytest.raises(ValueError):
        replace(snapshots, lineage="other").resolve(NAME, old.sha256, Rules(), max_cycles=4)


def test_four_cycle_acceptance(rig, monkeypatch):
    q = rig
    original = api.instructions

    def instructions(root, change, **kw):
        raw = original(root, change)
        raw["schemaName"] = "superpowers"
        for task, line in zip(raw["tasks"], (root/"tasks.md").read_text().splitlines(), strict=True):
            task["done"] = "[x]" in line
        return raw

    monkeypatch.setattr(api, "instructions", instructions)
    assert q.run()["result"]["outcome"] == "awaiting_human_review"
    for key in ("behavior", "visual"):
        q.s.review.decide("user", q.finals[0][0].request, "accept", findings=(), component=key)
    assert q.run()["result"]["outcome"] == "pass"
    q.planning = shutil.copytree(q.host.root, q.root/"checked")
    vault = q.root/"vault"
    st = store(vault)
    st.recover([q.root/k for k in ("1", "2", "3", "four")], NAME, q.current.sha256,
               q.host.rules, max_cycles=4)
    s = replace(session(q), snapshots=st, revision_source=lambda: (q.host, q.b))
    proof = s.perform("preview")
    assert proof["judge"] == "offline-reviewer" and set(proof["decisions"]) == {"visual","behavior"}
    assert proof["approved_parent"] == q.finals[0][0].request.candidate_revision
    assert proof["completion"] == json.loads((q.book.root/".agent/runs/run1/result.json").read_bytes())["candidate_revision"]
    assert s.perform("reconcile") == proof
    reopened = replace(s, snapshots=store(vault))
    assert reopened.perform("verify") == proof
    with pytest.raises(ValueError):
        replace(reopened, revision_source=None).perform("verify")
    q.host.revision_grant = replace(q.host.revision_grant, authorize=lambda _: False)
    with pytest.raises(ValueError):
        reopened.perform("verify")


def enroll(c):
    Snapshots = type(store(c.config["state"]/"vault"))
    cfg = c.config
    vault = cfg["state"]/"vault"
    st = Snapshots(vault, "queue", "003-queue-reorder", "line", lambda *_: True)
    tip = sha256(c.contract.read_bytes()).hexdigest()
    st.recover([cfg["runtime"]], cfg["contract"], tip, cfg["rules"])
    cfg["snapshots"] = st
    return vault/"objects"/tip


@needs_cli
def test_pre_effect_and_legacy(case):
    legacy = call(case, "preview")
    assert legacy == call(case, "preview")
    blob = enroll(case)
    proof = call(case, "preview")
    assert proof["pin"] != legacy["pin"]
    before = case.tasks.read_bytes()
    def change(action, pin):
        if action == "reconcile":
            blob.write_bytes(b"substitution")
        return True
    case.config["permit"] = change
    with pytest.raises(ValueError):
        call(case, "reconcile")
    assert case.tasks.read_bytes() == before
    blob.unlink()
    with pytest.raises(ValueError):
        call(case, "preview")


@needs_cli
def test_archive_and_transfer(case):
    blob = enroll(case)
    target, _ = setup_offer(case)
    assert not case.folder.exists()
    blob.unlink()
    record = call(case, "history", pin=target["pin"])
    assert any(k.startswith("runtime/v1/") for k in record["inventory"])
    with pytest.raises(ValueError):
        call(case, "transfer", **target)
    seal = next(v for k,v in record["inventory"].items() if k.startswith("runtime/v1/"))
    (case.run/"delivery/objects"/seal).write_bytes(b"wrong")
    with pytest.raises(ValueError):
        call(case, "history", pin=target["pin"])

