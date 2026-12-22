"""Real child process cuts and independently counted effects."""
import json
from pathlib import Path
import subprocess
import sys

import pytest
from test_contracts import bundle
from test_executor_graph import executor
from test_resume_transitions import stopped, decision
from unity_coder.core.resume import run_worker
from unity_coder.core.executor import StepResult


def launch(folder, cut=""):
    result = subprocess.run([sys.executable, str(Path(__file__).with_name("resume_transition_worker.py")),
                             str(folder), cut], capture_output=True, text=True, timeout=60)
    assert result.returncode == (23 if cut else 0), result.stderr
    if not cut:
        return json.loads(result.stdout.splitlines()[-1])


@pytest.mark.parametrize("cut", ["", "before-archive", "archive", "before-remove",
                                 "remove", "before-clear", "clear", "before-pending",
                                 "pending", "result"])
def test_retirement(executor, bundle, cut):
    w, _, b = executor
    stopped(w)
    b.reserve("prior", "U1-state", 25, 10)
    (w.root / "proof").write_bytes(b"verified")
    data, folder = bundle
    (folder / "input.json").write_text(json.dumps(data))
    w.lease.release()
    if cut:
        launch(folder, cut)
    first = launch(folder)
    assert first[0].get("outcome") == "cancelled" and first[1] == [25, 10]
    def trace():
        return {p.relative_to(w.root): p.read_bytes() for p in w.root.rglob("*") if p.is_file()}
    before = trace()
    assert launch(folder) == first and trace() == before
    assert (w.root / "effect").read_text() == "v1-step2-prepare"
    assert (w.root / "permission").read_text() == "v1-step1-prepare"
    steps = w._read()["steps"]
    assert [s["result"]["outcome"] for s in steps] == ["operational", "cancelled"]
    archived = list((w.root / w.prefix / "resumed-results").rglob("*.json"))
    assert any(json.loads(p.read_bytes()) == steps[0]["result"] for p in archived)


@pytest.mark.parametrize("choice,stage", [("implementation","repair"), ("contract","rework"),
                                          ("accept","finalize")])
def test_exact_successor(executor, choice, stage):
    w, services, _ = executor
    stopped(w, "awaiting_human_review")
    decision(w, choice)
    w.resume_review()
    calls = []
    def enter(actual, op):
        calls.append(actual)
        raise ValueError("stop after observing entry")
    services.step = enter
    run_worker(w, authorize=lambda _: True, limit=1)
    assert calls == [stage]
