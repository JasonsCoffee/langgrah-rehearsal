"""Offline contract publication and authenticated reconstruction."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os

import pytest

from production_fixture import compiler, make, approve, Rules

NAME = "specs/001-demo/contract.v1.json"


def store(root, allow=True, checkpoint=lambda _: None):
    from unity_coder.core import contract_compiler as cc
    assert hasattr(cc, "Snapshots"), "No immutable publication store"
    return cc.Snapshots(root, "demo", "001-demo", "line", lambda *_: allow, checkpoint)


def sample(path, change=False):
    host, grants = compiler(path)
    if change:
        (path/"presentation.json").write_bytes(b'{"id":"alternate"}')
    bundle = make(host)
    approve(bundle, grants)
    return host, bundle


def test_publication_restart_and_conflict(tmp_path):
    def stop(stage):
        if stage == "before_commit":
            raise InterruptedError

    host, b = sample(tmp_path/"first")
    path = tmp_path/"private"
    host.snapshots = store(path, checkpoint=stop)
    with pytest.raises(InterruptedError):
        host.publish(b)
    with pytest.raises(ValueError):
        host.admit(b)
    host.snapshots = store(path)
    c = host.publish(b)
    assert host.publish(b) == c
    assert (host.root/NAME).read_bytes() == b.raw
    other, alt = sample(tmp_path/"other", True)
    other.snapshots = store(path)
    with pytest.raises(ValueError):
        other.publish(alt)
    assert not (other.root/NAME).exists()
    assert host.admit(b) == c


def test_competing_writers(tmp_path):
    pairs = [sample(tmp_path/str(i), bool(i)) for i in range(2)]

    def publish(pair):
        host, bundle = pair
        host.snapshots = store(tmp_path/"protected")
        try:
            return host.publish(bundle).sha256
        except ValueError:
            return None

    with ThreadPoolExecutor(2) as pool:
        assert sum(bool(x) for x in pool.map(publish, pairs)) == 1


@pytest.mark.parametrize("fault", ["foreign", "changed", "alias", "escape", "link", "denied"])
def test_import_rejects_invalid_source(tmp_path, fault):
    host, b = sample(tmp_path/"one")
    host.publish(b)
    data = json.loads(b.raw)
    path = host.root/"presentation.json"
    if fault == "changed":
        path.write_bytes(b"changed")
    if fault in ("alias", "escape"):
        data["presentation_ref"]["path"] = ("./presentation.json" if fault == "alias"
                                             else "../one/presentation.json")
        (host.root/NAME).write_text(json.dumps(data))
    if fault == "link":
        twin = tmp_path/"twin"
        path.rename(twin)
        os.link(twin, path)
    tip = sha256((host.root/NAME).read_bytes()).hexdigest()
    s = store(tmp_path/"private", allow=fault != "denied")
    with pytest.raises(ValueError):
        s.recover([host.root], NAME, "0"*64 if fault == "foreign" else tip, Rules())
    with pytest.raises(ValueError):
        s.resolve(NAME, tip, Rules())

