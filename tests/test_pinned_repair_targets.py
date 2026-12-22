"""Offline regression controls for mandatory reads during bounded repairs."""
from dataclasses import replace
import json

import pytest

from test_antigravity import events, quota
from test_contracts import bundle, load
from test_local_executor import local
from test_workspaces import git, workspace
from worker_context_probe import (
    EXPECTED, F, FILES, PATH, RAW, digest, edit, job, repair, response, workers,
)
from unity_coder.core.antigravity import AntigravityCoder
from unity_coder.core.execution_host import ExecutionHost
from unity_coder.core.local_executor import LocalExecutionServices
from unity_coder.core.model_calls import ModelCalls
from unity_coder.core.repair_evidence import record
from unity_coder.core.worker_context import select


def pinned(bundle, reply=None, **kwargs):
    uid = load(bundle).units[1].id
    worker, unit, calls = workers(bundle, True, reply, context_requirements={uid: {PATH: digest(RAW)}})
    worker.scope_for = lambda *args: job(bundle, **kwargs)
    return worker, unit, calls


@pytest.mark.parametrize("prefix", [b"", b"\xef\xbb\xbf"])
def test_selection_separates_full_read_from_method(bundle, prefix):
    raw = prefix + RAW
    scope = job(bundle, source=digest(raw))
    unit = load(bundle).units[1]
    files = FILES | {PATH: raw.decode(), "rules": "retain checks"}
    pins = {PATH: digest(raw), "rules": digest(b"retain checks")}
    package = select(scope, unit, files, F["diagnostic"], pins, lambda p: len(p.encode()) + 1024)
    data = json.loads(package.prompt.split("\n", 1)[1])
    assert data["files"] == {PATH: raw.decode(), "rules": "retain checks"}
    assert data["context_manifest"] == {"files": pins, "contract_sha256": scope.contract}
    assert data["source"] == digest(raw) and data["diagnostic"] == F["diagnostic"]
    method = RAW.splitlines()[2].strip()
    start = raw.index(method)
    assert data["editable"] == dict(start=start, end=start + len(method),
                                    text=method.decode(), sha256=digest(method))
    assert (package.start, package.end) == (start, start + len(method))
    assert not package.parent and package.level == "method" and F["marker"] not in package.prompt


def test_selection_rejects_alias_and_dependency_collision(bundle):
    alias = PATH.swapcase()
    scope = job(bundle, dependencies=((alias, digest(RAW)),))
    unit = load(bundle).units[1]

    def choose(level, required, parent=None):
        return select(replace(scope, level=level), unit, FILES | {alias: RAW.decode()},
                      F["diagnostic"], required, len, parent=parent, reason="check dependency")

    with pytest.raises(ValueError):
        choose("method", {alias: digest(RAW)})
    component = choose("component", {}, choose("method", {}))
    with pytest.raises(ValueError):
        choose("dependencies", {}, component)


def test_transport_exact_cost_and_one_short(bundle):
    worker, unit, calls = pinned(bundle)
    assert repair(worker, unit).files == {PATH: EXPECTED}
    prompt = calls.prompts[0][2]
    assert F["marker"] not in prompt and "field239" in prompt
    cost = len(prompt.encode()) + 1024
    for remaining in (cost, cost - 1):
        worker, unit, calls = pinned(bundle, input_limit=remaining)
        if remaining == cost:
            assert repair(worker, unit).files == {PATH: EXPECTED}
            assert len(calls.prompts) == 1 and calls.client.reserve_input(calls.prompts[0][2]) == cost
        else:
            with pytest.raises(ValueError):
                repair(worker, unit)
            assert not calls.prompts


@pytest.mark.parametrize("case", ["missing", "normalized", "stale", "signature", "revoked"])
def test_transport_blocks_before_send(bundle, case):
    worker, unit, calls = pinned(bundle)
    files = dict(FILES)
    if case == "missing":
        del files[PATH]
    elif case == "normalized":
        worker.context_requirements[unit.id][PATH] = digest(RAW.replace(b"\r\n", b"\n"))
    elif case == "stale":
        files[PATH] += " "
    elif case == "signature":
        worker.scope_for = lambda *args: job(bundle, level="signature")
    else:
        allowed = iter([True, False])
        worker.scope_for = lambda *args: job(bundle, authorize=lambda req: next(allowed, False))
    with pytest.raises(ValueError):
        repair(worker, unit, files)
    assert not calls.prompts

def test_edit_rejects_entire_batch(bundle):
    offset = RAW.index(b"field239")
    outside = dict(edit(), start=offset, end=offset + 8, expected=digest(b"field239"),
                   replacement="otherName")
    reply = json.dumps(dict(format="compact-v1", edits=[edit(), outside], reason="mixed"))
    worker, unit, calls = pinned(bundle, reply)
    with pytest.raises(ValueError):
        repair(worker, unit)
    assert len(calls.prompts) == 1 and "field239" in calls.prompts[0][2]


