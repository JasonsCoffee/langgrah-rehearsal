"""Synthetic service boundary for real process death, leases, Git and executor state."""
import json
import os
from pathlib import Path
import subprocess
import sys

from test_contracts import load
from test_workspaces import git
from unity_coder.core.executor import ProductionExecutor, StepResult
from unity_coder.core.journal import OperationJournal
from unity_coder.core.lifecycle import RunLease, RunLifecycle
from unity_coder.core.storage import atomic_write
from test_ledger_admission import ledger

CONTROL = json.loads(Path("tests/fixtures/resume/control.json").read_bytes())


def prepare(bundle, workspace):
    data, root = bundle
    _, repo, base, _ = workspace
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    candidate = git(repo, "commit-tree", tree, "-p", base, "-m", "isolated candidate")
    git(repo, "update-ref", "refs/heads/probe", base)
    (root / "plan.json").write_text(json.dumps([data, base, candidate]))
    return root


def launch(root, cut="", *, expected=0):
    child = subprocess.run([sys.executable, __file__, str(root), cut],
                           capture_output=True, text=True, timeout=70)
    assert child.returncode == expected, child.stderr
    if not expected:
        return json.loads(child.stdout.splitlines()[-1])


class Services:
    def __init__(self, root, contract, budget, base, candidate, mode):
        self.root, self.contract, self.budget = root, contract, budget
        self.repo = root / "host/Assets/Game"
        self.base, self.candidate, self.mode = base, candidate, mode
        self.journal = OperationJournal(root, "run1")

    def cut(self, point):
        if self.mode == point:
            os._exit(23)

    def once(self, name):
        with (self.root / ("effect-" + name)).open("x") as stream:
            stream.write(name)

    def step(self, stage, op):
        self.cut("planning" if stage == "prepare" else "before-" + stage)
        return self.reconcile(stage, op)

    def reconcile(self, stage, op):
        root = self.root
        if stage == "code":
            b = self.budget
            calls = b._read()["calls"]
            if "pay" not in calls:
                b.reserve("pay", "U1-state", 20, 5, role="coder")
                self.cut("reserved")
                b.dispatch("pay")
                self.once("send")
                self.cut("sent")
                b.reconcile("pay", 5, 1)
                self.cut("receipt")
            assert b.totals() == (5, 1)
            self.journal.begin(op, kind="apply", before=self.base, after=self.candidate, owner="host")
            head = git(self.repo, "rev-parse", "refs/heads/probe")
            result = self.journal.reconcile(op, actual_revision=head, owner_alive=lambda _: False)
            if result == "retry":
                self.once("git")
                git(self.repo, "update-ref", "refs/heads/probe", self.candidate, self.base)
                self.cut("git")
                self.journal.reconcile(op, actual_revision=self.candidate, owner_alive=lambda _: False)
        if stage == "verify":
            self.journal.begin(op, kind="verify", before=self.base, after=self.candidate,
                               owner="verifier", request_id=op)
            if not (root / "verified.json").exists():
                self.once("verifier")
                atomic_write(root, "verified.json", json.dumps(
                    dict(request_id=op, candidate_revision=self.candidate)).encode())
                self.cut("verification")
            self.journal.complete_verification(op, request_id=op,
                candidate_revision=self.candidate, evidence_ref="verified.json")
        if not (root / ("effect-" + stage)).exists():
            self.once(stage)
        if stage == "review":
            life = RunLifecycle(root, "run1", contract_version=1, contract_sha256=self.contract.sha256)
            target = root / ".agent/runs/run1/result.json"
            if not target.exists():
                self.cut("review")
                life.finish("awaiting_human_review", candidate_revision=self.candidate,
                            reason="verified", evidence_refs=("verified.json",))
                self.cut("terminal")
            return StepResult("ended", {}, json.loads(target.read_bytes()))
        stages = CONTROL["stages"]
        return StepResult(stages[stages.index(stage)+1], {})


def main(root, mode):
    from unity_coder.core.resume import run_worker
    data, base, candidate = json.loads((root / "plan.json").read_bytes())
    contract = load((data, root))
    lease = RunLease(root, "run1", str(os.getpid()))
    try:
        lease.acquire(owner_alive=lambda _: mode == "rival", reclaim_stale=True)
    except ValueError:
        sys.exit(12)
    try:
        b = ledger(root, "run1")
        if not (root / b.path).exists():
            b.begin_cycle(1, contract.sha256, {u.id: contract.lineage_for(u.id) for u in contract.units})
            path = ["provider/sub", "project/demo", "milestone/m", "feature/game", "contract/task"]
            limits = {k: CONTROL["limits"] for k in path + ["request"] +
                      ["unit/"+u.id for u in contract.units]}
            b.enroll(path, limits)
            b.protect_final(30, 10, judge_calls=2)
        services = Services(root, contract, b, base, candidate, mode)
        executor = ProductionExecutor(root, "run1", contract, b, lease, services)
        report = run_worker(executor, authorize=lambda stage: mode != "revoked",
                            limit=1 if mode == "tick" else 12)
        print(json.dumps(report))
    finally:
        lease.release()


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
