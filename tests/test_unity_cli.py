"""Unity CLI adapter acceptance, with no live Editor or network."""
import json
from pathlib import Path
import subprocess

import pytest
from unity_coder.core.verification import VerificationRequest


@pytest.fixture
def session(tmp_path, monkeypatch):
    from unity_coder.adapters.unity.cli import CLITransport
    root = tmp_path / "editor with spaces"
    (root / "ProjectSettings").mkdir(parents=True)
    (root / "ProjectSettings/ProjectVersion.txt").write_text("m_EditorVersion: 6000.7.0f1\n")
    state = {"project": str(root), "version": "6000.7.0f1", "protocol": 1,
             "ready": True, "active_ticket": "", "modes": ["compile", "tests"]}
    calls = []
    ticks = [0.0]

    def run(args, **kwargs):
        calls.append(args)
        assert kwargs["timeout"] > 0 and not kwargs.get("shell")
        assert args[args.index("--project-path")+1] == str(root)
        assert "--result-only" in args and "--non-interactive" in args
        if "capabilities" in args:
            data = state
        elif "refresh" in args:
            data = {"compiling": False}
        else:
            assert "verify" in args
            ticket = args[args.index("--ticket")+1]
            path = root / ".agent/verification" / ticket
            envelope = json.loads((path / "request.json").read_bytes())
            if state.get("lost"):
                raise subprocess.TimeoutExpired(args, 1)
            proof = dict(envelope, status="completed")
            if envelope["mode"] == "compile":
                proof.update(passed=True, violations=[])
            else:
                proof.update(discovered=["Case"], executed=["Case"], passed=[], failed=["Case"],
                             skipped=[], inconclusive=[], failure_details=[dict(test="Case",
                             message="mismatch", state="Failed", site="Test")])
            if state.get("stale"):
                proof["request"]["candidate_revision"] = "different"
            (path / "result.json").write_text(json.dumps(proof))
            data = {"ticket": ticket}
        return subprocess.CompletedProcess(args, 0, json.dumps(data).encode(), b"")

    monkeypatch.setattr(subprocess, "run", run)
    def wait(seconds):
        ticks[0] += seconds
    worker = CLITransport(root, executable="unity", timeout=3, clock=lambda: ticks[0], pause=wait)
    request = VerificationRequest("req", "run", 1, "c", "candidate", "p", "profile", "env", ("Case",), True)
    return worker, request, state, calls


def test_cli_refresh_and_separate_callback_gates(session):
    worker, req, _, calls = session
    worker.refresh()
    assert any("asset" in args and "refresh" in args for args in calls)
    assert worker.compile(req).compilation.passed
    result = worker.run_tests(req).tests
    assert result.failed == ("Case",) and result.failure_kind == "assertion"
    assert worker.compile(req).compilation.passed
    assert len([a for a in calls if "verify" in a]) == 2


@pytest.mark.parametrize("key,value", [("project","wrong"), ("version","6000.6.0f1"),
                                       ("protocol",2), ("ready",False), ("active_ticket","other"),
                                       ("modes",["compile"])])
def test_invalid_cli_target_never_submits(session, key, value):
    worker, req, state, calls = session
    state[key] = value
    assert worker.compile(req).compilation.operational_error
    assert not any("verify" in args for args in calls)


def test_cli_lost_ack_is_never_resubmitted(session):
    worker, req, state, calls = session
    state["lost"] = True
    for _ in range(2):
        assert worker.compile(req).compilation.operational_error
    assert len([a for a in calls if "verify" in a]) == 1


def test_cli_stale_candidate_blocks(session):
    worker, req, state, _ = session
    state["stale"] = True
    assert worker.run_tests(req).tests.operational_error


def test_cli_editor_unavailable(session, monkeypatch):
    def disconnected(args, **kwargs):
        return subprocess.CompletedProcess(args, 6, b'{"errors":[{"code":"EDITOR_NOT_RUNNING"}]}', b'')
    worker, req, _, _ = session
    monkeypatch.setattr(subprocess, "run", disconnected)
    assert "EDITOR_NOT_RUNNING" in worker.compile(req).compilation.operational_error


def test_active_demos_do_not_require_a_bridge():
    for file in Path("examples/isolated_demo").glob("*.py"):
        contents = file.read_text(encoding="utf-8")
        assert not any(s in contents for s in ("BridgeTransport", "local_http", "UNITY_BRIDGE_PORT"))
