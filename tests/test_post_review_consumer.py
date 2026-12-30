"""The consumer is still subject to verification after a producer change."""
from dataclasses import replace
from hashlib import sha256
from types import SimpleNamespace

import pytest

from production_fixture import approve, compiler, fixture
from test_dependency_reuse import ps, result, VerificationRequest
from test_post_review_cycles import grant


def lineage(root):
    request = fixture("journeys")
    request["units"] = {k: request["units"][k] for k in "AGH"}
    request["units"]["G"]["needs"] = {"A":"asset:portrait"}
    checks = fixture("checks")
    previous = None
    history = []
    for version in range(1, 4):
        first, permissions = compiler(root/str(version))
        a = first.compile(request, checks, previous=previous)
        approve(a, permissions)
        old = previous = first.publish(a)
        history.append(old)
    host, perms = compiler(root/"four")
    request["units"]["A"]["task"] = "Translate only the icon caption"
    checks[1]["scenario"] = "Measure localized caption at both sizes"
    (host.root/"Tests/H.txt").write_bytes(b"frozen translated")
    from unity_coder.core import contract_compiler
    if hasattr(contract_compiler, "RevisionGrant"):
        host.revision_grant = grant(old)
    b = host.compile(request, checks, previous=old)
    approve(b, perms)
    current = host.publish(b)
    files = {"A":b"verified","G":b"small","H":b"frozen behavior"}
    hashes = {k:sha256(v).hexdigest() for k,v in files.items()}
    now = dict(hashes,H=sha256(b"frozen translated").hexdigest())
    return SimpleNamespace(**locals())


def downstream(q):
    c = q.old
    req = VerificationRequest("prior", "prior", 3, c.sha256, q.parent,
                              c.presentation_ref.sha256, c.coding_profile_ref.sha256,
                              c.environment_ref.sha256, tuple(t.test_id for t in c.test_links), True)
    return ps.ReuseScope(q.a, q.parent, result(req), "G", "A", ("structure",), "e"*64,
                         lambda proof: q.allowed and proof["bundle"] == q.b.digest
                         and proof["seed"] == q.seed and proof["previous_outputs"] == q.hashes
                         and proof["outputs"] == q.now and proof["run"] == "run1",
                         downstream=True, replacements={"H":(("behavior","translated"),)})


def test_preserve_only_consumer(tmp_path):
    q = lineage(tmp_path)
    q.parent, q.seed, q.allowed = "a"*40, "b"*40, True
    def check(scope, now):
        return ps.compatibility(q.a, q.b, q.hashes, now, reuse=scope, run="run1", seed=q.seed)
    s = downstream(q)
    assert check(s,q.now)["G"].action == "verify"
    for k in "AGH":
        with pytest.raises(ValueError):
            check(s,dict(q.now,**{k:"0"*64}))
    for bad in [replace(s,checks=()),replace(s,unit="A"),replace(s,downstream=False),
                replace(s,evidence=replace(s.evidence,full_suite_verified=False))]:
        with pytest.raises(ValueError):
            check(bad,q.now)
    q.allowed = False
    with pytest.raises(ValueError):
        check(s,q.now)


def test_reverse_shape_independent_of_ceiling(tmp_path):
    import json
    from copy import deepcopy
    from test_dependency_reuse import pair
    q = pair(tmp_path)
    old = json.loads(q.a.plan)
    new = deepcopy(old)
    new["contract_version"] += 1
    for parent in [new, new["request"]]:
        parent["units"]["A"]["task"] = "Translate producer label"
    new["checks"][1]["scenario"] = "Measure translated producer"
    scope = SimpleNamespace(unit="G", consumer="A", downstream=True,
                            checks=(new["checks"][1]["id"],), revision="e"*64)
    ps._local_change(old, new, scope)
    new["units"]["G"]["needs"] = {}
    with pytest.raises(ValueError):
        ps._local_change(old, new, scope)
