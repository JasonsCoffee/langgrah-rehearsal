"""Private crash fixture. The parent waits for each child to exit before reclaim."""
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

from test_contracts import load
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.executor import ProductionExecutor, StepResult
from unity_coder.core.lifecycle import RunLifecycle, RunLease
from unity_coder.core.resume import Recovery, run_worker
import unity_coder.core.executor as module


def main(folder, cut):
    contract = load((json.loads((folder / "input.json").read_bytes()), folder))
    root = folder / "state"
    lease = RunLease(root, "run", str(os.getpid()))
    lease.acquire(owner_alive=lambda _: False, reclaim_stale=True)
    budget = BudgetLedger(root, "run", input_limit=1000, output_limit=500,
                          max_cycles=3, max_added_units=2)
    life = RunLifecycle(root, "run", contract_version=1, contract_sha256=contract.sha256)
    active = root / life.prefix / "result.json"

    def halt(point):
        if point == cut:
            os._exit(23)

    class Service:
        def step(self, stage, op):
            assert stage == "prepare" and op == "v1-step2-prepare"
            with (root / "effect").open("x") as f:
                f.write(op)
            result = life.finish("cancelled", candidate_revision="baseline", reason="control end")
            halt("result")
            return StepResult("ended", {}, result)

        def reconcile(self, stage, op):
            if not (root / "effect").exists():
                return self.step(stage, op)
            assert (root / "effect").read_text() == op
            return StepResult("ended", {}, json.loads(active.read_bytes()))

    worker = ProductionExecutor(root, "run", contract, budget, lease, Service())
    write, unlink = module.atomic_write, Path.unlink

    def interrupt(directory, path, data):
        event = None
        if "/resumed-results/" in path:
            event = "archive"
        if path == worker.path:
            state = json.loads(data)
            if state["stage"] == "prepare" and "retire_result" not in state:
                event = "pending" if state["pending"] else "clear"
        if event:
            halt("before-" + event)
        write(directory, path, data)
        if event:
            halt(event)

    def remove(path, *args, **kwargs):
        if path == active:
            halt("before-remove")
        unlink(path, *args, **kwargs)
        if path == active:
            halt("remove")

    module.atomic_write = interrupt
    Path.unlink = remove

    def consent(record):
        assert record["operation"] == "v1-step1-prepare"
        with (root / "permission").open("x") as f:
            f.write(record["operation"])
        return True

    proof = Recovery("owner", "baseline", "v1-step1-prepare",
                     {"proof": sha256(b"verified").hexdigest()}, consent)
    report = run_worker(worker, authorize=lambda _: True, recovery=proof)
    lease.release()
    print(json.dumps([report, budget.totals()]))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
