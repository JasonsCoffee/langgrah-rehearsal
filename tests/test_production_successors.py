import json
import pytest

from production_fixture import approve, compiler, fixture, make, pins


def revision(root):
    first, grants = compiler(root / "first")
    a = make(first)
    approve(a, grants)
    prior = first.publish(a)
    host, grants = compiler(root / "second")
    data = fixture("journeys")
    data["units"]["D"]["task"] = fixture("successor")["reference"]
    b = host.compile(data, fixture("checks"), previous=prior)
    approve(b, grants)
    host.publish(b)
    return first, a, prior, host, b, grants


def test_compatibility_classify():
    from unity_coder.core.production_successors import classify

    assert classify("wrong-value") == "repair"
    assert classify("terminated") == "recovery"
    for change in ("tests", "ownership", "interfaces", "requirements"):
        assert classify(change) == "revision"
    with pytest.raises(ValueError):
        classify("unverified")


def test_compatibility_closure(tmp_path):
    from unity_coder.core.production_successors import compatibility

    first, a, prior, host, b, _ = revision(tmp_path)
    report = compatibility(a, b, pins(), pins())
    assert {key: row.action for key, row in report.items()} == fixture("successor")["expected"]
    for key, row in report.items():
        assert row.reason and row.prior == pins()[key]
        assert row.current == pins()[key]
    uncertain = compatibility(a, b, pins(), pins(), unknown={"A"})
    for key in fixture("successor")["affected"]:
        assert uncertain[key].action != "preserve"
    altered = compatibility(a, b, pins(), dict(pins(), A="0" * 64))
    assert altered["B"].action != "preserve" and altered["C"].action != "preserve"
    assert altered["F"].action == "preserve"
    assert compatibility(a, b, pins(), {})["E"].action != "preserve"


def test_revision_refusal(tmp_path):
    from dataclasses import replace

    first, a, previous, host, b, grants = revision(tmp_path)
    for changed in (replace(previous, contract_version=3), replace(previous, sha256="0"*64)):
        with pytest.raises(ValueError):
            host.admit(replace(b, previous=changed))
    for action in ("tests", "revision"):
        grants.remove((action, b.digest))
        with pytest.raises(ValueError):
            host.admit(b)
        grants.add((action, b.digest))


def test_compatibility_recovery(tmp_path, monkeypatch):
    from unity_coder.core import cycles
    from unity_coder.core.architect_boundary import ArchitectBoundary
    from unity_coder.core.dossiers import DossierUnit, emit_dossier
    from unity_coder.core.lifecycle import RunLease
    from unity_coder.core.production_successors import activate, window_key
    from unity_coder.core.progress import ProgressStore
    from test_architect_boundary import result
    from test_ledger_admission import ledger

    first, a, previous, host, b, grants = revision(tmp_path)
    snapshots = []
    for mode in ("clean", "interrupted"):
        state = tmp_path / mode
        boundary = ArchitectBoundary(first.root, state, "one", previous, first.context)
        budget = ledger(state)
        budget.begin_cycle(1, previous.sha256, {u.id: (u.id,) for u in previous.units})
        path = ["provider/sub", "project/demo", "milestone/m", "feature/one", "contract/one"]
        budget.enroll(path, {k: dict(input=1000, output=500, calls=20)
                             for k in path + ["request"] + ["unit/" + u.id for u in previous.units]})
        budget.reserve("old", "A", 10, 1, role="coder")
        budget.reconcile("old", 8, 1)
        budget.reserve("hold", "A", 4, 1, role="coder")
        budget.uncertain("hold")
        ProgressStore(state, "one", contract_version=1, contract_sha256=previous.sha256).publish(
            "rework", units={"D": "contract"})
        emit_dossier(state, "one", previous, (DossierUnit("D", "contract", "play", "tests",
                     ("red.json",), "layout", 1, ()),), budget_remaining={"input": 988})
        result(boundary, "rework")
        lease = RunLease(state, "one", "coordinator")
        lease.acquire(owner_alive=lambda _: False)

        def advance(ready=True):
            return activate(host, b, ledger(state), lease, lambda: ready, allocation=100, parent=120)

        key = window_key(b, "one", 100, 120)
        grants.discard(("window", key))
        with pytest.raises(ValueError):
            advance()
        grants.add(("window", key))
        with pytest.raises(ValueError):
            advance(False)
        assert ledger(state).report()["version"] == 1
        if mode == "interrupted":
            original = cycles.atomic_write

            def interrupt(root, name, data):
                if name.endswith("/invocation.json"):
                    raise OSError("power loss")
                return original(root, name, data)

            with monkeypatch.context() as patch:
                patch.setattr(cycles, "atomic_write", interrupt)
                with pytest.raises(OSError):
                    advance()
            lease.release()
            lease = RunLease(state, "one", "replacement")
            lease.acquire(owner_alive=lambda _: False)
        window = advance()
        assert window == advance() == dict(window=2, available=96, cumulative=8,
                                            unknown=4, coder_ceiling=50000)
        report = ledger(state).report()
        assert report["version"] == 2 and report["resources"]["input"]["remaining"] == 988
        receipt = state / boundary.prefix / "transitions/v2.json"
        assert json.loads(receipt.read_bytes())["state"] == "complete"
        assert len(list(receipt.parent.glob("v*.json"))) == 1
        snapshots.append((window, report["entries"], json.loads(receipt.read_bytes())["next"]))
        lease.release()
    assert snapshots[0] == snapshots[1]
