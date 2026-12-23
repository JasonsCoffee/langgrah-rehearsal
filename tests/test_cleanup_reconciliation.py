"""Exercise interrupted cleanup through the real catalog and writer guards."""
import json
from pathlib import Path

import pytest

from test_production_retention import host
from unity_coder.production_retention import CATALOG


Interrupted = tuple[str, Path, Path, bytes]


@pytest.fixture
def interrupted(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Interrupted:
    store = host(tmp_path)
    data = {tmp_path / "a": b"first", tmp_path / "b": b"second preview"}
    for path, content in data.items():
        store.scratch(path.name, path.name, content)
    plan = store.preview()["plan"]
    attempts: list[Path] = []
    unlink = Path.unlink

    def interrupt_second(path: Path, *, missing_ok: bool = False) -> None:
        if path in data:
            attempts.append(path)
            if len(attempts) == 2:
                raise InterruptedError("fixture interruption")
        unlink(path, missing_ok=missing_ok)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "unlink", interrupt_second)
        with pytest.raises(InterruptedError, match="fixture interruption"):
            store.execute(plan)

    removed, survivor = attempts
    assert not removed.exists()
    assert survivor.read_bytes() == data[survivor]
    catalog = tmp_path / CATALOG
    before = catalog.read_bytes()
    state = json.loads(before)
    assert not state["receipts"]
    partial = state["pending"]["receipt"]
    assert partial["plan"] == plan
    assert partial["removed"] == [removed.name]
    assert partial["bytes"] == len(data[removed])
    assert partial["failed"] == [survivor.name]
    assert host(tmp_path).preview()["eligible"] == 0
    with pytest.raises(ValueError, match="Reconcile interrupted cleanup"):
        host(tmp_path).execute(plan)
    assert catalog.read_bytes() == before
    return plan, removed, survivor, data[survivor]


def test_reconciled_receipt_survives_restart_and_replay(
    tmp_path: Path, interrupted: Interrupted,
) -> None:
    plan, removed, survivor, content = interrupted
    catalog = tmp_path / CATALOG
    before = catalog.read_bytes()
    execute_only = host(tmp_path, allow=lambda action, key: (action, key) == ("execute", plan))
    with pytest.raises(ValueError, match="Unauthorized"):
        execute_only.reconcile(plan)
    assert catalog.read_bytes() == before
    assert survivor.read_bytes() == content

    reviewer = host(tmp_path, allow=lambda action, key: (action, key) == ("reconcile", plan))
    receipt = reviewer.reconcile(plan)
    expected = json.loads(before)["pending"]["receipt"]
    assert receipt == dict(expected, interrupted=True, skipped=[survivor.name])
    persisted = catalog.read_bytes()
    state = json.loads(persisted)
    assert state["pending"] is None
    assert state["receipts"] == {plan: receipt}

    with pytest.raises(ValueError, match="Unauthorized"):
        reviewer.execute(plan)
    assert catalog.read_bytes() == persisted

    reopened = host(tmp_path, allow=lambda action, key: (action, key) == ("execute", plan))
    assert reopened.execute(plan) == receipt
    assert catalog.read_bytes() == persisted
    assert not removed.exists()
    assert survivor.read_bytes() == content


def test_missing_survivor_keeps_persistent_hold(tmp_path: Path, interrupted: Interrupted) -> None:
    plan, removed, survivor, content = interrupted
    catalog = tmp_path / CATALOG
    pending = catalog.read_bytes()
    displaced = survivor.rename(tmp_path / "displaced")

    reviewer = host(tmp_path, allow=lambda action, key: (action, key) == ("reconcile", plan))
    with pytest.raises(ValueError, match="Unavailable retained file"):
        reviewer.reconcile(plan)
    assert catalog.read_bytes() == pending

    reopened = host(tmp_path)
    assert reopened.preview()["eligible"] == 0
    with pytest.raises(ValueError, match="Reconcile interrupted cleanup"):
        reopened.execute(plan)
    assert catalog.read_bytes() == pending
    assert not removed.exists() and not survivor.exists()
    assert displaced.read_bytes() == content
