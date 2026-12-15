"""Frozen offline checks for the subscription-backed coder."""
import json
from pathlib import Path
import subprocess

import pytest

from unity_coder.core.ai_models import ModelError
from unity_coder.core.budget import BudgetLedger
from unity_coder.core.model_calls import ModelCalls


def quota(short=0.964, week=0.975):
    return {"status": "SUCCESS", "command": {"data": {"groups": [
        {"name": "Other", "buckets": []},
        {"name": "Gemini Models", "buckets": [
            {"id": "gemini-weekly", "window": "weekly", "remaining_fraction": week,
             "reset_time": "2026-12-22T00:48:23Z"},
            {"id": "gemini-5h", "window": "5h", "remaining_fraction": short,
             "reset_time": "2026-12-15T05:48:23Z"}]}]}}}


def events():
    return [
        {"event": "init", "conversation_id": "abc", "init": {
            "model": "gemini-4-neon-medium", "permission_mode": "request-review"}},
        {"event": "result", "result": {"conversation_id": "abc", "status": "SUCCESS",
            "num_turns": 1, "structured_output": {"files": {}, "reason": "checked"},
            "usage": {"input_tokens": 11000, "output_tokens": 90, "thinking_tokens": 50,
                      "cache_read_tokens": 10, "total_tokens": 11090}}}]


def backend(tmp_path, monkeypatch, *, readings=None, stream=None, approved=True, limit=2):
    from unity_coder.core.antigravity import AntigravityCoder
    seen = []
    values = iter(readings if readings is not None else [quota(), quota(.96, .97)])

    def run(argv, **kw):
        seen.append((argv, kw))
        if "usage" in argv:
            data = next(values)
            if data is None:
                raise subprocess.TimeoutExpired("usage", 1)
            raw = json.dumps(data)
        else:
            if stream == "timeout":
                raise subprocess.TimeoutExpired("secret", 1)
            raw = "\n".join(map(json.dumps, events() if stream is None else stream))
        return subprocess.CompletedProcess(argv, 0, raw.encode(), b"")

    monkeypatch.setattr(subprocess, "run", run)
    root = tmp_path / "state"
    ledger = BudgetLedger(root, "run", input_limit=120000, output_limit=10000,
                          max_cycles=3, max_added_units=2)
    ledger.begin_cycle(1, "contract", {"A": ("A",)})
    client = AntigravityCoder(root, "run", executable="agy", max_calls=limit,
                              authorize=lambda digest: approved and len(digest) == 64)
    return client, ModelCalls(client, ledger, "run"), ledger, seen


def send(calls, name="one"):
    return calls.generate(name, "A", "private context", max_output_tokens=128)


def test_medium_coder_and_durable_percentage_receipt(tmp_path, monkeypatch):
    client, calls, ledger, seen = backend(tmp_path, monkeypatch)
    answer = send(calls)
    assert send(calls) == answer and ledger.totals() == (11000, 90)
    assert json.loads(answer.text) == {"files": {}, "reason": "checked"}
    assert len(seen) == 3
    args, kw = seen[1]
    assert "gemini-4-neon-medium" in args and "--continue" not in args
    assert "--dangerously-skip-permissions" not in args
    settings = json.loads(args[args.index("--settings")+1])
    assert settings["useG1Credits"] is False and "write_file(*)" in settings["permissions"]["deny"]
    assert "private context" not in str(args) and b"private context" in kw["input"]
    assert not Path(kw["cwd"]).is_relative_to(tmp_path / "state")
    report = client.usage_report("one")
    assert report["quota"]["5h"]["remaining_percent"] == 96
    assert report["quota"]["weekly"]["remaining_percent"] == 97
    assert report["quota"]["weekly"]["reset_time"] == "2026-12-22T00:48:23Z"
    assert report["usage"]["thinking_tokens"] == 50
    assert "private context" not in json.dumps(report)


@pytest.mark.parametrize("fraction", [0, -1, 1.1, True, None, "0.5"])
def test_blocked_preflight_has_no_reservation(tmp_path, monkeypatch, fraction):
    _, calls, ledger, seen = backend(tmp_path, monkeypatch, readings=[quota(week=fraction)])
    with pytest.raises(ModelError):
        send(calls)
    assert ledger.totals() == (0, 0) and not ledger._read()["calls"] and len(seen) == 1


def test_rejected_before_any_cli_or_budget_use(tmp_path, monkeypatch):
    _, calls, ledger, seen = backend(tmp_path, monkeypatch, approved=False)
    with pytest.raises(ModelError):
        send(calls)
    assert not seen and ledger.totals() == (0, 0)


def test_postflight_quota_failure_does_not_replay(tmp_path, monkeypatch):
    client, calls, ledger, seen = backend(tmp_path, monkeypatch, readings=[quota(), None])
    assert send(calls) == send(calls)
    assert client.usage_report("one")["quota"] is None
    assert ledger.totals() == (11000, 90) and len(seen) == 3


@pytest.mark.parametrize("fault", ["model", "tool", "usage", "timeout", "identity", "status"])
def test_failed_dispatch_never_replays(tmp_path, monkeypatch, fault):
    stream = events()
    result = stream[-1]["result"]
    if fault == "model":
        stream[0]["init"]["model"] = "other"
    if fault == "tool":
        stream.insert(1, {"event": "step_update", "step_update": {"step_type": "tool"}})
    if fault == "identity":
        result["conversation_id"] = "different"
    if fault == "status":
        result["status"] = "ERROR"
    if fault == "usage":
        result["usage"]["input_tokens"] = True
    if fault == "timeout":
        stream = "timeout"
    _, calls, ledger, seen = backend(tmp_path, monkeypatch, stream=stream)
    for _ in range(2):
        with pytest.raises(ModelError) as caught:
            send(calls)
        assert "secret" not in str(caught.value)
    assert sum("--model" in args for args, _ in seen) == 1
    if fault in ("timeout", "usage"):
        assert ledger.totals()[1] == 128
    if fault == "status":
        assert ledger.totals() == (11000, 90)


def test_persistent_claim_limit(tmp_path, monkeypatch):
    _, calls, _, _ = backend(tmp_path, monkeypatch, limit=1)
    send(calls)
    _, restarted, _, seen = backend(tmp_path, monkeypatch, limit=1)
    with pytest.raises(ModelError):
        send(restarted, "two")
    assert not any("--model" in args for args, _ in seen)

