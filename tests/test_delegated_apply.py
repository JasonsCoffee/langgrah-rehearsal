"""Real OpenSpec discovery, isolated Git executor and offline service boundaries."""
from contextlib import contextmanager
import json
from pathlib import Path
import shutil

import pytest

from test_contracts import bundle
from test_workspaces import workspace
from test_local_executor import local
from unity_coder.core.architect_boundary import ArchitectBoundary, discover_context

pytestmark = pytest.mark.skipif(
    not shutil.which("node") or not Path("node_modules/@fission-ai/openspec/bin/openspec.js").exists(),
    reason="install the pinned OpenSpec CLI for Apply integration tests",
)


@pytest.fixture
def project(tmp_path, bundle):
    bundle[0]["task_links"][0]["task_ref"] = "queue-reorder:1"
    root = tmp_path / "planning"
    change = root / "openspec/changes/queue-reorder"
    (change / "specs/queue").mkdir(parents=True)
    for path in ("brainstorm.md", "proposal.md", "design.md", "specs/queue/spec.md"):
        (change / path).write_text("Preserve identity")
    (change / "tasks.md").write_text("- [ ] 1.1 Deliver queue\n")
    (root / "AGENTS.md").write_text("Original policy\n")
    return root


@pytest.mark.parametrize("schema", ["spec-driven", "superpowers"])
def test_real_apply_routes_to_graph_and_waits_without_replaying(project, local, schema):
    from unity_coder import delegated_apply as api
    root = project
    (root / "openspec/config.yaml").write_text("schema: " + schema + "\n")
    api.configure(root)
    api.configure(root)
    assert (root / "AGENTS.md").read_text().startswith("Original policy")
    payload = api.instructions(root, "queue-reorder")
    assert payload["schemaName"] == schema
    assert "LangGraph" in payload["instruction"] and "direct" in payload["instruction"]
    assert "mark complete as you go" not in payload["instruction"]
    executor, services, workers, verified, repo, review = local

    @contextmanager
    def host(selected, raw):
        context = discover_context(selected, raw, sources={})
        yield ArchitectBoundary(selected, executor.root, executor.run_id, executor.contract, context), executor

    for _ in range(2):
        report = api.dispatch(root, "queue-reorder", host)
        assert report["next_action"] == "wait"
        assert report["result"]["outcome"] == "awaiting_human_review"
        assert not report["eligible_tasks"]
    assert len(workers.calls) == 4
    assert verified[-1].full_suite and review.state()["decision"] == "pending"
    assert (root / "openspec/changes/queue-reorder/tasks.md").read_text() == "- [ ] 1.1 Deliver queue\n"


@pytest.mark.parametrize("failure", ["missing", "crash", "blocked", "drift", "wrong-change", "done"])
def test_stop_without_direct_implementation(project, failure, monkeypatch, capsys):
    from unity_coder import delegated_apply as api
    api.configure(project)
    change = project / "openspec/changes/queue-reorder"
    tasks = change / "tasks.md"
    if failure == "blocked":
        tasks.unlink()
    if failure == "done":
        tasks.write_text("- [x] 1.1 Deliver queue\n")
    if failure == "drift":
        (project / "openspec/schemas/spec-driven/schema.yaml").write_text("broken")
    before = {p:p.read_bytes() for p in project.rglob("*") if p.is_file()}
    called = []
    def broken(*args):
        called.append(True)
        raise RuntimeError("private details")
    monkeypatch.delenv("FRAMEWORK_APPLY_HOST", raising=False)
    if failure != "missing":
        monkeypatch.setattr(api, "installed_host", lambda: broken)
    name = "unknown" if failure == "wrong-change" else "queue-reorder"
    rc = api.main(["apply", "--root", str(project), "--change", name])
    assert rc != 0
    error = capsys.readouterr().err
    assert "blocked" in error and "private details" not in error
    assert bool(called) == (failure == "crash")
    assert before == {p:p.read_bytes() for p in project.rglob("*") if p.is_file()}


def test_unconfigured_and_custom_targets_are_not_overwritten(project):
    from unity_coder import delegated_apply as api
    with pytest.raises(ValueError):
        api.dispatch(project, "queue-reorder", None)
    schema = project / "openspec/schemas/superpowers/schema.yaml"
    schema.parent.mkdir(parents=True)
    schema.write_text("custom schema")
    with pytest.raises(ValueError):
        api.configure(project)
    assert schema.read_text() == "custom schema"
    assert (project / "AGENTS.md").read_text() == "Original policy\n"
    assert not (project / "openspec/schemas/spec-driven").exists()


