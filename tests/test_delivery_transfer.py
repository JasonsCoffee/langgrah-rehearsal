"""Local ref publication under an exact mandate, including process death."""
import subprocess
import sys
from pathlib import Path
import json
import os
import pytest

from test_delivery_archive import archive
from test_delivery_verify import (call, case, project, local, bundle, workspace,
                                  needs_cli, git, SimpleNamespace, Rules, CHANGE)
from unity_coder.core.authority import Grant, Authority

pytestmark = needs_cli
REF = "refs/heads/feature/queue"


def setup_offer(c):
    receipt = archive(c)
    base = git(c.repo, "rev-parse", "HEAD")
    git(c.repo, "branch", "feature/queue", base)
    target = dict(pin=receipt["pin"], repository=c.repo, ref=REF, base=base)
    offer = call(c, "offer", **target)
    return target, offer


def authority(config, offer):
    grant = Grant("one", "run1", offer["completion"], "owner", "architect", "engine",
                  "delivery", "transfer", offer["operation"], offer["destination"],
                  4102444800, 1, ())
    return Authority(config["state"], "run1", offer["completion"], [grant],
                     identify=lambda *_:"architect", authenticate=lambda _:"owner")


def test_authority_and_protected_work(case, monkeypatch):
    c = case
    target, offer = setup_offer(c)
    before = git(c.repo, "show-ref")
    for action in ("transfer", "merge", "push", "release", "cleanup"):
        with pytest.raises(ValueError):
            call(c, action, **target)
    auth = authority(c.config, offer)
    auth.initialize()
    c.config["authority"] = auth
    for ref in ("refs/heads/main", "refs/heads/feature/Queue", "refs/heads/feature/other"):
        with pytest.raises(ValueError):
            call(c, "transfer", **dict(target, ref=ref))
    original = Path.is_symlink
    with monkeypatch.context() as m:
        m.setattr(Path, "is_symlink", lambda path: path == c.repo or original(path))
        with pytest.raises(ValueError):
            call(c, "transfer", **target)
    edit = c.repo/"user.txt"
    edit.write_bytes(b"protected")
    git(c.repo, "add", "user.txt")
    index = git(c.repo, "ls-files", "-s")
    with pytest.raises(ValueError):
        call(c, "transfer", **target)
    assert edit.read_bytes() == b"protected" and git(c.repo, "ls-files", "-s") == index
    assert git(c.repo, "show-ref") == before


def restart(payload):
    config, target, offer = json.loads(Path(payload).read_bytes())
    for key in ("state", "candidate", "runtime", "root"):
        config[key] = Path(config[key])
    target["repository"] = Path(target["repository"])
    config.update(rules=Rules(), permit=lambda a,p:a=="inspect", checkpoint=lambda _:None)
    config["authority"] = authority(config, offer)
    print(json.dumps(call(SimpleNamespace(config=config), "transfer", **target)))


def test_restart_delivery(case, tmp_path):
    c = case
    target, offer = setup_offer(c)
    auth = authority(c.config, offer)
    auth.initialize()
    payload = tmp_path/"reopen.json"
    clean = {k:v for k,v in c.config.items() if k not in ("rules","permit","checkpoint")}
    payload.write_text(json.dumps([clean,target,offer], default=str), encoding="utf8")
    c.config["authority"] = auth
    class Crash(Exception):
        pass
    def cut(stage):
        if stage in ("before_transfer", "after_transfer"):
            raise Crash(stage)
    c.config["checkpoint"] = cut
    with pytest.raises(Crash, match="before_transfer"):
        call(c, "transfer", **target)
    assert git(c.repo, "rev-parse", REF) == target["base"]
    git(c.repo, "update-ref", REF, c.head, target["base"])
    with pytest.raises(ValueError):
        call(c, "transfer", **target)
    git(c.repo, "update-ref", REF, target["base"], c.head)
    c.config["checkpoint"] = lambda stage: cut(stage) if stage=="after_transfer" else None
    with pytest.raises(Crash, match="after_transfer"):
        call(c, "transfer", **target)
    assert git(c.repo, "rev-parse", REF) == c.head
    assert git(c.repo, "rev-parse", "HEAD") == target["base"]
    assert not (c.run/"delivery/transfer.json").exists()
    argv = [sys.executable, str(Path(__file__).resolve()), str(payload)]
    children = [subprocess.Popen(argv, stdout=subprocess.PIPE, stderr=subprocess.PIPE) for _ in range(2)]
    results = []
    for child in children:
        out, err = child.communicate(timeout=90)
        assert child.returncode == 0, err
        results.append(json.loads(out))
    assert results[0] == results[1] == json.loads(subprocess.check_output(argv, timeout=90))
    assert results[0]["completion"] == c.head and results[0]["operation"] == offer["operation"]
    assert json.loads((c.run/"delivery/transfer.json").read_bytes()) == results[0]
    assert git(c.repo, "rev-parse", offer["witness"]) == c.head
    assert not git(c.repo, "status", "--porcelain")
    assert len(c.judge.prompts) == 1


if __name__ == "__main__":
    restart(sys.argv[1])
