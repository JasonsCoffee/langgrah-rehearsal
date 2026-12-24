from hashlib import sha256
import json
from pathlib import Path

import pytest

from test_production_retention import host


def accepted(tmp_path):
    root = tmp_path/"source"
    root.mkdir()
    (root/"frame").write_bytes(b"proof")
    (root/"app").write_bytes(b"player")
    store = host(root)
    store.register("base", {"frame":"evidence"}, "capture")
    store.register("ready", {"app":"build"}, "integration", refs=("base",))
    store.decision("ready", "owner", True)
    return store, root, tmp_path/"vault"


def test_recovery_without_source(tmp_path, monkeypatch):
    from unity_coder.production_retention import restore
    store, root, vault = accepted(tmp_path)
    pin = store.preserve("ready", vault)
    assert store.preserve("ready", vault) == pin
    root.rename(tmp_path/"offline")
    read = Path.read_bytes
    def guarded(p):
        assert not p.is_relative_to(root)
        return read(p)
    monkeypatch.setattr(Path, "read_bytes", guarded)
    dest = tmp_path/"new"
    record = restore(vault, pin, dest, lambda *_: True)
    assert (dest/"frame").read_bytes() == b"proof"
    assert (dest/"app").read_bytes() == b"player"
    assert "owner" in json.dumps(record)
    with pytest.raises(ValueError):
        restore(vault, pin, dest, lambda *_: True)


def test_retention_interrupted_then_retry(tmp_path, monkeypatch):
    store, root, vault = accepted(tmp_path)
    read = Path.read_bytes
    with monkeypatch.context() as scoped:
        def fail(p):
            if p == root/"frame":
                raise InterruptedError
            return read(p)
        scoped.setattr(Path, "read_bytes", fail)
        with pytest.raises((InterruptedError, ValueError)):
            store.preserve("ready", vault)
    assert not list(vault.glob("packages/*.json"))
    (root/"frame").write_bytes(b"bad")
    with pytest.raises(ValueError):
        store.preserve("ready", vault)
    (root/"frame").write_bytes(b"proof")
    assert host(root).preserve("ready", vault)
    assert len(list(vault.glob("packages/*.json"))) == 1


@pytest.mark.parametrize("fault", ["object","version","escape","denied","pin"])
def test_retention_refuse_bad_restore(tmp_path, fault):
    from unity_coder.production_retention import restore
    store, root, vault = accepted(tmp_path)
    pin = store.preserve("ready", vault)
    record = json.loads((vault/"packages"/(pin+".json")).read_bytes())
    if fault == "object":
        (vault/"objects"/sha256(b"proof").hexdigest()).write_bytes(b"changed")
    if fault in ("version", "escape"):
        if fault == "version":
            record["schema"] = 999
        else:
            record["files"]["../unsafe"] = record["files"].pop("frame")
        data = json.dumps(record).encode()
        pin = sha256(data).hexdigest()
        (vault/"packages"/(pin+".json")).write_bytes(data)
    if fault == "pin":
        pin = "../escape"
    dest = tmp_path/"copy"
    with pytest.raises(ValueError):
        restore(vault, pin, dest, lambda *_: fault != "denied")
    assert not dest.exists() and not (tmp_path/"unsafe").exists()


def test_retention_bad_authority_and_overlap(tmp_path):
    store, root, vault = accepted(tmp_path)
    with pytest.raises(ValueError):
        host(root, lambda *_: False).preserve("ready", vault)
    with pytest.raises(ValueError):
        store.preserve("ready", root/"other")
    with pytest.raises(ValueError):
        store.preserve("base", vault)
