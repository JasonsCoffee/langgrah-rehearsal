"""Offline acceptance for complete suite scheduling and reporting."""
import importlib.util
import json
from pathlib import Path

import pytest


@pytest.fixture(scope="module")
def runner():
    script = Path(__file__).resolve().parents[1] / "scripts/run_framework_tests.py"
    spec = importlib.util.spec_from_file_location("framework_runner", script)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


A = "tests/test_a.py::test_work[1]"
B = "tests/test_a.py::test_work[2]"
C = "tests/test_b.py::test_more"


def phases():
    return [dict(nodeid=n, phase=p, outcome="passed", run="fresh", worker="w")
            for n in (A, B, C) for p in ("setup", "call", "teardown")]


def test_exit_alone_cannot_certify_coverage():
    partial = phases()[:-3]
    naive = lambda exit_code, reports: exit_code == 0
    assert naive(0, partial)
    assert {e["nodeid"] for e in partial} != {A, B, C}


def test_inventory(runner):
    runner.check_inventory([A, B], [A, B, C], [C, B, A], "pin", "pin")
    for actual in ([A, B], [A, A, C], [A, B, C, C], [A, B, "other"]):
        with pytest.raises(ValueError):
            runner.check_inventory([A, B], [A, B, C], actual, "pin", "pin")
    with pytest.raises(ValueError):
        runner.check_inventory([A, B], [A], [A], "pin", "pin")
    with pytest.raises(ValueError):
        runner.check_inventory([A], [A], [A], "pin", "changed")


@pytest.mark.parametrize("flag", ["-k work", "-m quick", "--lf", "--deselect=tests"])
def test_selection(runner, flag):
    with pytest.raises(ValueError):
        runner.check_environment({"PYTEST_ADDOPTS": flag})


@pytest.mark.parametrize("defect", [
    "missing", "duplicate", "prior", "wrong worker", "skipped", "failed", "xpassed",
    "wrong order", "extra", "teardown", "exit",
])
def test_phase_rejection(runner, defect):
    rows = phases()
    def verify(exit_code):
        runner.check_phases([A, B, C], rows, "fresh", "w", exit_code)
    verify(0)
    if defect == "missing":
        del rows[1]
    elif defect == "duplicate":
        rows[1] = rows[0]
    elif defect == "prior":
        rows[1]["run"] = "cached"
    elif defect == "wrong worker":
        rows[1]["worker"] = "other"
    elif defect == "wrong order":
        rows.reverse()
    elif defect == "extra":
        rows.append(rows[-1])
    elif defect == "teardown":
        rows.pop()
    elif defect != "exit":
        rows[1]["outcome"] = defect
    with pytest.raises(ValueError):
        verify(1 if defect == "exit" else 0)


def test_schedule(runner):
    costs = {"a": 10, "b": 5, "c": 5}
    for modules in (list("abcde"), list("edcba")):
        exclusive, parallel = runner.schedule(modules, costs, 2)
        assert set(exclusive) == {"d", "e"}
        assert len(parallel) == 2
        assert sorted(m for group in parallel for m in group) == list("abc")
        assert all(sum(costs[m] for m in group) == 10 for group in parallel)
    for cap in (0, -1, 1000):
        with pytest.raises(ValueError):
            runner.schedule(["a"], costs, cap)


def test_worker_isolation(runner, tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    (root / "test_sample.py").write_text(
        "import os, pathlib, tempfile\n"
        "def test_real(tmp_path):\n"
        "    marker = pathlib.Path(tempfile.gettempdir()) / 'marker'\n"
        "    with marker.open('x') as f: f.write(str(tmp_path))\n"
        "    assert pathlib.Path(os.environ['HOME']).is_dir()\n")
    homes = []
    for label in ("one", "two"):
        folder = tmp_path / label
        code = runner.run_worker(root, folder, ["test_sample.py"], "run", label, 60)
        assert code == 0
        markers = list(folder.rglob("marker"))
        assert len(markers) == 1
        homes.append(Path(markers[0].read_text()))
        assert homes[-1].is_relative_to(folder)
        rows = [json.loads(line) for line in (folder / "events.jsonl").read_text().splitlines()]
        runner.check_phases(["test_sample.py::test_real"], rows, "run", label, 0)
        with pytest.raises(FileExistsError):
            runner.run_worker(root, folder, ["test_sample.py"], "run", label, 60)
    assert homes[0] != homes[1]


def test_crash_retains_first_failure(runner, tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    (root / "test_loss.py").write_text(
        "import os\ndef test_first(): assert False, 'first fault'\n"
        "def test_second(): os._exit(17)\n")
    out = tmp_path / "e"
    assert runner.run_worker(root, out, ["test_loss.py"], "r", "x", 60) != 0
    assert "first fault" in (out / "events.jsonl").read_text()
    assert (root / "test_loss.py").exists()


def test_supervisor_timeout(runner, tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    (root / "test_slow.py").write_text("import time\ndef test_wait(): time.sleep(90)\n")
    out = tmp_path / "o"
    assert runner.run_worker(root, out, ["test_slow.py"], "r", "x", 3) != 0
    assert (root / "test_slow.py").exists()
    assert json.loads((out / "exit.json").read_text())["timeout"] is True


def test_pair(runner):
    def trial(i, elapsed):
        return dict(attempt=i, elapsed_ns=elapsed, pin="p", config="c", passed=True, run=str(i))
    first = trial(1, 899_999_999_999)
    second = trial(2, 1)
    runner.check_pair(first, second)
    for change in (dict(elapsed_ns=900_000_000_000), dict(elapsed_ns=-1),
                   dict(attempt=3), dict(pin="new"), dict(config="new"),
                   dict(passed=False), dict(run="1")):
        with pytest.raises(ValueError):
            runner.check_pair(first, {**second, **change})

