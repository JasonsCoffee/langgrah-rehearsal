import json
import pytest

from production_fixture import approve, compiler, fixture, make, pins
from test_game_design import model, put, read
from test_production_checks import rows, trusted


def test_contract_rehearsal(tmp_path):
    from unity_coder.core.design_sync import compare
    from unity_coder.core.production_checks import evaluate, freeze
    from unity_coder.core.production_successors import compatibility

    host, grants = compiler(tmp_path / "source")
    initial = model(host.store)
    put(host.store, "brief", "v2", dict(read("brief"), complete=False, items=[]), "v1")
    partial = model(host.store)
    doc = read("brief")
    doc["items"] = [row for row in doc["items"] if row["id"] != "bonus"]
    put(host.store, "brief", "v3", doc, "v2")
    end = model(host.store)
    assert compare(partial, end, {"bonus": ["task:bonus"]}).removed == {"bonus"}
    assert "bonus" in initial.approved
    with pytest.raises(ValueError):
        make(host)

    first, grants = compiler(tmp_path / "base")
    a = make(first)
    assert a.plan == make(first).plan
    approve(a, grants)
    prior = first.publish(a)
    before = first.store.history()
    host, new_grants = compiler(tmp_path / "revision")
    jobs = fixture("journeys")
    jobs["units"]["D"]["task"] = "layout-2"
    b = host.compile(jobs, fixture("checks"), previous=prior)
    approve(b, new_grants)
    contract = host.publish(b)
    assert contract.contract_version == 2
    report = compatibility(a, b, pins(), pins())
    calls = []
    host.dispatch(b, lambda key, instruction: calls.append(key), prior=a,
                  previous_hashes=pins(), current_hashes=pins())
    assert calls == ["D", "G"]
    assert report["H"].action == "recheck"
    plan = json.loads(b.plan)
    checks = freeze(fixture("checks"), host.policy)
    assert not evaluate(checks, rows(), b.digest, trusted, expected=plan["check_digest"]).passed
    results = [dict(row, candidate=b.digest) for row in rows()]
    assert evaluate(checks, results, b.digest, trusted, expected=plan["check_digest"]).passed
    assert first.admit(a).sha256 == prior.sha256 and first.store.history() == before
    assert all(t["source"] and t["decision"] and t["checks"] for t in plan["trace"].values())
    print("Bundle hashes", a.digest, b.digest, "dispatch", calls, "trace", plan["trace"])
    print("Successor", {k: (v.action, v.reason, v.prior) for k, v in report.items()})
