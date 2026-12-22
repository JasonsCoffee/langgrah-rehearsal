import json
from hashlib import sha256

import pytest

from production_fixture import Rules, approve, compiler, fixture, make, specialist
from unity_coder.core.contracts import load_contract


def test_canonical_round_trip(tmp_path):
    first, grants = compiler(tmp_path / "one")
    second, _ = compiler(tmp_path / "two")
    a = make(first)
    data = fixture("journeys")
    data["units"] = dict(reversed(list(data["units"].items())))
    b = second.compile(data, fixture("checks")[::-1])
    assert (a.plan, a.spec, a.raw) == (b.plan, b.spec, b.raw)
    assert sha256(a.plan).hexdigest().encode() in a.spec
    assert not (first.root / "specs").exists()
    approve(a, grants)
    contract = first.publish(a)
    path = first.root / "specs/001-demo/contract.v1.json"
    assert path.read_bytes() == a.raw
    assert contract.sha256 == load_contract(a.raw, first.root, Rules()).sha256
    assert first.admit(a).sha256 == contract.sha256
    plan = json.loads(a.plan)
    assert plan["contract_version"] == 1 and plan["allowances"] == fixture("policy")["allowances"]
    assert set(plan["units"]) == set("ABCDEFGH")
    for feature, task in (("play", "demo:1"), ("bonus", "demo:2")):
        trace = plan["trace"][feature]
        assert trace["task"] == task and trace["decision"] and trace["source"]
        assert "A" in trace["units"] and "behavior" in trace["checks"]
    assert json.loads(a.raw)["test_links"] and len(contract.units) == 8


@pytest.mark.parametrize("action", ["scope", "review", "red", "baseline", "tests", "tools"])
def test_missing_grant(tmp_path, action):
    host, grants = compiler(tmp_path)
    a = make(host)
    approve(a, grants)
    grants.remove((action, a.digest))
    with pytest.raises(ValueError):
        host.publish(a)
    assert not (tmp_path / "specs/001-demo/contract.v1.json").exists()


@pytest.mark.parametrize("case", ["plan", "future", "profile", "test", "spec", "runtime",
                                  "task", "role", "intent", "revoked"])
def test_changed_bundle(tmp_path, case):
    from test_game_design import conflict

    host, grants = compiler(tmp_path)
    a = make(host)
    approve(a, grants)
    host.publish(a)
    folder = tmp_path / "specs/001-demo"
    if case == "plan":
        (folder / "production.v1.json").unlink()
    elif case == "future":
        (folder / "production.v1.json").write_bytes(b'{"format_version":99}')
    elif case == "profile":
        (tmp_path / "coding-profile.json").write_bytes(b"{")
    elif case == "test":
        (tmp_path / "Tests/H.txt").write_bytes(b"changed")
    elif case == "spec":
        (folder / "spec.md").write_bytes(b"stale")
    elif case == "runtime":
        (folder / "contract.v1.json").write_bytes(b"{")
    elif case == "task":
        (tmp_path / "tasks.md").write_bytes(b"new")
    elif case == "role":
        host.registry.register(specialist("worker"))
    elif case == "intent":
        conflict(host.store)
    else:
        grants.clear()
    with pytest.raises(ValueError):
        host.admit(a)


def test_missing_checks_or_unsafe_output(tmp_path):
    host, _ = compiler(tmp_path)
    with pytest.raises(ValueError):
        host.compile(fixture("journeys"), [])
    data = fixture("journeys")
    data["units"]["A"]["demand"]["output"] = 50001
    with pytest.raises(ValueError):
        host.compile(data, fixture("checks"))
    data = fixture("journeys")
    data["units"]["B"]["features"] = ["excluded"]
    with pytest.raises(ValueError):
        host.compile(data, fixture("checks"))
