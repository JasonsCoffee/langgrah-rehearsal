"""Frozen maintainer controls for exact and successor grants in real repositories."""
from dataclasses import replace
from types import SimpleNamespace
import pytest

from control_fixture import FIRST, SECOND, install, local, project, workspace
from scheduling_fixture import Host, WORK
from test_contracts import bundle as source_bundle
from test_production_authority import material, URL
from test_workspaces import git
from unity_coder.core import authority
from unity_coder.core.authority import Authority, Denied, Request
from unity_coder.core.ai_models import ModelConfig, ModelClient
from unity_coder.core.model_calls import ModelCalls
from unity_coder.core.production_scheduling import Job
from unity_coder.core.local_executor import WorkerPatch


@pytest.fixture
def bundle(source_bundle, request):
    data, _ = source_bundle
    if "parallel" not in request.node.name:
        data["test_links"][0]["implementing_units"] = [SECOND]
        data["units"][1]["acceptance"].pop(0)
        data["units"][1]["interfaces"] = []
    else:
        data["units"][2]["depends_on"] = []
    return source_bundle


@pytest.fixture
def case(project, local, tmp_path, monkeypatch, request):
    ex, s, workers, verified, repo, review = local
    host = Host(tmp_path / "pool")
    parallel = "parallel" in request.node.name
    if not parallel:
        host.jobs[SECOND] = Job(SECOND, WORK, needs=(FIRST,))
    s.schedule = host.schedule(ex.run_id, ex.contract.sha256)
    with monkeypatch.context() as m:
        m.setattr(Authority, "initialize", lambda self: None)
        install(ex, s, review)
    gate = s.authority
    q = SimpleNamespace(ex=ex, s=s, gate=gate, host=host, project=project, seen=[], checked=verified,
                        owner="human", now=1, writes={}, after_send=lambda: None, before=lambda: None)
    gate.clock = lambda: q.now
    gate.inspect = lambda req, text: (material(text),)
    scopes = []
    for key, g in list(gate.grants.items()):
        if g.operation != "write":
            continue
        limit = 1 if "exhaust" in request.node.name else 2
        grant = replace(g, limit=limit)
        gate.grants[key] = q.writes[g.unit] = grant
        gate.grants["send"+key] = replace(grant, id="send"+key, operation="send", limit=5,
                                          resource="model-coder", destination=URL, categories=("code",))
        if hasattr(authority, "Successor") and "legacy" not in request.node.name:
            scopes.append(authority.Successor(key, authority.digest(str(repo.resolve())),
                          s.integration.branch, 1, ("green","refactor"), gate.dependencies[g.unit], limit))
    gate.successors = tuple(scopes)
    gate.successor_owner = lambda: q.owner
    gate.initialize()

    def transport(url, key, payload, timeout):
        q.seen.append(payload["messages"][0]["content"])
        q.after_send()
        return {"id":"r", "model":"model-coder", "choices":[{"message":{"content":"done"},
                "finish_reason":"stop"}], "usage":{"prompt_tokens":5, "completion_tokens":2}}

    client = ModelClient(ModelConfig("coder", "openrouter", "model-coder", "secret",
                         base_url=URL.removesuffix("/chat/completions")), transport=transport)
    client.before_dispatch = lambda: q.before()
    calls = ModelCalls(client, ex.budget, ex.run_id, authority=gate)

    def code(unit, stage, files, feedback, operation_id):
        calls.generate(operation_id, unit.id, stage+unit.id, max_output_tokens=32)
        if parallel:
            workers.barrier.wait(timeout=30)
        return WorkerPatch({unit.owns[0]:stage.encode()}, "exercise real change")

    workers.code = code
    def check(req, root, patches):
        verified.append(req)
        ok = all((root/q.writes[k].resource).read_bytes() in (b"green", b"refactor")
                 for k in q.writes if set(s.tdd.units[k].acceptance) & set(req.test_selection))
        if ok:
            host.passed[FIRST] = req.candidate_revision
        from test_local_executor import Evidence, VerificationResult
        tests = Evidence(discovered=req.test_selection, executed=req.test_selection,
                         passed=req.test_selection if ok else (), failed=() if ok else req.test_selection)
        return VerificationResult(req,"tests","passed" if ok else "failed",failed_tests=tests.failed,
                                  test_result=tests, behavioral=True, full_suite_verified=ok and req.full_suite)
    s.verifier = check
    return q


def green(q):
    s = q.s
    s.budget.begin_cycle(1, s.contract.sha256, {u.id:s.contract.lineage_for(u.id) for u in s.contract.units})
    for stage in ("prepare","red","code","verify"):
        s.step(stage, stage)
    assert q.seen == ["green"+FIRST]
    assert (s.integration.path/q.writes[FIRST].resource).read_bytes() == b"green"
    assert s.tdd.state(FIRST).stage == "green_verified"


def test_authority_original_and_successor(case):
    q = case
    green(q)
    g = q.writes[FIRST]
    rev = git(q.s.integration.path,"rev-parse","HEAD")
    with pytest.raises(Denied):
        q.gate.require(replace(g.scope,destination=rev))
    q.gate.grants[g.id] = replace(g,destination=rev)
    with pytest.raises(Denied):
        q.gate.status(FIRST)
    q.gate.grants[g.id] = g
    q.s.step("refactor","polish")
    assert (q.s.integration.path/g.resource).read_bytes() == b"refactor"
    entries = [v for v in q.gate._read()["admissions"].values() if v["grant"] == g.id]
    assert len(entries) == 2 and any(v.get("proof") for v in entries)
    with pytest.raises(Denied):
        q.gate.require(g.scope)


@pytest.mark.parametrize("bad", ["owner","actor","branch","missing","stale","unrelated","frozen","alias"])
def test_lineage_hold(case,bad):
    q = case
    green(q)
    root = q.s.integration.path
    path = root/q.writes[FIRST].resource
    if bad == "owner":
        q.owner = "coder"
    elif bad == "actor":
        q.gate.identify = lambda role, unit: "other"
    elif bad == "branch":
        git(root,"switch","-c","other")
    elif bad == "missing":
        (q.s.root/q.s.state["evidence_ref"]).unlink()
    elif bad == "stale":
        proof = q.s.effects.read("verify-verify")
        proof["result"]["request"]["environment_sha256"] = "0"*64
        q.s.effects.write("verify-verify",proof)
    elif bad == "unrelated":
        git(root,"commit","--allow-empty","-m","foreign")
    elif bad == "frozen":
        (root/q.s.contract.spec.path).write_bytes(b"wrong")
    else:
        q.s.manager.rules.insensitive = True
        (root/path.name.upper()).write_bytes(b"foreign")
    with pytest.raises((ValueError, RuntimeError)):
        q.s.step("refactor","polish")
    assert len(q.seen) == 1 and len(q.s.budget._read()["calls"]) == 1
    assert path.read_bytes() == b"green"
