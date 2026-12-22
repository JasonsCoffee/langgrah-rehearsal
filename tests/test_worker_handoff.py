import subprocess
import sys
from dataclasses import replace
import pytest


def test_restore_question_in_fresh_process(tmp_path):
    from unity_coder.core.worker_handoff import Assignment, Exchange, Handoff
    grant = [True]
    gate = lambda request: grant[0] and request.destination == "offline"
    a = Assignment("project", "run", 1, "a"*64, "U", "coder", "base", "offline",
                   ("api@1",), ("no writes",), ("compile",), ("approved@1",))
    h = Handoff(tmp_path, gate)
    h.start(a)
    q = Exchange("q", "question", "coder", "architect", "api@1", "required?", "grant")
    h.record(a, q)
    h.record(a, q)
    child = """
from pathlib import Path
import sys
from unity_coder.core.worker_handoff import Exchange, Handoff
h = Handoff(Path(sys.argv[1]), lambda req: True)
a, events = h.restore("project", "run", "U", "coder", "offline", "base", 1, "a"*64)
assert len(events)==1 and events[0].text=="required?" and events[0].status=="open"
h.record(a, Exchange("r", "response", "architect", "coder", "api@1", "yes", "grant", "q", "resolved"))
"""
    subprocess.run([sys.executable, "-c", child, str(tmp_path)], check=True)
    lookup = ("project", "run", "U", "coder", "offline", "base", 1, "a"*64)
    restored, events = h.restore(*lookup)
    assert restored == a and len(events) == 2 and events[1].text == "yes"
    h.record(a, events[1])
    for bad in (replace(q, text="different"), replace(q, id="x", kind="draft"),
                replace(q, id="x", recipient="judge"), replace(q, id="x", pin="api@2"),
                replace(events[1], id="another")):
        with pytest.raises(ValueError):
            h.record(a, bad)
    with pytest.raises(ValueError):
        h.restore(*lookup[:3], "judge", *lookup[4:])
    grant.clear()
    grant.append(False)
    with pytest.raises(ValueError):
        h.restore(*lookup)
    with pytest.raises(ValueError):
        h.record(a, q)