def test_unbound_installed_host_stops_before_work(project, local, monkeypatch, capsys):
    from unity_coder import delegated_apply as api
    api.configure(project)
    executor, services, workers, verified, repo, review = local

    @contextmanager
    def provider(root, raw):
        context = discover_context(root, raw, sources={})
        yield ArchitectBoundary(root, executor.root, executor.run_id, executor.contract, context), executor

    monkeypatch.setattr(api, "installed_host", lambda: provider)
    assert api.main(["apply", "--root", str(project), "--change", "queue-reorder"]) != 0
    assert "blocked" in capsys.readouterr().err
    assert not workers.calls and not verified and executor.stage() == "prepare"
    assert services.budget.totals() == (0, 0)


def test_cli_resumes_authenticated_pass_without_marking_tasks(project, local, monkeypatch, capsys):
    from unity_coder import delegated_apply as api
    from unity_coder.core.local_executor import _verification
    from types import SimpleNamespace
    api.configure(project)
    executor, services, workers, verified, repo, review = local

    from unity_coder.core.authority import Authority, Grant, Reviewer

    scopes = [("engine", "*", "apply", "queue-reorder", executor.run_id),
              ("engine", "*", "complete", "finalize", services.integration.branch),
              ("judge", "*", "review", "final", "offline-reviewer")]
    for unit in executor.contract.units:
        if unit.role == "test":
            scopes.append(("judge", unit.id, "review", "tests", "offline-reviewer"))
        else:
            for stage in ("green", "refactor"):
                scopes.extend([("coder", unit.id, "work", stage, services.integration.branch),
                               ("engine", unit.id, "integrate", stage, services.integration.branch)])
            scopes.extend(("coder", unit.id, "write", path, services.integration.base_revision)
                          for path in unit.owns)
    grants = [Grant(str(i), executor.run_id, executor.contract.sha256, "human", role,
                    role, uid, action, resource, destination, 100, 1, ())
              for i, (role, uid, action, resource, destination) in enumerate(scopes)]
    services.authority = Authority(
        executor.root, executor.run_id, executor.contract.sha256, grants, clock=lambda: 1,
        identify=lambda role, uid: role, authenticate=review.authenticate,
        reviewer=Reviewer("judge", "readonly", "offline-reviewer", "independent",
                          ("coder",), ("work",), ("offline-implementer",)))
    services.authority.initialize()

    @contextmanager
    def provider(root, raw):
        context = discover_context(root, raw, sources={})
        yield ArchitectBoundary(root, executor.root, executor.run_id, executor.contract, context), executor

    def plugins(*, group, name):
        assert group == "unity_coder.apply_hosts" and name == "fixture"
        return [SimpleNamespace(load=lambda: provider)]

    monkeypatch.setenv("FRAMEWORK_APPLY_HOST", "fixture")
    monkeypatch.setattr(api, "entry_points", plugins)
    args = ["apply", "--root", str(project), "--change", "queue-reorder"]
    assert api.main(args) != 0
    assert json.loads(capsys.readouterr().out)["next_action"] == "wait"
    review.decide("credential", _verification(services.state["verification"]).request,
                  "accept", findings=())
    assert api.main(args) == 0
    report = json.loads(capsys.readouterr().out)
    assert report["eligible_tasks"] == ["queue-reorder:1"]
    assert len(workers.calls) == 4
    assert "[ ]" in (project / "openspec/changes/queue-reorder/tasks.md").read_text()


def test_policy_does_not_replace_existing_framework_checkout(project):
    from unity_coder import delegated_apply as api
    marker = project / "src/unity_coder/core/contracts.py"
    marker.parent.mkdir(parents=True)
    marker.touch()
    with pytest.raises(ValueError):
        api.configure(project)
    assert not (project / "openspec/schemas").exists()


def test_missing_operator_configuration_reports_actionable_reason(project, monkeypatch, capsys):
    from unity_coder import delegated_apply as api
    api.configure(project)
    monkeypatch.delenv("FRAMEWORK_APPLY_HOST", raising=False)
    assert api.main(["apply", "--root", str(project), "--change", "queue-reorder"]) != 0
    assert "FRAMEWORK_APPLY_HOST is unset" in capsys.readouterr().err


def test_superpowers_retains_review_and_evidence_requirements(project):
    from unity_coder import delegated_apply as api
    (project / "openspec/config.yaml").write_text("schema: superpowers\n")
    api.configure(project)
    instruction = api.instructions(project, "queue-reorder")["instruction"]
    assert "verification.md" in instruction
    assert "specification compliance" in instruction
    assert "code quality" in instruction
    assert "Red" in instruction and "freeze" in instruction
    assert "review inline" not in instruction.lower()


def test_policy_missing_after_configuration_stops_before_host(project):
    from unity_coder import delegated_apply as api
    api.configure(project)
    (project / "AGENTS.md").write_text("Original policy\n")
    with pytest.raises(ValueError):
        api.dispatch(project, "queue-reorder", lambda *args: pytest.fail("must not dispatch"))
