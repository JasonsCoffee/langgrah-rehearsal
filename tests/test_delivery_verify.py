"""Offline delivery exercises real accepted graph records and real task files."""
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

from test_final_review import (api, bind, result, ArchitectBoundary, discover_context,
                               _verification, project, local, bundle, workspace, needs_cli)
from test_workspaces import git
from test_contracts import Rules
from unity_coder.openspec_verify import _planning

CHANGE = "queue-reorder"
DELTA = """# Spec Delta

## Purpose

Preserve an item's identity when a developer changes its position in a queue.

## ADDED Requirements

### Requirement: Preserve identity
Moving an item SHALL preserve its identity.

#### Scenario: Move an item
- **WHEN** the selected item changes position
- **THEN** its identity remains unchanged
"""


def call(case, action, **kwargs):
    assert hasattr(api, "delivery"), "No controlled delivery entry point on the planning host"
    return api.delivery(case.config, action, **kwargs)


def accepted(project, local, bundle, schema):
    executor, services, _, _, repo, review = local
    (project/"openspec/config.yaml").write_text("schema: " + schema + "\n")
    folder = project/"openspec/changes"/CHANGE
    (folder/"specs/queue/spec.md").write_text(DELTA, encoding="utf8")
    (folder/".openspec.yaml").write_text("schema: " + schema + "\n")
    (folder/"proposal.md").write_text("# Proposal\n\n## Why\n\nPreserve identity when moving an item.\n\n## What Changes\n\n- Keep the queue item identity stable.\n")
    api.configure(project)
    judge = bind(services, result(CHANGE + ":1"))

    @contextmanager
    def host(root, raw):
        context = discover_context(root, raw, sources={})
        yield ArchitectBoundary(root, executor.root, executor.run_id, executor.contract, context), executor

    assert api.dispatch(project, CHANGE, host)["next_action"] == "wait"
    review.decide("credential", _verification(services.state["verification"]).request, "accept", findings=())
    assert api.dispatch(project, CHANGE, host)["result"]["outcome"] == "pass"
    contract = bundle[1]/"specs/003-queue-reorder/contract.v1.json"
    contract.write_bytes(json.dumps(bundle[0]).encode())
    assert sha256(contract.read_bytes()).hexdigest() == executor.contract.sha256
    candidate = services.integration.path
    allowed = {"inspect", "reconcile", "verify"}
    events = []
    def permit(action, pin):
        events.append((action, pin))
        return action in allowed

    config = dict(root=project, state=executor.root, candidate=candidate, run_id=executor.run_id,
                  change=CHANGE, runtime=bundle[1], contract="specs/003-queue-reorder/contract.v1.json",
                  rules=Rules(), actor="architect", permit=permit, checkpoint=lambda _: None)
    return SimpleNamespace(config=config, folder=folder, tasks=folder/"tasks.md", judge=judge,
                           allowed=allowed, events=events, repo=repo, contract=contract,
                           run=executor.root/".agent/runs/run1", head=git(candidate,"rev-parse","HEAD"))


@pytest.fixture
def case(project, local, bundle):
    return accepted(project, local, bundle, "superpowers")


def test_reconciliation_multiple_sources_and_duplicate(tmp_path):
    sources, tasks, old, artifacts = [], [], [], []
    for i in ("1", "2"):
        p = tmp_path/(i+".md")
        data = b"- [ ] keep\r\n"
        p.write_bytes(data.replace(b"[ ]", b"[x]"))
        sources.append(str(p))
        artifacts.append(dict(path=p.name, sha256=sha256(data).hexdigest()))
        tasks.append(dict(id=i, done=True, description="keep", sourcePath=str(p), line=1))
        old.append(dict(task_ref="c:"+i, done=False, description="keep", source_path=p.name, line=1))
    raw = dict(schemaName="s", changeName="c", tasks=tasks, contextFiles=dict(tasks=sources))
    context = dict(schema="s", change="c", tasks=old, artifacts=dict(tasks=artifacts), sources={})
    assert _planning(tmp_path, raw, context) == {"c:1","c:2"}
    tasks[1]["id"] = "1"
    old[1]["task_ref"] = "c:1"
    with pytest.raises(ValueError):
        _planning(tmp_path, raw, context)


@needs_cli
@pytest.mark.parametrize("schema", ["spec-driven", "superpowers"])
def test_reconciliation_and_proof(project, local, bundle, schema):
    c = accepted(project, local, bundle, schema)
    initial = c.tasks.read_bytes()
    # Independent of the new host, the existing Verify entry must reject
    # a surviving aggregate "accept" when a required vote is lost.
    from unity_coder.openspec_verify import verify
    c.tasks.write_bytes(initial.replace(b"[ ]", b"[x]"))
    raw = api.instructions(project, CHANGE, verifying=True)
    path = c.run/"review.json"
    original = path.read_bytes()
    try:
        path.write_text(json.dumps({**json.loads(original), "decisions":{}}))
        with pytest.raises(ValueError):
            verify(project, raw, c.config["state"], "run1", c.config["candidate"])
    finally:
        path.write_bytes(original)
        c.tasks.write_bytes(initial)
    preview = call(c, "preview")
    assert preview["completion"] == c.head and c.tasks.read_bytes() == initial
    c.allowed.remove("reconcile")
    with pytest.raises(ValueError):
        call(c, "reconcile")
    c.allowed.add("reconcile")
    c.tasks.write_bytes(initial+b"owner edit")
    with pytest.raises(ValueError):
        call(c, "reconcile")
    assert c.tasks.read_bytes() == initial+b"owner edit"
    c.tasks.write_bytes(initial)
    call(c, "reconcile")
    call(c, "reconcile")
    assert c.tasks.read_bytes() == initial.replace(b"[ ]", b"[x]")

    class Crash(Exception):
        pass
    def interrupt(stage):
        if stage == "before_verify_receipt":
            raise Crash
    c.config["checkpoint"] = interrupt
    with pytest.raises(Crash):
        call(c, "verify")
    c.config["checkpoint"] = lambda _: None
    proof = call(c, "verify")
    assert proof == call(c, "verify")
    assert proof["completion"] == c.head and set(proof["tasks"]) == {CHANGE+":1"}
    assert len(c.judge.prompts) == 1
    for file, key, bad in (("invocation", "context", {}), ("result","candidate_revision","other"),
                           ("review","decision","pending"), ("review","reviewer","forged"),
                           ("review","evidence_refs",[])):
        path = c.run/(file+".json")
        original = path.read_bytes()
        path.write_text(json.dumps({**json.loads(original), key:bad}))
        with pytest.raises(ValueError):
            call(c, "verify")
        path.write_bytes(original)
    c.tasks.write_bytes(b"")
    with pytest.raises(ValueError):
        call(c, "verify")
    c.tasks.write_bytes(initial.replace(b"[ ]", b"[x]"))
    c.contract.write_bytes(b"{}")
    with pytest.raises(ValueError):
        call(c, "verify")
    assert len(c.judge.prompts) == 1
