"""Maintainer-owned production authority fixtures. No network or provider secrets."""
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path

import pytest

from test_contracts import bundle
from test_workspaces import workspace
from unity_coder.core.authority import Authority, Denied, Grant, Material, Request
from unity_coder.core.execution_host import ExecutionHost

DATA = json.loads(Path("tests/fixtures/production_authority/grants.json").read_bytes())
URL = DATA["destination"]


def grant(**changes):
    return Grant(**(DATA | changes))


def material(text, category="code", *, rights=True, optional=False):
    return Material(category, text, sha256(text.encode()).hexdigest(), rights, optional)


def policy(root, *grants, start=True, **options):
    defaults = dict(clock=lambda: 10, authenticate=lambda token: "owner" if token == "human" else None,
                    identify=lambda role, unit: {"coder": "writer", "judge": "reader",
                                                  "engine": "engine"}.get(role),
                    inspect=lambda req, text: (material(text),), dependencies={"B": ("A",)})
    gate = Authority(root, "run", "contract", grants or (grant(),), **(defaults | options))
    if start:
        gate.initialize()
    return gate


def request(**changes):
    return replace(Request("coder", "A", "send", "model-coder", URL), **changes)


@pytest.mark.parametrize("topic,owner", [("domain", "planner"), ("interface", "architect"),
                                         ("ownership", "architect"), ("product", "human"),
                                         ("exposure", "human"), ("ceiling", "human")])
def test_refer_instead_of_mutating(tmp_path, topic, owner):
    gate = policy(tmp_path)
    decision = gate.decide(request(operation=topic))
    assert (decision.outcome, decision.authority) == ("refer", owner)
    with pytest.raises(Denied):
        gate.require(request(operation=topic))


def test_missing_or_refused(tmp_path):
    gate = policy(tmp_path)
    with pytest.raises(Denied):
        gate.require(request(resource="different"))
    with pytest.raises(Denied):
        gate.revoke("model-claim", "g1")
    gate.revoke("human", "g1")
    assert gate.decide(request()).outcome == "refuse"
    with pytest.raises(Denied):
        policy(tmp_path, start=False, identify=lambda *_: None).require(request())


def test_actor_and_grant_cannot_be_rebound(tmp_path):
    gate = policy(tmp_path)
    gate.require(request())
    for change in (dict(actor="stranger"), dict(run="other"), dict(revision="stale"),
                   dict(issuer=""), dict(limit=0), dict(expires=1)):
        with pytest.raises((Denied, ValueError)):
            policy(tmp_path, grant(**change), start=False).require(request())
    with pytest.raises((Denied, ValueError)):
        policy(tmp_path / "ambiguous", grant(), grant(id="g2")).require(request())


def test_write_needs_both_grant_and_ownership(workspace, tmp_path):
    manager, repo, base, contract = workspace
    handle = manager.create_unit("U1-state", base, {})
    owned = next(u for u in contract.units if u.id == "U1-state").owns[0]
    test = next(u for u in contract.units if u.role == "test").owns[0]
    g = grant(unit="U1-state", revision=contract.sha256, operation="write",
              resource=owned, destination=base, run="run1")
    gate = Authority(tmp_path / "private", "run1", contract.sha256, (g,),
                     identify=lambda *_: "writer", authenticate=lambda _: "owner", clock=lambda: 10)
    gate.initialize()
    host = ExecutionHost(handle, contract, manager.rules, frozen_paths=(test,), authority=gate)
    host.write_file(owned, b"approved")
    for path in (test, "Runtime/Script/Queue/QueueSystem.cs"):
        with pytest.raises(ValueError):
            host.write_file(path, b"no")
    gate.revoke("human", "g1")
    with pytest.raises(Denied):
        host.write_file(owned, b"late")
    assert (handle.path / owned).read_bytes() == b"approved"
    assert (handle.path / test).read_bytes() == b"baseline"
