from dataclasses import replace
from hashlib import sha256
import pytest
from test_creative_tools import operation


def test_routes():
    from unity_coder.adapters.unity.creative_tools import route
    assert route(True, True, True) == "cli"
    assert route(False, True, False) == "extension"
    assert route(False, False, True) == "interactive"
    assert route(False, False, False) == "blocked"


def test_capture_identity():
    from unity_coder.core.creative_tools import Receipt, verify
    data = b"image"
    for mode in ("offline", "batch", "live", "player"):
        op = replace(operation(), mode=mode)
        receipt = Receipt(op, "v1", sha256(data).hexdigest(), "ok", "private", 1)
        assert verify(op, receipt, data)
        for field in ("project", "candidate", "session", "environment", "mode", "inputs", "outputs"):
            assert not verify(replace(op, **{field:"different"}), receipt, data)
        assert not verify(op, receipt, b"changed")
        assert not verify(op, replace(receipt, version=""), data)
        assert not verify(op, replace(receipt, usage=2), data)

def test_same_revision_foreign_session():
    from unity_coder.core.tool_sessions import Session
    from unity_coder.adapters.unity import cli
    from importlib.util import find_spec
    expected = Session("framework", "fixture", "primary", "p1", "rev")
    foreign = replace(expected, identity="secondary", process="p2")
    assert foreign.problem("rev") is None
    if find_spec(cli.__package__ + ".creative_tools"):
        from unity_coder.adapters.unity.creative_tools import matches
    else:
        # Existing scheduling check alone cannot establish capture origin.
        def matches(wanted, actual):
            return actual.problem(wanted.revision) is None
    assert matches(expected, expected)
    assert not matches(expected, foreign)
