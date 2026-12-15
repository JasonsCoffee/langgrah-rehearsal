"""CLI 1.5.30 can emit a terminal finish step before the result."""
import pytest

from test_antigravity import backend, events, send
from unity_coder.core.ai_models import ModelError


@pytest.mark.parametrize("fault", ["none", "tool", "after_finish", "foreign", "duplicate"])
def test_finish_before_result(tmp_path, monkeypatch, fault):
    stream = events()
    step = {"conversation_id": "abc", "step_type": "finish", "state": "DONE"}
    stream.insert(1, {"event": "step_update", "step_update": step})
    if fault == "tool":
        step["tool_name"] = "run_command"
    elif fault == "after_finish":
        stream.insert(2, {"event": "step_update", "step_update": dict(step, step_type="agent_response")})
    elif fault == "duplicate":
        stream.insert(2, stream[1])
    elif fault == "foreign":
        step["conversation_id"] = "different"
    client, calls, ledger, seen = backend(tmp_path, monkeypatch, stream=stream)
    if fault == "none":
        assert send(calls).response_id == "abc"
    else:
        with pytest.raises(ModelError):
            send(calls)
    assert ledger.totals() == (11000, 90)
    assert len(seen) == 3
