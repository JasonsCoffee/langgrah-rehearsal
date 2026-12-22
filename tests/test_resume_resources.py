from pathlib import Path
import pytest
from test_contracts import bundle
from test_workspaces import workspace, git


def test_restore_private_copy(workspace):
    manager, repo, base, _ = workspace
    w = manager.create_integration(1, base)
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    saved = w.path.with_name("saved")
    w.path.rename(saved)
    with pytest.raises(ValueError):
        manager.recover_integration(base, base, tree, clean=False)
    with pytest.raises(ValueError):
        manager.recover_integration(base, base, "0"*40, clean=True)
    replacement = manager.recover_integration(base, base, tree, clean=True)
    assert replacement.path != w.path and replacement.path.is_relative_to(manager.workspace_root)
    assert manager.recover_integration(base, base, tree, clean=True) == replacement
    assert git(replacement.path, "rev-parse", "HEAD^{tree}") == tree
    assert saved.exists() and git(repo, "branch", "--show-current") == "fixture/base"


@pytest.mark.parametrize("conflict", ["untracked", "branch", "escape", "repository"])
def test_foreign_work_stays_intact(workspace, conflict):
    manager, repo, base, _ = workspace
    w = manager.create_integration(1, base)
    tree = git(repo, "rev-parse", "HEAD^{tree}")
    if conflict == "untracked":
        (w.path / "mine").write_text("keep")
    if conflict == "branch":
        git(w.path, "switch", "--detach", base)
    if conflict == "repository":
        w.path.rename(w.path.with_name("original"))
        w.path.mkdir()
        git(w.path, "init", "-b", w.branch)
    before = git(w.path, "status", "--porcelain")
    with pytest.raises((ValueError, RuntimeError)):
        manager.recover_integration(base, "../other" if conflict == "escape" else base, tree, clean=True)
    assert git(w.path, "status", "--porcelain") == before
    if conflict == "untracked":
        assert (w.path/"mine").read_text() == "keep"


def test_verifier_resource_queue():
    from unity_coder.core.resume import Resources
    for memory, disk, session in [(1,9,"idle"), (9,1,"idle"), (9,9,"foreign"),
                                  (9,9,"crashed"), (9,9,"busy")]:
        state = Resources(memory, disk, 5, 4, session)
        assert not state.ready()
    assert Resources(9,9,5,4,"idle").ready()
