"""End-to-end host boundaries with simulated CLI output."""
from dataclasses import replace
from types import SimpleNamespace

import pytest

from test_antigravity import backend, events, send
from test_contracts import bundle, load
from unity_coder.core.ai_models import ModelError
from unity_coder.core.coding_workers import ModelCodingWorkers
from unity_coder.core.model_calls import ModelCalls


def test_mismatched_run_cannot_claim_against_another_ledger(tmp_path, monkeypatch):
    from unity_coder.core.antigravity import AntigravityCoder
    _, _, ledger, seen = backend(tmp_path, monkeypatch)
    wrong = AntigravityCoder(ledger.root, "other", max_calls=1, authorize=lambda _: True)
    with pytest.raises(ValueError):
        ModelCalls(wrong, ledger, "run")
    assert not seen


def test_ambiguous_conversation_retains_reservation(tmp_path, monkeypatch):
    stream = events()
    stream[-1]["result"]["conversation_id"] = "unrelated"
    _, calls, ledger, _ = backend(tmp_path, monkeypatch, stream=stream)
    with pytest.raises(ModelError):
        send(calls)
    assert ledger.totals()[1] == 128


def test_streamed_json_answer_reaches_ownership_check(tmp_path, monkeypatch, bundle):
    stream = events()
    result = stream[-1]["result"]
    del result["structured_output"]
    result["response"] = '{"files":{"other.txt":"x"},"reason":"bad path"}'
    _, calls, ledger, _ = backend(tmp_path, monkeypatch, stream=stream)
    contract = load(bundle)
    unit = replace(contract.units[1], id="A")
    judge = SimpleNamespace(client=SimpleNamespace(config=SimpleNamespace(role="judge", model="other")))
    workers = ModelCodingWorkers(replace(contract, units=(unit,)), calls, judge, max_output_tokens=128)
    with pytest.raises(ModelError, match="Invalid structured output"):
        workers.code(unit, "green", {}, "", "attempt")
    assert ledger.totals() == (11000, 90)

