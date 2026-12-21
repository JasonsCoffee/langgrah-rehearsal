"""Admission, restart and charge conservation at the actual model boundary."""
from concurrent.futures import ThreadPoolExecutor
from threading import Event, Barrier
import json
import shutil

import pytest

from test_production_authority import grant, policy, request, URL, Denied
from unity_coder.core.ai_models import ModelClient, ModelConfig, ModelError
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.model_calls import ModelCalls


def calls(root, gate, seen, *, send=None, endpoint=URL, role="coder", upstream=""):
    def transport(url, key, payload, timeout):
        seen.append((url, payload["messages"][0]["content"]))
        if send:
            send()
        return {"id": "receipt", "model": "model-" + role,
                "choices": [{"message": {"content": "done"}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 5, "completion_tokens": 2}}
    settings = ModelConfig(role, "openrouter", "model-" + role, "secret",
                           base_url=endpoint.removesuffix("/chat/completions"), upstream_provider=upstream)
    ledger = BudgetLedger(root, "run", input_limit=100000, output_limit=3000,
                          max_cycles=2, max_added_units=2)
    ledger.begin_cycle(1, "contract", {u: (u,) for u in ("A", "B", "C")})
    return ModelCalls(ModelClient(settings, transport=transport), ledger, "run", authority=gate)


def pay(client, name, unit="A", text="code"):
    return client.generate(name, unit, text, max_output_tokens=32)


def test_two_assignments_then_revocation(tmp_path):
    grants = grant(), grant(id="independent", unit="C")
    gate = policy(tmp_path, *grants)
    seen = []
    client = calls(tmp_path, gate, seen)
    pay(client, "one")
    pay(client, "two")
    pay(client, "two")
    gate.revoke("human", "g1")
    reopened = calls(tmp_path, policy(tmp_path, *grants, start=False), seen)
    with pytest.raises(Denied):
        pay(reopened, "three")
    assert reopened.budget.totals() == (10, 4) and len(seen) == 2
    pay(reopened, "four", "C")
    assert len(seen) == 3 and reopened.budget.totals() == (15, 6)


def test_admission_race_under_one_grant(tmp_path):
    g = grant(limit=1)
    gate = policy(tmp_path, g)
    seen = []
    barrier = Barrier(2)
    def attempt(name):
        client = calls(tmp_path, policy(tmp_path, g, start=False), seen)
        barrier.wait(10)
        try:
            pay(client, name)
            return True
        except Denied:
            return False
    with ThreadPoolExecutor(max_workers=2) as pool:
        assert sorted(pool.map(attempt, ["left", "right"])) == [False, True]
    assert len(seen) == 1 and calls(tmp_path, gate, seen).budget.totals() == (5, 2)


def test_revoked_after_reservation_no_transport(tmp_path, monkeypatch):
    gate = policy(tmp_path)
    seen = []
    client = calls(tmp_path, gate, seen)
    reserve = client.budget.reserve
    def withdraw(*args, **kwargs):
        reserve(*args, **kwargs)
        gate.revoke("human", "g1")
    monkeypatch.setattr(client.budget, "reserve", withdraw)
    with pytest.raises(Denied):
        pay(client, "stopped")
    assert not seen and client.budget.totals() == (0, 0)


def test_late_receipt_settled_once_and_quarantined(tmp_path):
    gate = policy(tmp_path)
    seen, sent, finish = [], Event(), Event()
    def send():
        sent.set()
        assert finish.wait(10)
    client = calls(tmp_path, gate, seen, send=send)
    with ThreadPoolExecutor(max_workers=1) as pool:
        pending = pool.submit(pay, client, "late")
        assert sent.wait(10)
        gate.steer("human", "cancel", "A")
        finish.set()
        with pytest.raises(Denied):
            pending.result(timeout=10)
    with pytest.raises(Denied):
        pay(calls(tmp_path, policy(tmp_path, start=False), seen), "late")
    assert len(seen) == 1 and client.budget.totals() == (5, 2)


def test_interruption_unknown_hold_survives(tmp_path):
    gate = policy(tmp_path)
    seen = []
    def lost():
        raise OSError("no receipt")
    client = calls(tmp_path, gate, seen, send=lost)
    with pytest.raises(ModelError):
        pay(client, "lost")
    with pytest.raises(ModelError, match="reconciliation"):
        pay(calls(tmp_path, policy(tmp_path, start=False), seen), "lost")
    assert len(seen) == 1 and client.budget.totals() == (1028, 32)


def test_expired_or_changed_on_restart(tmp_path):
    policy(tmp_path)
    gate = policy(tmp_path, start=False, clock=lambda: 100)
    with pytest.raises(Denied):
        gate.require(request())
    for field in ("operation", "unit", "resource", "destination", "role"):
        with pytest.raises(Denied):
            policy(tmp_path, start=False).require(request(**{field: "changed"}))


@pytest.mark.parametrize("raw", [b'{"format_version":999}', b'{}', b'{'])
def test_bad_version_or_partial_copy_stops(tmp_path, raw):
    original = tmp_path / "original"
    gate = policy(original)
    gate.revoke("human", "g1")
    before = (original / gate.path).read_bytes()
    assert json.loads(before)["format_version"] == 1
    for folder in ("broken", "restored"):
        copy = tmp_path / folder
        shutil.copytree(original, copy)
        path = copy / gate.path
        if folder == "broken":
            path.write_bytes(raw)
        with pytest.raises(Denied):
            policy(copy, start=False).require(request())
        assert path.read_bytes() == (raw if folder == "broken" else before)
    assert (original / gate.path).read_bytes() == before
