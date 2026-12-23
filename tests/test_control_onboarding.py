import json
import pytest

from control_fixture import (CHANGE, FIRST, SECOND, ask, bundle, cli_request, expansion,
                             inventory, local, project, rig, workspace)
from unity_coder import delegated_apply as api


@pytest.mark.parametrize("rig", ["spec-driven", "superpowers"], indirect=True)
def test_discover(rig):
    before = inventory(rig.root)
    response = ask(rig, "onboard")
    assert response["schema"] == rig.schema and response["ready"]
    assert response["tools"]["render"] == "missing"
    assert response["providers"]["coder"] == "ready"
    assert response["roots"]["protected"] and response["roots"]["game"] != response["roots"]["harness"]
    assert "do-not-disclose" not in json.dumps(response)
    assert str(rig.root.parent) not in json.dumps(response)
    assert inventory(rig.root) == before and not rig.effects


@pytest.mark.parametrize("failure", ["host", "route", "pin", "protected", "root"])
def test_preflight_no_fallback(rig, failure, monkeypatch):
    if failure == "host":
        def absent():
            raise api.ApplyBlocked("do-not-disclose")
        monkeypatch.setattr(api, "installed_host", absent)
    elif failure == "route":
        (rig.root / "AGENTS.md").write_text("unmanaged")
    elif failure == "pin":
        (rig.root / "openspec/changes" / CHANGE / "design.md").write_text("changed")
    elif failure == "protected":
        rig.output = rig.repo
    else:
        rig.root = rig.repo
    before = inventory(rig.repo)
    result = ask(rig, "start", operation="start-1")
    assert result["state"] == "blocked" and result["remedy"]
    assert "do-not-disclose" not in json.dumps(result)
    assert not rig.effects and not rig.workers.calls and inventory(rig.repo) == before
