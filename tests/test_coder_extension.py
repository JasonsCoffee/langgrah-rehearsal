"""Explicit, same-run claim extensions and operational restart through Apply."""
from hashlib import sha256
import json

import pytest
from test_architect_boundary import planning
from test_contracts import bundle
from test_local_executor import local
from test_workspaces import workspace

from unity_coder.cli import invoke_local
from unity_coder.core.architect_boundary import ArchitectBoundary, discover_context
from unity_coder.core.antigravity import AntigravityCoder
from unity_coder.core.ai_models import ModelError
from unity_coder.core.lifecycle import RunLifecycle
from unity_coder.core.executor import StepResult


def test_only_explicit_resume_reenters_graph(local, planning):
    executor, services, *_ = local
    payload, sources, _, root = planning
    boundary = ArchitectBoundary(root, executor.root, executor.run_id, executor.contract,
                                 discover_context(root, payload, sources=sources))
    original = services.step

    def stopped(stage, operation):
        result = RunLifecycle(executor.root, executor.run_id, contract_version=1,
                              contract_sha256=executor.contract.sha256).finish(
            "operational", candidate_revision="baseline", reason="unavailable")
        return StepResult("ended", {}, result)

    services.step = stopped
    assert invoke_local(boundary, executor)["next_action"] == "ended"
    services.step = original
    assert invoke_local(boundary, executor)["next_action"] == "ended"
    executor.resume_operational(reconcile=lambda: True)
    assert invoke_local(boundary, executor)["next_action"] == "wait"


@pytest.fixture
def stopped(tmp_path):
    client = AntigravityCoder(tmp_path, "sample", max_calls=1,
                              authorize=lambda _: False, executable="agy")
    root = tmp_path / ".agent/runs/sample"
    stage = "v1-step4-refactor"
    result = dict(run_id="sample", contract_version=1, contract_sha256="a"*64,
                  candidate_revision="b"*40, outcome="operational",
                  reason="Model transport requires reconciliation")
    def save(path, data):
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(json.dumps(data))
    save("result.json", result)
    save("executor-v1.json", dict(stage="ended", pending=None,
         steps=[dict(result=result, stage="refactor", operation_id=stage)]))
    save("services-v1/effects/transaction.json", dict(operation=stage, complete=True))
    save("services-v1/effects/code-"+stage+".json", dict(group=["A"], base="b"*40, stage="refactor"))
    calls = {}
    for op in ("first", stage+"-A"):
        name = sha256(op.encode()).hexdigest()+".json"
        identity = dict(client.request_identity(), call_id=op, role="coder", unit_id="A")
        if op == "first":
            client._claim(op)
            counts = dict(input_tokens=10, output_tokens=3)
            save("antigravity/usage/"+name, dict(operation_id=op, usage=counts))
            save("model-calls/"+name, dict(identity=identity, reply=counts))
        else:
            counts = dict(input_tokens=0, output_tokens=0)
            save("model-calls/"+name, dict(identity=identity, failure=counts))
            save("services-v1/effects/worker-"+op+".json",
                 dict(identity=dict(base="b"*40, stage="refactor", unit="A")))
        calls[op] = dict(actual=list(counts.values()), unit="A")
    save("budget.json", dict(calls=calls))
    return client, root, result


def extend(client, result, approved=True, limit=2):
    from unity_coder.core.coder_extension import extend_coder
    return extend_coder(client, result, new_limit=limit, authorization_ref="operator-12",
                        authorize=lambda grant: approved and grant["new_limit"] == 2)


def test_extension_counts_existing_claims(stopped):
    client, root, result = stopped
    previous = (root / "budget.json").read_bytes()
    for args in [(False, 2), (True, 1), (True, True)]:
        with pytest.raises(ValueError):
            extend(client, result, *args)
    updated = extend(client, result)
    assert updated.policy_sha256 != client.policy_sha256
    assert updated.max_calls == 2 and client.max_calls == 1
    assert (root / "budget.json").read_bytes() == previous
    updated._claim("next")
    with pytest.raises(ModelError):
        updated._claim("third")


@pytest.mark.parametrize("bad", ["candidate", "unsettled", "claim", "usage", "pending"])
def test_extension_rejects_drift(stopped, bad):
    client, root, result = stopped
    if bad == "candidate":
        result["candidate_revision"] = "c"*40
    elif bad == "unsettled":
        (root / "budget.json").write_text('{"calls":{}}')
    elif bad == "claim":
        (root / "antigravity/claims/extra.json").write_text("{}")
    elif bad == "usage":
        next((root / "antigravity/usage").glob("*.json")).write_text("{}")
    else:
        (root / "services-v1/effects/transaction.json").write_text('{"complete":false}')
    with pytest.raises(ValueError):
        extend(client, result)

def test_reconnect_requires_exact_reauthorization(stopped):
    from unity_coder.core.coder_extension import reconnect_coder
    client, root, result = stopped
    with pytest.raises(ValueError):
        reconnect_coder(client, "sample", authorize=lambda grant: True)
    updated = extend(client, result)
    updated._claim("next")
    with pytest.raises(ValueError):
        reconnect_coder(client, "sample", authorize=lambda grant: False)
    recovered = reconnect_coder(client, "sample",
                                authorize=lambda grant: grant["new_limit"] == 2)
    assert recovered.policy_sha256 == updated.policy_sha256
    with pytest.raises(ModelError):
        recovered._claim("third")
    path = root / "antigravity/limit-extension.json"
    path.write_text(json.dumps(dict(json.loads(path.read_bytes()), new_limit=3)))
    with pytest.raises(ValueError):
        reconnect_coder(client, "sample", authorize=lambda grant: True)

def test_resume_partial_refactor_preserves_finished_peer(local):
    executor, services, workers, verified, *_ = local
    for stage in ("prepare", "red", "code", "verify"):
        executor.advance(stage)
    first, second = services.state["group"]
    services.tdd.finish_refactor(first, reason="Reviewed before stop")
    services.state["patches"] = {first: {}}
    executor.advance("refactor")
    assert (first, "refactor") not in workers.calls
    assert workers.calls.count((second, "refactor")) == 1
    assert services.tdd.state(first).refactor_reason == "Reviewed before stop"
    assert set(services.state["patches"]) == {first, second}
    assert executor.advance("final_verify").next_stage == "review"
    assert verified[-1].full_suite
