"""Production integration and restart checks, independent of creative tools."""
from hashlib import sha256
import json

import pytest

from test_calibration_evidence import candidate, observations, runner, snapshot, study
from unity_coder.adapters.unity import UnityAdapter


def host(root, allow=lambda *_: True, used=lambda _: False, run="run"):
    from unity_coder.production_retention import Store
    return Store(root, "project", run, UnityAdapter(), allow, used, actor="operator")


def test_normal_publication_registers_handoff(observations):
    runner.audit(observations, fresh=True)
    book = runner.successor(observations) / "handoff.json"
    assert book.is_file()
    catalog = observations / ".retention/catalog.json"
    assert catalog.is_file(), "production wrote a handoff without registering it"
    raw = catalog.read_bytes()
    assert sha256(book.read_bytes()).hexdigest().encode() in raw
    assert b"wave4.png" in raw and b"operational" in raw


def test_catalog_tiers_restart_and_idempotence(tmp_path):
    store = host(tmp_path)
    for name in ("art", "old", "new", "reservation", "ledger"):
        (tmp_path/name).write_bytes(name.encode())
    store.register("common", {"art": "source"}, "import")
    store.register("previous", {"old": "candidate"}, "producer", refs=("common",))
    store.register("current", {"new": "candidate", "reservation": "reservation",
                               "ledger": "ledger"}, "producer", refs=("common",))
    store.decision("previous", "review1", False)
    store.decision("current", "review2", True)
    rows = host(tmp_path).preview()["items"]
    assert {i["path"]: i["tier"] for i in rows} == dict(
        old="historical", new="permanent", art="permanent",
        reservation="operational", ledger="permanent")
    before = snapshot(tmp_path)
    store.register("common", {"art": "source"}, "import")
    store.decision("current", "review2", True)
    assert snapshot(tmp_path) == before
    with pytest.raises(ValueError):
        store.decision("previous", "review2", True)
    with pytest.raises(ValueError):
        host(tmp_path, lambda *_: False).decision("previous", "other", True)


def test_catalog_protect_unknown_and_live_reference(tmp_path):
    (tmp_path/"unowned").write_bytes(b"unknown")
    store = host(tmp_path)
    store.register("external", {"unowned": "scratch"}, "import")
    store.scratch("cache", "cached", b"png")
    host(tmp_path, run="later").register("consumer", {"unowned": "candidate"},
                                         "other", refs=("cache",))
    report = store.preview()
    assert report["eligible"] == 0
    assert all(row["reason"] for row in report["items"])
    assert report["logical"] == 17 and report["physical"] == 10
    assert report["shared"] == 7


def test_catalog_denies_unknown_revision_and_case_alias(tmp_path):
    (tmp_path/"art").write_bytes(b"x")
    store = host(tmp_path)
    with pytest.raises(ValueError):
        store.register("r", {"art":"candidate"}, "unit", refs=("missing",))
    with pytest.raises(ValueError):
        store.register("r", {"art":"source", "ART":"source"}, "unit")
    with pytest.raises(ValueError):
        store.register("r", {"../outside":"source"}, "unit")
