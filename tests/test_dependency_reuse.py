"""Consecutive production plans sharing a feature and a frozen test author."""
from dataclasses import replace
from hashlib import sha256
import json
from types import SimpleNamespace

import pytest

from production_fixture import approve, compiler, fixture
from unity_coder.core import production_successors as ps
from unity_coder.core.evidence import TestResult as Results
from unity_coder.core.verification import VerificationRequest, VerificationResult


def pair(root, fault=""):
    jobs = fixture("journeys")
    jobs["units"] = {k: jobs["units"][k] for k in "AGH"}
    jobs["units"]["G"]["needs"] = {"A": "asset:portrait"}
    checks = fixture("checks")
    first, old_grants = compiler(root / "first")
    a = first.compile(jobs, checks)
    approve(a, old_grants)
    old = first.publish(a)
    host, grants = compiler(root / "second")
    jobs["units"]["G"]["task"] = "Enlarge only the consumer label"
    checks[1]["scenario"] = "Measure the consumer label at both sizes"
    if fault == "upstream":
        jobs["units"]["A"]["task"] = "Repaint shared icon"
    if fault == "check":
        checks[2]["scenario"] = "New behavior"
    if fault == "test":
        (host.root / "Tests/H.txt").write_bytes(b"revised test")
    b = host.compile(jobs, checks, previous=old)
    approve(b, grants)
    current = host.publish(b)
    files = {"A": b"verified", "G": b"small", "H": b"frozen behavior"}
    hashes = {k: sha256(v).hexdigest() for k, v in files.items()}
    return SimpleNamespace(**locals())


def result(req, failed=()):
    ids = req.test_selection
    tests = Results(ids, ids, tuple(k for k in ids if k not in failed), failed)
    return VerificationResult(req, "tests", "failed" if failed else "passed",
                              failed_tests=failed, test_result=tests, behavioral=True,
                              full_suite_verified=req.full_suite and not failed)


def binding(q):
    c = q.old
    req = VerificationRequest("prior", "earlier", 1, c.sha256, q.parent,
                              c.presentation_ref.sha256, c.coding_profile_ref.sha256,
                              c.environment_ref.sha256, tuple(t.test_id for t in c.test_links), True)
    return ps.ReuseScope(q.a, q.parent, result(req), "A", "G", ("structure",),
                         "e" * 64, lambda record: q.allowed and record["consumer"] == "G"
                         and record["parent"] == q.parent and record["run"] == "run1"
                         and record["seed"] == q.seed and record["bundle"] == q.b.digest)


def test_scoped_diff(tmp_path):
    q = pair(tmp_path)
    q.parent, q.seed, q.allowed = "a"*40, "b"*40, True
    assert ps.compatibility(q.a, q.b, q.hashes, q.hashes)["A"].action == "revise"
    if not hasattr(ps, "ReuseScope"):
        assert ps.compatibility(q.a, q.b, q.hashes, q.hashes)["A"].action == "verify"
    scope = binding(q)
    report = ps.compatibility(q.a, q.b, q.hashes, q.hashes, reuse=scope, run="run1", seed=q.seed)
    assert {k: v.action for k, v in report.items()} == {"A":"verify", "H":"recheck", "G":"reintegrate"}


@pytest.mark.parametrize("fault", ["upstream","check","test","missing","forged","shared",
                                   "bytes","unknown","stale","rights","evidence"])
def test_block(tmp_path, fault):
    q = pair(tmp_path, fault)
    q.parent, q.seed, q.allowed = "a"*40, "b"*40, fault != "rights"
    scope = binding(q)
    if fault == "forged":
        scope = replace(scope, parent="d"*40)
    if fault == "shared":
        scope = replace(scope, checks=("structure","behavior"))
    if fault == "evidence":
        scope = replace(scope, evidence=replace(scope.evidence, full_suite_verified=False))
    now = dict(q.hashes)
    if fault == "missing":
        now.pop("A")
    if fault == "bytes":
        now["A"] = "0"*64
    with pytest.raises((ValueError, PermissionError)):
        ps.compatibility(q.a, q.b, q.hashes, now, reuse=scope,
                         run="other" if fault == "stale" else "run1", seed=q.seed,
                         unknown={"A"} if fault == "unknown" else ())
