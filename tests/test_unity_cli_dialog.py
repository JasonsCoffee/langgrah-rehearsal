"""A blocked startup must not be mistaken for a request to relaunch Unity."""
import json
import subprocess

import pytest

from unity_coder.adapters.unity.cli import CLITransport


@pytest.mark.parametrize("same", [True, False])
def test_administrator_dialog_is_scoped_to_project(tmp_path, monkeypatch, same):
    calls = []

    def run(args, **kwargs):
        calls.append(args)
        if "status" in args:
            target = tmp_path if same else tmp_path / "other"
            payload = {"data": {"instances": [{"projectPath": str(target),
                       "blockedBy": {"reason": "dialog", "dialogs": [
                           {"title": "Administrator Privileges Detected"}]}}]}}
        else:
            payload = {"errors": [{"code": "EDITOR_NOT_RUNNING"}]}
        return subprocess.CompletedProcess(args, 6, json.dumps(payload).encode(), b"")

    monkeypatch.setattr(subprocess, "run", run)
    with pytest.raises(OSError, match="Administrator Privileges Detected" if same else "EDITOR_NOT_RUNNING"):
        CLITransport(tmp_path).preflight()
    assert len(calls) == 2 and all("open" not in args for args in calls)
