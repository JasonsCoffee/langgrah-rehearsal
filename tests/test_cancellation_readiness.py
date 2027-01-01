"""Independent regression checks for cancellation test synchronization."""
from concurrent.futures import ThreadPoolExecutor
import sys
from threading import Event
import time
from unittest.mock import patch

import pytest

import test_production_observation_cancel as observation
from cancellation_readiness import Gate, isolated, supervise
from test_framework_test_execution import runner
from unity_coder.core.workspaces import WorkspaceManager


@isolated
def test_delayed_coding(local):
    original = WorkspaceManager.create_unit
    calls = 0

    def slow_first(self, *args, **kwargs):
        nonlocal calls
        calls += 1
        if calls == 1:
            time.sleep(3.2)
        return original(self, *args, **kwargs)

    with patch.object(WorkspaceManager, "create_unit", slow_first):
        observation.test_cancel_during_coding_joins_workers_and_prevents_integration.body(local)
    assert calls == 2


def test_staggered_arrival():
    gate = Gate({"a", "b"}, "green")
    seen = []

    def work():
        with ThreadPoolExecutor(2) as pool:
            first = pool.submit(gate.park, "a", "green")
            assert gate.wait_for_arrival("a", 5)
            assert not first.done() and not seen
            second = pool.submit(gate.park, "b", "green")
            first.result(timeout=5)
            second.result(timeout=5)
        return "joined"

    def cancel():
        assert gate.arrived == {"a", "b"}
        assert not gate.released
        seen.append("cancel")

    assert gate.run(work, cancel) == "joined"
    assert seen == ["cancel"] and gate.released


@pytest.mark.parametrize("unit,stage,reason", [
    ("a", "green", "duplicate"), ("x", "green", "unexpected"),
    ("b", "refactor", "stage"),
])
def test_invalid_arrival(unit, stage, reason):
    gate = Gate({"a", "b"}, "green")

    def work():
        with ThreadPoolExecutor(1) as pool:
            first = pool.submit(gate.park, "a", "green")
            assert gate.wait_for_arrival("a", 5)
            gate.park(unit, stage)
            first.result(timeout=5)

    with pytest.raises(AssertionError, match=reason) as error:
        gate.run(work, lambda: pytest.fail("premature action"))
    assert "expected" in str(error.value) and "arrived" in str(error.value)
    assert gate.released


def test_missing_arrival():
    gate = Gate({"a", "b"}, "green", readiness=0.2)
    with pytest.raises(TimeoutError, match="readiness") as error:
        gate.run(lambda: gate.park("a", "green"), lambda: pytest.fail("partial"))
    assert "expected" in str(error.value) and "arrived" in str(error.value)
    assert gate.released


def test_early_return_and_exception():
    def fail():
        raise LookupError("original error")

    for work, kind, message in [(fail, LookupError, "original error"),
                                (lambda: None, AssertionError, "early")]:
        gate = Gate({"v"}, "red")
        with pytest.raises(kind, match=message):
            gate.run(work, lambda: pytest.fail("not ready"))
        assert gate.released


def test_parked_timeout():
    gate = Gate({"a", "b"}, "green", readiness=5, parked=0.1)
    with pytest.raises(TimeoutError, match="parked"):
        gate.run(lambda: gate.park("a", "green"), lambda: pytest.fail("missing"))
    assert gate.released


def test_completion_timeout():
    gate = Gate({"v"}, "red", completion=0.1)
    finish = Event()

    def work():
        gate.park("v", "red")
        finish.wait(5)

    try:
        with pytest.raises(TimeoutError, match="completion"):
            gate.run(work, lambda: None)
    finally:
        finish.set()
    assert gate.released


def test_cleanup_preserves_first_error():
    gate = Gate({"v"}, "red")

    def work():
        gate.park("v", "red")
        raise RuntimeError("secondary")

    def fail():
        raise LookupError("primary")

    with pytest.raises(LookupError, match="primary") as error:
        gate.run(work, fail)
    assert gate.released
    assert any("secondary" in note for note in error.value.__notes__)


def test_stalled_cleanup_is_supervised(tmp_path):
    log = tmp_path / "stall.log"
    with pytest.raises(TimeoutError, match="watchdog"):
        supervise([sys.executable, "-I", "-B", "-c", "import time;time.sleep(60)"],
                  log, timeout=0.5)
    assert "terminated" in log.read_text(encoding="utf8")


def test_inventory_drift(runner, tmp_path, monkeypatch):
    name = "tests/test_production_observation_cancel.py"
    path = "scripts/framework_test_inventory.json"
    manifest = runner.read(runner.ROOT / path)
    shadow = tmp_path / path
    shadow.parent.mkdir()
    shadow.write_bytes((runner.ROOT / path).read_bytes())
    for item in manifest["files"]:
        dest = tmp_path / item
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes((runner.ROOT / item).read_bytes())
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    (tmp_path / name).write_bytes(b"changed")
    with pytest.raises(ValueError, match="original changed: " + name):
        runner.inputs()
    shadow.write_text("{}", encoding="utf8")
    with pytest.raises(ValueError, match="inventory drift"):
        runner.inputs()
