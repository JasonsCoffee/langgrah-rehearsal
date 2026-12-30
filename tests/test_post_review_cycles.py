"""Caller-owned fourth-cycle limits on a consecutive compiler history."""
from dataclasses import replace
import time

import pytest

from production_fixture import approve, compiler, make
from unity_coder.core import contract_compiler as cc


def grant(previous, run="run1", parent="a"*40):
    return cc.RevisionGrant("owner", "demo", "prior", previous.sha256, parent,
                            "e"*64, "b"*64, run, int(time.time())+3600,
                            lambda proof: proof["run"] == run and proof["candidate"] == parent
                            and proof["revision"] == "e"*64 and len(proof["bundle"]) == 64)


def chain(root):
    old = None
    for i in range(3):
        h, permissions = compiler(root / str(i))
        plan = make(h, previous=old)
        approve(plan, permissions)
        old = h.publish(plan)
    return old


def test_default_denies_even_with_worker_setting(tmp_path):
    old = chain(tmp_path)
    h, _ = compiler(tmp_path/"next")
    h.policy["max_cycles"] = 4
    with pytest.raises(ValueError):
        make(h, previous=old)


def test_bounded_compile(tmp_path):
    old = chain(tmp_path)
    h, perms = compiler(tmp_path/"next")
    h.revision_grant = grant(old) if hasattr(cc, "RevisionGrant") else None
    b = make(h, previous=old)
    assert b == make(h, previous=old)
    approve(b, perms)
    current = h.publish(b)
    assert current.contract_version == 4 and h.admit(b) == current
    with pytest.raises(ValueError):
        make(h, previous=current)
    for change in [dict(expires=0), dict(previous="0"*64), dict(candidate="c"*40),
                   dict(project="another"), dict(run="other"), dict(authorize=lambda _:False)]:
        h.revision_grant = replace(grant(old), **change)
        with pytest.raises(ValueError):
            h.admit(b)
    h.revision_grant = grant(old)
    with pytest.raises(ValueError):
        h.admit(replace(b, previous=replace(old, contract_version=2)))
