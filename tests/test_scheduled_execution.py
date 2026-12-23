"""Exercise both real delegated schemas, local Git workers and the stage driver."""
from contextlib import contextmanager

import pytest

from test_contracts import bundle
from test_workspaces import workspace
from test_local_executor import local
from test_delegated_apply import project
from scheduling_fixture import Host
from unity_coder import delegated_apply as api
from unity_coder.core.architect_boundary import ArchitectBoundary, discover_context


def provider(executor):
    @contextmanager
    def open_host(root, raw):
        context = discover_context(root, raw, sources={})
        yield ArchitectBoundary(root, executor.root, executor.run_id, executor.contract, context), executor
    return open_host


@pytest.mark.parametrize("schema", ["spec-driven", "superpowers"])
def test_scheduled_apply(project, local, tmp_path, schema):
    executor, services, workers, verified, repo, review = local
    host = Host(tmp_path / "pool")
    schedule = host.schedule(executor.run_id, executor.contract.sha256)
    services.schedule = schedule
    (project / "openspec/config.yaml").write_text("schema: " + schema + "\n")
    api.configure(project)
    dirty = repo / "user.txt"
    dirty.write_bytes(b"keep")
    original = services.verifier
    checks = []

    def verify(request, root, patches):
        assert host.peer.used()["slots"] == 1
        result = original(request, root, patches)
        checks.append(result)
        return result

    services.verifier = verify
    host.free["memory"] = 6
    report = api.dispatch(project, "queue-reorder", provider(executor))
    assert report["state"] == "waiting" and "memory" in report["reason"]
    assert not checks and not workers.calls
    waiting = executor.scheduling_status()
    assert waiting == report and waiting["operation"]
    assert executor.scheduling_status() == waiting
    host.free["memory"] = 10
    result = api.dispatch(project, "queue-reorder", provider(executor), resume=True)
    assert result["outcome"] == "awaiting_human_review"
    assert executor.scheduling_status() is None
    # The fixture's two green worker callbacks must rendezvous on a barrier.
    assert len(workers.calls) == 4 and workers.barrier.n_waiting == 0
    assert len(checks) == 3 and verified[-1].full_suite
    assert checks[-1].request == verified[-1] and checks[-1].full_suite_verified
    assert review.state()["decision"] == "pending"
    assert dirty.read_bytes() == b"keep" and not host.pool.used()
    assert {"U1-state", "U2-system"} <= {k for k, stage, _ in host.trace if stage == "green"}
    # A distinct downstream operation may consume only the jointly verified inputs.
    rev = checks[-1].request.candidate_revision
    host.passed["A"] = rev
    assert not schedule.choose(("I",), "green", rev)[0]
    host.passed["B"] = rev
    with schedule.reserve(("I",), "green", rev, "integration") as check:
        check()
        assert host.peer.used()["slots"] == 1
    assert not host.models and not host.pool.used()


@pytest.mark.parametrize("schema", ["spec-driven", "superpowers"])
def test_denied_preflight(project, local, tmp_path, schema, monkeypatch):
    executor, services, workers, verified, repo, _ = local
    host = Host(tmp_path / "pool")
    (project / "openspec/config.yaml").write_text("schema: " + schema + "\n")
    api.configure(project)
    def snapshot():
        return {p: p.read_bytes() for p in repo.rglob("*") if p.is_file() and ".git" not in p.parts}

    before = snapshot()
    monkeypatch.delenv("FRAMEWORK_APPLY_HOST", raising=False)
    with pytest.raises(api.ApplyBlocked, match="HOST"):
        api.dispatch(project, "queue-reorder")
    services.schedule = host.schedule(executor.run_id, "stale")
    with pytest.raises(api.ApplyBlocked, match="schedule"):
        api.dispatch(project, "queue-reorder", provider(executor))
    (project / "AGENTS.md").write_text("wrong route")
    with pytest.raises(api.ApplyBlocked):
        api.dispatch(project, "queue-reorder", provider(executor))
    assert not workers.calls and not verified and not host.trace
    assert not (executor.root / executor.path).exists()
    assert before == snapshot()
