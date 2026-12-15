"""Single-prompt schema enforcement as observed in Antigravity CLI 1.5.30."""
import json
import pytest

from test_antigravity import backend, events, send
from unity_coder.core.ai_models import ModelError


@pytest.mark.parametrize("fault", ["none", "third", "conflict", "missing_finish", "missing_schema", "tool"])
def test_two_turn_schema_echo(tmp_path, monkeypatch, fault):
    stream = events()
    result = stream[-1]["result"]
    result["num_turns"] = 3 if fault == "third" else 2
    text = json.dumps(result["structured_output"])
    result["response"] = text + "\n" + (text.replace("checked", "different") if fault == "conflict" else text) + "\n"
    steps = ["user_input", "agent_response", "user_input", "agent_response", "finish"]
    if fault == "missing_finish":
        steps.pop()
    if fault == "missing_schema":
        del result["structured_output"]
    if fault == "tool":
        steps.insert(1, "tool")
    for index, kind in enumerate(steps, 1):
        stream.insert(index, {"event": "step_update", "step_update": {
            "conversation_id": "abc", "step_type": kind, "state": "DONE"}})
    _, calls, ledger, seen = backend(tmp_path, monkeypatch, stream=stream)
    if fault == "none":
        assert json.loads(send(calls).text) == result["structured_output"]
    else:
        with pytest.raises(ModelError):
            send(calls)
    assert ledger.totals() == (11000, 90)
    assert len(seen) == 3
