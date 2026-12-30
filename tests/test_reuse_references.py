"""Exercise the downstream decision with compiler-produced references."""
from copy import deepcopy
from dataclasses import replace
import json

import pytest

from production_fixture import approve, compiler
from test_post_review_consumer import downstream, lineage
from test_post_review_cycles import grant
from unity_coder.core import production_successors as ps


def revised(root, *names):
    q = lineage(root)
    q.parent, q.seed, q.allowed = "a"*40, "b"*40, True
    q.original = q.b
    q.host, grants = compiler(root / "localized")
    q.host.revision_grant = grant(q.old)
    (q.host.root / "Tests/H.txt").write_bytes(b"frozen translated")
    for name in names:
        (q.host.root / (name + ".json")).write_text(json.dumps({"id": name, "locale": "new"}))
    q.b = q.host.compile(q.request, q.checks, previous=q.old)
    approve(q.b, grants)
    q.host.publish(q.b)
    return q


def decision(q, scope):
    return ps.compatibility(q.a, q.b, q.hashes, q.now, reuse=scope, run="run1", seed=q.seed)


@pytest.mark.parametrize("names", [
    (), ("presentation",), ("coding-profile",), ("presentation", "coding-profile"),
])
def test_approved(tmp_path, names):
    q = revised(tmp_path, *names)
    old, new = (json.loads(b.plan)["references"] for b in (q.a, q.b))
    assert {k for k in old if old[k] != new[k]} == {n.replace("-", "_") + "_ref" for n in names}
    scope = downstream(q)
    expected = ps.reuse_record(scope, q.b, "run1", q.seed, q.now, q.hashes)
    seen = []

    def authorize(record):
        seen.append(record)
        return record == expected and scope.authorize(record)

    report = decision(q, replace(scope, authorize=authorize))
    assert seen == [expected]
    assert report["G"].action == "verify"
    assert report["H"].action == "recheck"


def test_reference_shape_and_obligations(tmp_path):
    q = revised(tmp_path)
    old, new = json.loads(q.a.plan), json.loads(q.b.plan)
    scope = downstream(q)
    ps._local_change(old, new, scope)
    for mutate in (
        lambda r: r.update(presentation=r.pop("presentation_ref")),
        lambda r: r.update(extra=None),
        lambda r: r.pop("coding_profile_ref"),
        lambda r: r["presentation_ref"].update(path="Presentation.json"),
        lambda r: r["coding_profile_ref"].update(path="presentation.json"),
        lambda r: r["presentation_ref"].update(sha256="A"*64),
        lambda r: r["coding_profile_ref"].update(sha256="0"*63),
        lambda r: r["presentation_ref"].update(other=True),
        lambda r: r["environment_ref"].update(sha256="0"*64),
    ):
        for side in (0, 1):
            plans = deepcopy([old, new])
            mutate(plans[side]["references"])
            with pytest.raises(ValueError):
                ps._local_change(*plans, scope)
    new["units"]["G"]["task"] = "Change the consumer"
    with pytest.raises(ValueError):
        ps._local_change(old, new, scope)


def test_contract_disagrees_with_plan(tmp_path):
    q = revised(tmp_path)
    raw = json.loads(q.b.raw)
    raw["presentation_ref"]["sha256"] = "a"*64
    q.b = replace(q.b, raw=json.dumps(raw).encode())
    with pytest.raises(ValueError):
        decision(q, replace(downstream(q), authorize=lambda _: pytest.fail("reached approval")))


def test_drift_and_stale_attribution(tmp_path):
    q = revised(tmp_path, "coding-profile")
    scope = downstream(q)
    seen = []

    def stale(record):
        seen.append(record["bundle"])
        return record["bundle"] == q.original.digest

    with pytest.raises(ValueError, match="authorization"):
        decision(q, replace(scope, authorize=stale))
    assert seen == [q.b.digest]
    q.host.admit(q.b)
    (q.host.root / "coding-profile.json").write_text("{}")
    with pytest.raises(ValueError):
        q.host.admit(q.b)


def test_ordinary_and_upstream(tmp_path):
    from test_dependency_reuse import binding, pair

    q = revised(tmp_path, "presentation")
    assert ps.compatibility(q.a, q.b, q.hashes, q.now)["G"].action != "verify"
    (tmp_path / "upstream").mkdir()
    p = pair(tmp_path / "upstream")
    p.parent, p.seed, p.allowed = "a"*40, "b"*40, True
    old, new = json.loads(p.a.plan), json.loads(p.b.plan)
    ps._local_change(old, new, binding(p))
    new["references"]["presentation_ref"]["sha256"] = "b"*64
    with pytest.raises(ValueError):
        ps._local_change(old, new, binding(p))
