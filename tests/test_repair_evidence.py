"""Maintainer-owned original evidence and private storage checks."""
import json
from pathlib import Path
import pytest
from test_unity_transport import bridge, publish
from unity_coder.core.evidence import Violation

ORIGINAL = json.loads(Path("tests/fixtures/repair_evidence/originals.json").read_bytes())


def test_coordinates_from_transport(bridge):
    fake, factory, request = bridge
    def send():
        publish(fake, request, mode="compile")
        for path in fake.root.glob(".agent/verification/*/result.json"):
            data = json.loads(path.read_bytes())
            path.write_text(json.dumps(dict(data, passed=False, violations=[ORIGINAL["diagnostic"]])))
    fake.on_wait = send
    error, = factory().compile(request).compilation.violations
    assert error.message == ORIGINAL["diagnostic"]["message"]
    assert (error.line, error.column) == (1, 4)
    legacy = Violation("E", "file", "", "bad")
    assert legacy.line is legacy.column is None
    for invalid in (0, -1, True, "1"):
        with pytest.raises(ValueError):
            Violation("E", "file", "", "bad", line=invalid)


def test_mixed_sources_and_tampering(tmp_path):
    from unity_coder.core.repair_evidence import Archive
    store = Archive(tmp_path, "private")
    refs = [store.put("rev", k, ORIGINAL[k], "launch then press A") for k in ("assertion","capture","motion")]
    assert store.resolve("rev", refs) == [ORIGINAL[k] for k in ("assertion","capture","motion")]
    with pytest.raises(ValueError):
        store.resolve("new", refs)
    assert store.resolve("rev", refs, allowed={"assertion"}, optional={"motion","capture"}) == [ORIGINAL["assertion"]]
    with pytest.raises(ValueError):
        store.resolve("rev", refs, allowed={"assertion"})
    assert "region=10" not in (tmp_path/"private/access.json").read_text()
    path = tmp_path / refs[0]["path"]
    for raw in (b"{}", b'{"version":999}', b"corrupt"):
        path.write_bytes(raw)
        with pytest.raises(ValueError):
            Archive(tmp_path,"private").resolve("rev", refs)
        assert path.read_bytes() == raw


def test_occurrence_history_and_identity():
    from unity_coder.core.repair_evidence import record
    history = []
    def issue(candidate, text):
        return record(history, run="r", contract="v", candidate=candidate, operation="verify",
                      gate="compile", requirement="R", classes={"A":"implementation","B":"contract"},
                      observed=text, expected="build", scope={"A":["a"], "B":["b"]},
                      evidence=["ref"], reproduce="build clean", recheck="recompile")
    first = issue("one","E1")
    assert issue("one","E1") == first and len(history)==1
    assert issue("one","E2")["id"] != first["id"]
    assert issue("two","E1")["id"] == first["id"] and len(history)==3
    assert history[0]["classes"]["B"] == "contract" and history[0]["candidate"]=="one"
