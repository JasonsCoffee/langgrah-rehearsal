"""Offline acceptance tests for the private source preservation tool."""
import importlib
import subprocess
from pathlib import Path

import pytest


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args])


@pytest.fixture
def tool(monkeypatch):
    monkeypatch.syspath_prepend(str(Path(__file__).parents[1] / "scripts"))
    return importlib.import_module("framework_baseline")


@pytest.fixture
def repo(tmp_path):
    root = tmp_path / "source"
    root.mkdir()
    git(root, "init", "-q", "-b", "main")
    git(root, "config", "user.name", "Fixture")
    git(root, "config", "user.email", "fixture@example.invalid")
    git(root, "config", "core.autocrlf", "false")
    for name in ("mixed", "gone", "removed", "empty"):
        (root / name).write_bytes(b"original")
    git(root, "add", ".")
    git(root, "commit", "-qm", "base")
    return root


def snapshot(repo):
    return (
        git(repo, "rev-parse", "HEAD"),
        git(repo, "ls-files", "-s", "-z"),
        git(repo, "--no-optional-locks", "status", "--porcelain", "-z", "-uall"),
        {p.name: p.read_bytes() for p in repo.iterdir() if p.is_file()},
    )


def test_restore_layers_and_clean_reference(tool, repo, tmp_path):
    (repo / "mixed").write_bytes(b"staged\x00")
    git(repo, "add", "mixed")
    git(repo, "rm", "-q", "removed")
    (repo / "mixed").write_bytes(b"work\x00")
    (repo / "gone").unlink()
    (repo / "empty").write_bytes(b"")
    (repo / "new file").write_bytes(bytes(range(256)))
    before = snapshot(repo)
    store = tmp_path / "private"
    owners = dict.fromkeys(before[-1].keys() | {"gone", "removed"}, "framework")
    digest = tool.capture(repo, store, owners)
    copy = tmp_path / "copy"
    tool.restore(store, copy, digest)
    assert snapshot(copy) == before == snapshot(repo)
    tool.check(repo, store, digest)
    for name in ("one", "two"):
        fresh = tmp_path / name
        tool.restore(store, fresh, digest, clean=True)
        assert not snapshot(fresh)[2]
        assert (fresh / "mixed").read_bytes() == b"original"
        tool.check(fresh, store, digest, clean=True)
    with pytest.raises(ValueError):
        tool.restore(store, repo, digest)
    assert snapshot(repo) == before


@pytest.mark.parametrize("extra", ["private/receipt.json", "Assets/target.png"])
def test_block_contamination_and_drift(tool, repo, tmp_path, extra):
    store = tmp_path / "private"
    digest = tool.capture(repo, store, {})
    path = repo / extra
    path.parent.mkdir()
    path.write_bytes(b"unexpected")
    for clean in (True, False):
        with pytest.raises(ValueError):
            tool.check(repo, store, digest, clean=clean)
    assert path.read_bytes() == b"unexpected"


def test_missing_owner_and_tamper(tool, repo, tmp_path):
    (repo / "new").write_bytes(b"private bytes")
    before = snapshot(repo)
    with pytest.raises(ValueError):
        tool.capture(repo, tmp_path / "unknown", {})
    store = tmp_path / "good"
    digest = tool.capture(repo, store, {"new": "user"})
    with pytest.raises(ValueError):
        tool.restore(store, tmp_path / "wrong", "0" * 64)
    for path in store.rglob("*"):
        if path.is_file() and path.read_bytes() == b"private bytes":
            path.write_bytes(b"corrupt")
    with pytest.raises(ValueError):
        tool.restore(store, tmp_path / "bad", digest)
    assert snapshot(repo) == before


def test_reject_nested_capture_and_link(tool, repo, tmp_path):
    with pytest.raises(ValueError):
        tool.capture(repo, repo / "private", {})
    assert not (repo / "private").exists()
    with pytest.raises(ValueError):
        tool.safe_path(repo, "../escape")
    # A staged symbolic link must be rejected even on a host without symlink privileges.
    oid = git(repo, "rev-parse", "HEAD:mixed").strip().decode()
    git(repo, "update-index", "--add", "--cacheinfo", f"120000,{oid},link")
    with pytest.raises(ValueError):
        tool.capture(repo, tmp_path / "unsafe", {"link": "user"})


def test_duplicate_patch_and_unique_commit(tool, repo):
    git(repo, "branch", "other")
    (repo / "mixed").write_bytes(b"same patch")
    git(repo, "commit", "-qam", "reference")
    git(repo, "switch", "-q", "other")
    (repo / "mixed").write_bytes(b"same patch")
    git(repo, "commit", "-qam", "equivalent")
    duplicate = git(repo, "rev-parse", "HEAD").decode().strip()
    (repo / "mixed").write_bytes(b"unique patch")
    git(repo, "commit", "-qam", "pending")
    unique = git(repo, "rev-parse", "HEAD").decode().strip()
    assert tool.classify(repo, "main", "other") == {
        duplicate: "already included", unique: "deferred",
    }
