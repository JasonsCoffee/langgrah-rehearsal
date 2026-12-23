"""Offline production controls, real Git workspaces and a host-owned lease."""
import json
from contextlib import contextmanager
from types import SimpleNamespace

import pytest

from scheduling_fixture import Host
from test_contracts import bundle
from test_delegated_apply import project
from test_local_executor import local
from test_workspaces import workspace
from unity_coder import delegated_apply as api
from unity_coder.core.architect_boundary import ArchitectBoundary, discover_context
from unity_coder.core.authority import Authority, Grant, Reviewer

CHANGE = "queue-reorder"
FIRST, SECOND = "U1-state", "U2-system"


def inventory(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*")
            if p.is_file() and ".git" not in p.parts}


def install(executor, services, review):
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
        dependencies={u.id: u.depends_on for u in executor.contract.units},
        reviewer=Reviewer("judge", "readonly", "offline-reviewer", "independent",
                          ("coder",), ("work",), ("offline-implementer",)))
    services.authority.initialize()


@pytest.fixture
def rig(project, local, tmp_path, monkeypatch, request):
    executor, services, workers, verified, repo, review = local
    schema = getattr(request, "param", "spec-driven")
    (project / "openspec/config.yaml").write_text("schema: " + schema + "\n")
    api.configure(project)
    context = discover_context(project, api.instructions(project, CHANGE), sources={})
    contract = executor.contract
    boundary = ArchitectBoundary(project, executor.root, executor.run_id, contract, context)
    install(executor, services, review)
    host = Host(tmp_path / "controls-pool")
    services.schedule = host.schedule(executor.run_id, contract.sha256)
    budget = executor.budget
    budget.begin_cycle(1, contract.sha256, {u.id: contract.lineage_for(u.id) for u in contract.units})
    path = ["provider/sub", "project/demo", "milestone/m06", "feature/queue", "contract/one"]
    budget.enroll(path, {k: dict(input=100000, output=20000, calls=12)
                         for k in path + ["unit/" + u.id for u in contract.units] + ["request"]})
    (repo / "user.txt").write_bytes(b"uncommitted")
    facts = SimpleNamespace(executor=executor, services=services, workers=workers, verified=verified,
                            repo=repo, root=project, host=host, schema=schema, boundary=boundary,
                            authorized=True, settled=True, output=services.integration.path,
                            decision=None, effects=[], active=False)
    facts.ids = dict(run=executor.run_id, revision=contract.sha256)

    @contextmanager
    def provider(root, raw):
        assert root == project
        facts.effects.append("dispatch")
        yield boundary, executor

    def steer(action, unit):
        facts.effects.append((action, unit))
        return executor.steer("credential", action, unit, reconcile=lambda: facts.settled)

    def controls(root, change):
        from unity_coder.production_controls import Binding, connect
        brief = dict(inventory=["Queue reorder"], exclusions=["Online sync"],
                     creative=["Reuse approved icons"], questions=[], dependencies=[FIRST],
                     estimates={"input": [1000, 2000, 3000]}, risks=["Shared verification"],
                     destinations=["Isolated game worktree"], decision=facts.decision)
        return connect(root, change, Binding(
            boundary=boundary, authority=services.authority, game=repo, output=facts.output,
            protected=(repo,), provider=provider, steer=steer,
            permitted=lambda command: facts.authorized, running=lambda: facts.active,
            readiness=lambda: dict(providers={"coder": "ready"}, tools={"render": "missing"},
                                   quota=None, secret="do-not-disclose"),
            brief=lambda: brief))

    facts.provider = SimpleNamespace(controls=controls)
    monkeypatch.setattr(api, "installed_host", lambda: facts.provider)
    return facts


def ask(rig, action, **kwargs):
    from unity_coder.production_controls import architect
    return architect(rig.root, CHANGE, action, **(rig.ids | kwargs))


def cli_request(rig, action, **kwargs):
    from control_worker import cli
    return cli(rig.root, CHANGE, action, rig.ids | kwargs)


def expansion():
    return dict(unit=SECOND, question="Include a second queue layout?",
                options=["Keep one layout", "Revise scope"], cost={"calls": 2},
                outputs=["Queue layout"])
