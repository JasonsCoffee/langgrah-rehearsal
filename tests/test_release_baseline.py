"""M11 release baseline acceptance against disposable repositories only."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

import pytest

TOOL = Path(__file__).resolve().parents[1] / "scripts/release_baseline.py"
AUDIT = "docs/post-m10-readiness-audit.md"
REPORT = "openspec/changes/archive/study/verification.md"
M10 = "codex/rehearse-end-to-end-production"
HANDOFF = "codex/post-m10-readiness"


def digest(data):
    return sha256(data).hexdigest()


def git(repo, *args):
    return subprocess.check_output(["git", "--no-optional-locks", "-C", repo, *args])


def write(path, text):
    path.parent.mkdir(exist_ok=True, parents=True)
    path.write_bytes(text.encode())


def state(repo):
    return tuple(git(repo, *args) for args in [
        ("rev-parse", "HEAD"), ("show-ref",), ("ls-files", "-s", "-z"),
        ("status", "--porcelain", "-uall"), ("diff",), ("diff", "--cached")])


class Study:
    def __init__(self, root, extra=""):
        self.repo = repo = root / "repo"
        self.peer = root / "peer"
        self.out = root / "manifest.json"
        self.policy = root / "policy.json"
        repo.mkdir()
        git(repo, "init", "-b", "main")
        for key, val in [("user.name", "Synthetic"), ("user.email", "test@example.invalid"),
                         ("core.autocrlf", "false")]:
            git(repo, "config", key, val)
        files = ["src/a.py", "uv.lock", "pnpm-lock.yaml", "pyproject.toml"]
        for file in files + ["package.json", ".python-version"]:
            write(repo/file, "fixture")
        git(repo, "add", ".")
        git(repo, "commit", "-m", "reference")
        parent = git(repo, "rev-parse", "HEAD").decode().strip()
        git(repo, "branch", "stable")
        git(repo, "switch", "-q", "-c", M10)
        mapping = {name: digest(b"fixture") for name in files}

        def measured(commit):
            return digest(json.dumps([commit+"\n", mapping], sort_keys=True).encode())

        write(repo/REPORT, measured(parent)+" "+digest(b"approval"))
        git(repo, "add", ".")
        git(repo, "commit", "-m", "study")
        study = git(repo, "rev-parse", "HEAD").decode().strip()
        git(repo, "switch", "-q", "-c", HANDOFF)
        write(repo/AUDIT, measured(parent)+" "+measured(study))
        if extra:
            write(repo/extra, "PRIVATE_SENTINEL")
        git(repo, "add", ".")
        git(repo, "commit", "-m", "audit")
        tip = git(repo, "rev-parse", "HEAD").decode().strip()
        origin = root / "remote.git"
        git(repo, "clone", "-q", "--bare", ".", str(origin))
        git(origin, "symbolic-ref", "HEAD", "refs/heads/stable")
        git(repo, "remote", "add", "origin", str(origin))
        git(repo, "worktree", "add", "-q", "--detach", str(self.peer), parent)
        write(self.peer/"src/a.py", "staged")
        git(self.peer, "add", ".")
        write(self.peer/"src/a.py", "unstaged")
        write(self.peer/"mine", "PRIVATE_SENTINEL")
        self.config = dict(origin=str(origin), default="stable",
                           tips={"main": parent, "stable": parent, M10: study, HANDOFF: tip},
                           parent=parent, reference=parent, report=REPORT,
                           assessment=digest(b"approval"), measured=measured(parent),
                           committed=measured(study), count=len(files),
                           inventory=digest(git(repo, "ls-tree", "-rz", tip)),
                           owners={p.resolve().as_posix(): ["operator", "preserve"]
                                   for p in (repo, self.peer)})
        self.save()

    def save(self):
        write(self.policy, json.dumps(self.config))

    def run(self, pin=None, ok=True):
        cmd = [sys.executable, "-B", str(TOOL), "capture" if pin is None else "check",
               "--repo", str(self.repo), "--policy", str(self.policy), "--out", str(self.out)]
        if pin is not None:
            cmd.extend(["--pin", pin])
        from uuid import uuid4
        journal = self.policy.with_name(f"probe-{uuid4().hex}.jsonl")
        cmd.extend(["--diagnostics", str(journal)])
        result = subprocess.run(cmd, capture_output=True, timeout=120)
        assert result.returncode == (0 if ok else 2), result
        assert not result.stderr
        assert b"PRIVATE_SENTINEL" not in result.stdout
        info = json.loads(result.stdout)
        assert info["state"] == ("eligible" if ok else "blocked")
        assert str(self.repo) not in json.dumps(info, ensure_ascii=False).replace("\\\\", "\\")
        if ok:
            assert info["pin"] == digest(self.out.read_bytes())
            return info["pin"]
        assert info["reason"]


@pytest.fixture
def study(tmp_path):
    return Study(tmp_path)


def test_refs_custody_round_trip(study):
    s = study
    before = state(s.repo), state(s.peer)
    pin = s.run()
    s.run(pin)
    assert before == (state(s.repo), state(s.peer))
    raw = s.out.read_bytes()
    assert b"PRIVATE_SENTINEL" not in raw
    data = json.loads(raw)
    assert data["refs"]["default"] == "stable"
    assert data["refs"]["tips"] == s.config["tips"]
    assert data["refs"]["deltas"]["main"]["commits"]
    assert len(data["worktrees"]) == 2
    peer = next(w for w in data["worktrees"] if w["branch"] is None)
    assert all(digest(x) in json.dumps(peer) for x in (b"unstaged", b"PRIVATE_SENTINEL"))
    assert peer["index"]
    assert (s.peer/"mine").read_bytes() == b"PRIVATE_SENTINEL"
    s.run(ok=False)
    assert s.out.read_bytes() == raw


def test_refs_stale_missing_and_divergent(study):
    s = study
    pin = s.run()
    remote = Path(s.config["origin"])
    git(remote, "symbolic-ref", "HEAD", "refs/heads/main")
    s.run(pin, False)
    git(remote, "symbolic-ref", "HEAD", "refs/heads/stable")
    git(remote, "branch", "-D", "main")
    s.run(pin, False)
    git(s.repo, "commit", "--allow-empty", "-m", "unapproved")
    other = git(s.repo, "rev-parse", "HEAD").decode().strip()
    git(s.repo, "push", "origin", "HEAD:refs/heads/main")
    s.config["tips"]["main"] = other
    s.save()
    s.out = s.out.with_name("second")
    s.run(ok=False)


def test_custody_missing_and_drift(study):
    s = study
    pin = s.run()
    write(s.peer/"mine", "changed")
    s.run(pin, False)
    s.out = s.out.with_name("next")
    key = s.peer.resolve().as_posix()
    for value in (["", "preserve"], ["owner", ""], None):
        if value is None:
            del s.config["owners"][key]
        else:
            s.config["owners"][key] = value
        s.save()
        s.run(ok=False)
        assert not s.out.exists()


def test_custody_redirect_and_partial(study):
    s = study
    s.out = s.peer/"forbidden"
    s.run(ok=False)
    assert not s.out.exists()
    s.out = s.policy.with_name("partial")
    write(s.out, "{")
    s.run(digest(b"{"), False)
    assert s.out.read_bytes() == b"{"


def test_custody_change_during_collection(study, monkeypatch):
    import importlib.util
    spec = importlib.util.spec_from_file_location("baseline", TOOL)
    tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(tool)
    observe = tool.custody

    def drift(*args, **kwargs):
        result = observe(*args, **kwargs)
        write(study.peer/"mine", "concurrent")
        return result

    monkeypatch.setattr(tool, "custody", drift)
    assert tool.main(["capture", "--repo", str(study.repo), "--policy", str(study.policy),
                      "--out", str(study.out)]) == 2
    assert not study.out.exists()