def test_replay_exact_proof_before_any_write(bundle, workspace, tmp_path, monkeypatch):
    manager, repo, _, contract = workspace
    b, root = bundle, tmp_path
    git(repo,'config','core.autocrlf','false')
    (repo/PATH).write_bytes(RAW)
    git(repo,'add',PATH)
    git(repo,'commit','-m','synthetic source')
    base=git(repo,'rev-parse','HEAD')
    _,s,*_=local.__wrapped__((manager,repo,base,contract),root)
    w,u,c=workers(b,True)
    s.tdd._frozen_hashes=s.tdd._test_hashes()
    s.budget.begin_cycle(1,contract.sha256,{u.id:(u.id,)})
    legacy=workers(b,False)[0]
    s.workers=legacy
    s.repair_workers=w
    seen=[]
    stream=events()
    stream[-1]["result"]["structured_output"]=json.loads(response(True))
    def fake(executable,args,payload,timeout):
        if "usage" in args:
            return json.dumps(quota()).encode()
        assert 'edits' in str(args) and F['marker'].encode() not in payload
        assert F['diagnostic'].encode() in payload
        seen.append(payload)
        return b'\n'.join(json.dumps(x).encode() for x in stream)
    monkeypatch.setattr("unity_coder.core.antigravity_cli._run",fake)
    for worker,compact in [(w,True),(legacy,False)]:
        client=AntigravityCoder(s.root,"run1",max_calls=2,authorize=lambda p:True,executable="fake",compact=compact)
        worker.context_requirements = {u.id: {PATH: digest(RAW), F["peer"]: digest(b"baseline")}}
        worker.coder=ModelCalls(client,s.budget,"run1")
    evidence=s.archive.put(base,"diagnostic",F["diagnostic"],"build")
    item=record([],run="run1",contract=contract.sha256,candidate=base,operation="verify",gate="compile",requirement="repair",
        classes={u.id:"implementation"},observed=F["diagnostic"],expected="compile",scope={u.id:[PATH]},
        evidence=[evidence],reproduce="build",recheck="build")
    ref=dict(s.archive.put(base,"finding",item,"build"),candidate=base,occurrence=item["occurrence"])
    s.state["repairs"]={u.id:[ref]}
    feedback=s._feedback({"stage":"green","repairs":s.state["repairs"]},u.id)
    granted = True
    w.scope_for = lambda *args: job(b, base=base, destination="stdio://agy",
                                    diagnostic=digest(feedback.encode()), authorize=lambda req: granted)
    s._code((u.id,), "green", "repair")
    target = s.integration.path / PATH
    peer = s.integration.path / F["peer"]
    assert target.read_bytes() == EXPECTED and (repo / PATH).read_bytes() == RAW
    assert len(seen) == 1 and s.budget.totals() == (11000, 90)
    head = git(s.integration.path, "rev-parse", "HEAD")

    resumed = LocalExecutionServices(manager, s.integration, s.budget, legacy, s.verifier,
                                     s.review, preflight=lambda: None, repair_workers=w)
    resumed.tdd._frozen_hashes = s.tdd._frozen_hashes.copy()
    resumed.state["repairs"] = s.state["repairs"]
    resumed._code((u.id,), "green", "repair")
    assert git(s.integration.path, "rev-parse", "HEAD") == head
    assert target.read_bytes() == EXPECTED and len(seen) == 1
    assert s.budget.totals() == (11000, 90)

    monkeypatch.setattr(ExecutionHost, "write_batch", lambda *args: pytest.fail("premature write"))
    read = resumed.effects.read

    def denied():
        before = target.read_bytes()
        with pytest.raises(ValueError):
            resumed._code((u.id,), "green", "repair")
        assert target.read_bytes() == before
        assert len(seen) == 1 and s.budget.totals() == (11000, 90)

    granted = False
    denied()
    granted = True
    peer.write_bytes(b"edited")
    denied()
    peer.write_bytes(b"baseline")
    target.write_bytes(EXPECTED + b" ")
    denied()
    target.write_bytes(EXPECTED)
    for fault in ("missing", "worker", "base", "tree"):
        def altered(name):
            value = read(name)
            if name == "worker-repair-" + u.id and fault == "worker":
                value["result"]["files"][PATH] = RAW.hex()
            if name == "apply-repair-" + u.id:
                if fault == "missing":
                    return None
                if fault == "base":
                    value["identity"]["base"] = "other"
                if fault == "tree":
                    value["expected"][PATH] = digest(RAW)
            return value
        monkeypatch.setattr(resumed.effects, "read", altered)
        denied()
    assert git(s.integration.path, "rev-parse", "HEAD") == head

