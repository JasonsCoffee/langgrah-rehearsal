"""Reconnect to the same stopped run with a fresh lease and no service access."""
from hashlib import sha256
import json
import os
from pathlib import Path
import sys

from test_contracts import load
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.executor import ProductionExecutor
from unity_coder.core.lifecycle import RunLease
from unity_coder.core.resume import Recovery, run_worker


def main(folder: Path, mode: str) -> None:
    contract = load((json.loads((folder / "input.json").read_bytes()), folder))
    root = folder / "state"
    lease = RunLease(root, "run", str(os.getpid()))
    lease.acquire(owner_alive=lambda _: False, reclaim_stale=True)
    budget = BudgetLedger(root, "run", input_limit=1000, output_limit=500,
                          max_cycles=3, max_added_units=2)
    worker = ProductionExecutor(root, "run", contract, budget, lease, object())
    queries = []

    def allowed(grant):
        queries.append(grant["operation"])
        return mode == "eligible"

    recovery = Recovery("owner", "baseline", "v1-step1-prepare",
                        {"proof": sha256(b"verified").hexdigest()}, allowed)
    report = run_worker(worker, authorize=lambda _: True, recovery=recovery)
    lease.release()
    print(json.dumps([report, budget.totals(), queries]))


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
