import json
import pytest
from test_contracts import bundle
from test_workspaces import workspace, git
from resume_worker import prepare, launch, CONTROL
from test_ledger_admission import ledger


def trace(root):
    doc = json.loads((root / ".agent/runs/run1/executor-v1.json").read_bytes())
    return [s["stage"] for s in doc["steps"]], sorted(p.name for p in root.glob("effect-*"))


@pytest.mark.parametrize("cut", ["planning", "reserved", "sent", "receipt", "git",
                                 "verification", "before-refactor", "review", "terminal"])
def test_restart(bundle, workspace, cut):
    root = prepare(bundle, workspace)
    launch(root, cut, expected=23)
    first = launch(root)
    previous = trace(root)
    second = launch(root)
    assert trace(root) == previous
    b = ledger(root, "run1")
    if cut in ("reserved", "sent"):
        assert first["state"] == second["state"] == "waiting"
        assert b.totals() == (20, 5)
        assert (root / "effect-send").exists() == (cut == "sent")
        assert not (root / "effect-git").exists()
    else:
        assert first["outcome"] == second["outcome"] == CONTROL["outcome"]
        assert previous[0] == CONTROL["stages"]
        assert previous[1] == sorted("effect-"+n for n in CONTROL["effects"]+["send","git","verifier"])
        assert list(b.totals()) == CONTROL["charges"]
        _, repo, base, _ = workspace
        assert git(repo, "rev-parse", "HEAD") == base
        assert git(repo, "rev-parse", "probe") == json.loads((root/"plan.json").read_bytes())[2]


def test_changed_verifier_evidence(bundle, workspace):
    root = prepare(bundle, workspace)
    launch(root, "verification", expected=23)
    (root / "verified.json").write_text("{}")
    assert launch(root)["state"] == "waiting"
    assert not (root / "effect-review").exists()
