"""Cross-branch behavior using only fake providers and synthetic inputs."""
from dataclasses import replace
from hashlib import sha256
from pathlib import Path
import json
import runpy
from types import SimpleNamespace

import pytest
from test_contracts import bundle, load
from unity_coder.core.ai_models import ModelError


def test_demo_requires_explicit_confined_mount(monkeypatch, tmp_path):
    host = tmp_path / "project"
    module = host / "Assets" / "Sample"
    module.mkdir(parents=True)
    monkeypatch.setenv("DEMO_ROOT", str(tmp_path / "demo"))
    monkeypatch.setenv("UNITY_HOST", str(host))
    for invalid in ("Assets", "Assets/../shared", "Packages/Foo", "Assets/absent"):
        monkeypatch.setenv("DEMO_GAME_MOUNT", invalid)
        with pytest.raises(ValueError):
            runpy.run_path("examples/isolated_demo/run.py")
    monkeypatch.setenv("DEMO_GAME_MOUNT", "Assets/Sample")
    assert runpy.run_path("examples/isolated_demo/run.py")["GAME"] == module


def test_no_target_sdk_in_distributed_helpers():
    for folder in ("src", "unity", "examples"):
        for path in Path(folder).rglob("*"):
            if path.suffix in {".cs", ".py", ".asmdef"}:
                text = path.read_text(encoding="utf-8")
                assert "Assets/JJGame/" not in text and "jj." not in text, path


def test_codex_workers_bind_context_before_reservation(tmp_path, bundle):
    from test_codex_backend import backend
    from unity_coder.core.coding_workers import ModelCodingWorkers, StageTokenBudgets
    _, calls, ledger, seen = backend(tmp_path)
    contract = load(bundle)
    unit = replace(contract.units[1], id="A")
    contract = replace(contract, units=(unit,))
    judge = SimpleNamespace(client=SimpleNamespace(config=SimpleNamespace(role="judge", model="other")))
    expected = sha256(b"approved").hexdigest()
    workers = ModelCodingWorkers(contract, calls, judge, token_budgets=StageTokenBudgets(green=128),
        context_requirements={unit.id: {"guide.txt": expected}})
    with pytest.raises(ModelError):
        workers.code(unit, "green", {"guide.txt":"stale"}, "", "attempt")
    assert not seen and ledger.totals() == (0, 0)
    workers.code(unit, "green", {"guide.txt":"approved"}, "", "attempt")
    assert seen[0]["output_allocation"] == 128 and expected in seen[0]["prompt"]
    assert contract.sha256 in seen[0]["prompt"] and ledger.totals() == (50, 12)


def packet():
    from unity_coder.core.evidence_packet import Source, make_packet
    info = dict(run="r", contract="c", candidate="s", unit="U", stage="test_review", policy="one")
    sources = (Source("p", "code", "patched", "patched", ("d",)),
               Source("d", "dep", "dependency", "optional"),
               Source("o", "extra", "optional" * 500, "optional"))
    return make_packet(info, sources, (), {}, {"code":"U"}, ("criterion",), "spec")


def test_delivery_reconstructs_bytes_and_rejects_forgery():
    from unity_coder.core.evidence_context_guard import optimize, validate_delivery
    p = packet()
    r = optimize(p, {"canonical_sha256":p.canonical_sha256, "selected":[]})
    assert r.decision == "use_optimized" and r.included == ("d", "p")
    validate_delivery(p, r)
    forged = r.optimized_input + " altered"
    with pytest.raises(ValueError):
        validate_delivery(p, replace(r, optimized_input=forged, optimized_sha256=sha256(forged.encode()).hexdigest()))


def test_unknown_selector_usage_blocks_without_retry(tmp_path):
    from unity_coder.core.context_optimizer import ContextOptimizer
    from unity_coder.core.context_call_accounting import CachedSelectionCalls
    seen = []
    def fail(*args, **kwargs):
        seen.append(args)
        raise ModelError("unknown")
    calls = CachedSelectionCalls(SimpleNamespace(generate=fail), tmp_path, "policy")
    opt = ContextOptimizer(tmp_path, calls, qualified=True, min_tokens=1)
    for _ in range(2):
        assert opt.run(packet(), "U").decision == "blocked"
    assert len(seen) == 1


def test_review_expands_only_from_verified_packet():
    from unity_coder.core.evidence_context_guard import optimize
    from unity_coder.core.judge_context_adapter import review
    p = packet()
    initial = optimize(p, {"canonical_sha256":p.canonical_sha256, "selected":[]})
    seen = []
    def send(text, op):
        seen.append((text, op))
        if len(seen) == 1:
            return {"request_context":["o"]}
        return {"valid":True, "explanation":"verified"}
    assert review(p, send, "review", "test_review", delivery=initial)["valid"]
    assert seen[0][1] != seen[1][1] and p.canonical_input in seen[1][0]
    with pytest.raises(ValueError):
        review(p, send, "review", "test_review", delivery=replace(initial, decision="blocked"))
    assert len(seen) == 2


def test_direct_parallel_receipts_do_not_share_usage(tmp_path):
    from concurrent.futures import ThreadPoolExecutor
    from threading import Barrier
    from unity_coder.core.direct_deepseek_client import DirectDeepSeekClient
    sync = Barrier(2)
    def transport(url, key, payload, timeout):
        count = int(payload["messages"][0]["content"])
        return {"id":"reply", "model":"deepseek-flash",
                "usage":{"prompt_tokens":count, "completion_tokens":2},
                "choices":[{"finish_reason":"stop","message":{"content":"{}"}}]}
    class Client(DirectDeepSeekClient):
        def generate(self, *args, **kwargs):
            reply = super().generate(*args, **kwargs)
            sync.wait(timeout=10)
            return reply
    client = Client("fake", state=tmp_path, transport=transport)
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(lambda n: client.generate_operation(n, n, max_output_tokens=10), ["4","7"]))
    for path in (tmp_path / "direct-usage").glob("*.json"):
        record = json.loads(path.read_bytes())
        assert record["usage"]["prompt_tokens"] == int(record["operation_id"])
    assert len(list((tmp_path / "direct-usage").glob("*.json"))) == 2
