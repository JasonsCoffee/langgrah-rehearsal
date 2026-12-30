"""Production admission and the independent test Judge's actual wire input."""
import json
from types import SimpleNamespace

import pytest

from production_fixture import approve, compiler, fixture
from test_local_executor import local
from test_model_coding_workers import Calls
from test_workspaces import git
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.workspaces import WorkspaceManager


def production(root):
    host, grants = compiler(root)
    jobs, checks = fixture("journeys"), fixture("checks")
    jobs["units"]["I"] = dict(jobs["units"]["H"], path="Tests/I.txt",
                              features=["play"], provides="behavior:round")
    (root / "Tests/I.txt").write_bytes(b"round assertion")
    checks[2].update(scenario="Assert state transition and cancellation")
    checks[5].update(scenario="Interact, restart and measure layout", rubric="selection survives",
                     capture="portrait after restart")
    checks.append(dict(checks[5], id="bonus-extra", features=["bonus"], scenario="bonus-only"))
    bundle = host.compile(jobs, checks)
    approve(bundle, grants)
    return host, grants, bundle, host.publish(bundle)


@pytest.fixture
def source(tmp_path):
    return production(tmp_path / "project")


@pytest.fixture
def workspace(source, tmp_path):
    host, _, bundle, contract = source
    repo = tmp_path / "repo"
    repo.mkdir()
    git(repo, "init", "-b", "fixture/base")
    git(repo, "config", "user.name", "Offline")
    git(repo, "config", "user.email", "fixture@example.invalid")
    git(repo, "config", "core.autocrlf", "false")
    inputs = dict(bundle.files())
    for ref in (contract.presentation_ref, contract.coding_profile_ref, contract.environment_ref):
        inputs[ref.path] = (host.root / ref.path).read_bytes()
    for unit in contract.units:
        for name in unit.owns:
            inputs[name] = (host.root / name).read_bytes() if unit.role == "test" else b"private-notes"
    for name, content in inputs.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_bytes(content)
    git(repo, "add", ".")
    git(repo, "commit", "-m", "baseline")
    manager = WorkspaceManager(repo, tmp_path / "w", contract, host.rules,
                               run_id="run1", imported_roots=())
    return manager, repo, git(repo, "rev-parse", "HEAD"), contract


@pytest.fixture
def case(local, source):
    ex, s, workers, verified, repo, review = local
    host, grants, bundle, contract = source
    judge = Calls("judge", "two", '{"valid":true,"explanation":"State covered"}')
    models = ModelCodingWorkers(contract, Calls("coder", "one", ""), judge)
    workers.review_tests = models.review_tests
    s.review_source = lambda: (host, bundle)
    s.review_access = lambda uid, packet: True
    return SimpleNamespace(**locals())


def begin(q):
    q.s.budget.begin_cycle(1, q.contract.sha256,
                           {u.id: q.contract.lineage_for(u.id) for u in q.contract.units})


def test_wire_and_replay(case):
    q = case
    begin(q)
    assert q.s.step("prepare", "first").next_stage == "red"
    prompts = {uid: text for _, uid, text, _ in q.judge.prompts}
    assert "Interact, restart and measure layout" in prompts["H"]
    assert "bonus-only" in prompts["H"] and "demo:2" in prompts["H"]
    assert "bonus" not in prompts["I"] and "demo:2" not in prompts["I"]
    assert "frozen behavior" not in prompts["I"] and "round assertion" not in prompts["H"]
    for uid, text in prompts.items():
        assert "private-notes" not in text and "author independent tests" not in text
        assert "portrait after restart" in text and "selection survives" in text
        assert "pending" in text and "human-visual" in text and "demo:1" in text
        assert "Assert state transition and cancellation" in text
        plan = json.loads(q.bundle.plan)
        assert plan["check_digest"] in text and plan["units"][uid]["test_hash"] in text
        data = json.loads(text.split("\n", 1)[1])["coverage"]
        ids = [row["id"] for row in data["checks"]]
        assert ids == sorted(set(ids))
        assert q.contract.sha256 in text and git(q.repo, "rev-parse", "HEAD") in text
    assert not q.verified and not q.s.tdd.frozen
    assert q.s.reconcile("prepare", "first").next_stage == "red"
    q.s.review_access = lambda uid, packet: False
    with pytest.raises((ValueError, PermissionError)):
        q.s.reconcile("prepare", "first")
    assert len(q.judge.prompts) == 2


@pytest.mark.parametrize("fault", ["resolver", "grant", "plan", "spec", "test", "rights", "inspector"])
def test_admission(case, fault):
    q = case
    begin(q)
    if fault == "resolver":
        q.s.review_source = None
    elif fault == "grant":
        q.grants.clear()
    elif fault == "plan":
        (q.host.root / "specs/001-demo/production.v1.json").write_bytes(b"{}")
    elif fault in ("spec", "test"):
        path = q.contract.spec.path if fault == "spec" else "Tests/I.txt"
        gitroot = q.s.integration.path
        (gitroot / path).write_bytes(b"changed")
        git(gitroot, "commit", "-am", "changed")
    else:
        q.s.review_access = None if fault == "inspector" else lambda uid, packet: uid != "I"
    with pytest.raises((ValueError, PermissionError)):
        q.s.step("prepare", "first")
    assert not q.judge.prompts and not q.workers.calls and q.s.budget.totals() == (0, 0)
