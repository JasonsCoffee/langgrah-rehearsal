"""Recoverable direct accounting identities, including pre-correction evidence."""
from hashlib import sha256
import json
import shutil
import subprocess
import sys

import pytest

from test_ai_models import config, response
from test_ledger_admission import enroll, ledger
from unity_coder.core.ai_models import ModelClient, load_ai_config
from unity_coder.core.execution_ledger import PATH
from unity_coder.core.model_calls import ModelCalls

FINAL = "final-review-v1-step6-final_verify"


def stored(b, operation):
    return json.loads((b.root / b.path).read_bytes())["calls"][operation]


def snapshot(b):
    return tuple((b.root / p).read_bytes() for p in (PATH, b.path))


def test_durable_default_and_replay(tmp_path):
    identities = set()
    for run in ("one", "two"):
        b = enroll(tmp_path, run)
        for op in ("first", "second"):
            b.reserve(op, "A", 20, 5, role="coder", attempt=None)
            binding = stored(b, op)["binding"]
            assert binding.strip() and binding not in identities
            identities.add(binding)
            assert json.loads(snapshot(b)[0])["data"]["runs"][run]["state"]["calls"][op]["binding"] == binding
        before = snapshot(b)
        b.reserve("first", "A", 20, 5, role="coder", binding="", attempt=None)
        with pytest.raises(ValueError):
            b.reserve("first", "A", 20, 5, role="coder", stage="changed")
        assert snapshot(b) == before and b.totals() == (40, 10)


@pytest.mark.parametrize("bad", [" \t", None, False, 0, []])
def test_invalid_before_protected_conversion(tmp_path, bad):
    b = enroll(tmp_path)
    b.protect_final(20, 5, judge_calls=2)
    before = snapshot(b)
    with pytest.raises(ValueError):
        b.reserve(FINAL, None, 20, 5, role="judge", binding=bad)
    assert snapshot(b) == before
    assert b.report()["resources"]["calls"]["protected"] == 1


def test_final_and_explicit_identity(tmp_path):
    b = enroll(tmp_path)
    b.protect_final(20, 5, judge_calls=2)
    b.reserve("op", "A", 10, 2, role="coder", binding=" exact ")
    with pytest.raises(ValueError):
        b.reserve("op", "A", 10, 2, role="coder", binding="exact")
    for _ in range(2):
        b.reserve(FINAL, None, 20, 5, role="judge", binding="")
    assert stored(b, FINAL)["binding"].strip()
    assert b.report()["resources"]["calls"]["protected"] == 0
    assert b.request_binding("op") == " exact "
    assert b.request_binding(FINAL) == stored(b, FINAL)["binding"]
    assert " exact " not in json.dumps(b.report())


def test_model_digest_preserved(tmp_path):
    b = enroll(tmp_path)
    sent = []
    client = ModelClient(load_ai_config(config(tmp_path)).coder,
                         transport=lambda *_: sent.append(1) or response())
    for _ in range(2):
        ModelCalls(client, b, "one").generate("paid", "A", "prompt", max_output_tokens=64)
    wire = next((tmp_path / b.path).parent.glob("model-calls/*.json"))
    identity = json.loads(wire.read_bytes())["identity"]
    digest = sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()
    assert sent == [1] and stored(b, "paid")["binding"] == digest
    assert b.request_binding("paid") == digest


CHILD = """
import os, sys
from pathlib import Path
sys.path.insert(0, "tests")
from test_ledger_admission import ledger
from unity_coder.core.lifecycle import RunLease
root = Path(sys.argv[1])
b = ledger(root)
lease = RunLease(root, "one", "probe")
lease.acquire(owner_alive=lambda _: False, reclaim_stale=True)
if sys.argv[2] == "reserve":
    b.reserve("lost", "A", 20, 5, role="coder")
    os._exit(23)
b.recover(lease)
print(b.request_binding("lost"))
lease.release()
"""


def settle(b, binding, approved=True):
    b.settle("lost", binding=binding, proof="receipt", actor="owner", outcome="accepted",
             input_tokens=5, output_tokens=1, authorize=lambda _: approved)


def test_w1_after_two_restarts(tmp_path):
    b = enroll(tmp_path)
    for mode in ("reserve", "recover", "recover"):
        child = subprocess.run([sys.executable, "-c", CHILD, str(tmp_path), mode],
                               capture_output=True, text=True, timeout=45)
        if mode == "reserve":
            assert child.returncode == 23, child.stderr
            binding = stored(b, "lost")["binding"]
            assert binding.strip()
        else:
            assert child.returncode == 0, child.stderr
            assert child.stdout.strip() == binding
            assert b.report()["waiting"] and b.totals() == (20, 5)
            assert not stored(b, "lost").get("dispatched")
    b.begin_cycle(2, "next", {"A": ("A",), "B": ("A", "B")})
    before = snapshot(b)
    assert b.request_binding("lost") == binding
    with pytest.raises(ValueError):
        settle(b, binding, approved=False)
    assert snapshot(b) == before
    settle(b, binding)
    after = snapshot(b)
    settle(ledger(tmp_path), binding)
    assert snapshot(b) == after and b.unit_totals("B") == b.totals() == (5, 1)
    assert b.report()["resources"]["calls"]["actual"] == 1
    assert stored(b, "lost")["version"] == 1
    assert not list((tmp_path / b.path).parent.glob("model-calls/*.json"))


def test_binding_is_scoped_and_conflicts_block(tmp_path):
    b = enroll(tmp_path)
    b.reserve("lost", "A", 20, 5, role="coder", binding="explicit")
    b.uncertain("lost")
    with pytest.raises(ValueError):
        enroll(tmp_path, "two").request_binding("lost")
    with pytest.raises(ValueError):
        settle(b, "different")
    with pytest.raises(ValueError):
        b.reserve("replacement", "A", 1, 1, role="coder")
    assert b.totals() == (20, 5) and b.report()["waiting"]


@pytest.mark.parametrize("historical", [None, "", "  "])
def test_historical_hold_stays_reserved(tmp_path, historical):
    source = enroll(tmp_path / "source")
    source.reserve("lost", "A", 20, 5, role="coder")
    source.reserve("peer", "A", 2, 1, role="coder", binding="ok")
    original = snapshot(source)
    root = shutil.copytree(source.root, tmp_path / "copy")
    b = ledger(root)
    doc = json.loads(original[0])
    state = doc["data"]["runs"]["one"]["state"]
    call = state["calls"]["lost"]
    if historical is None:
        del call["binding"]
    else:
        call["binding"] = historical
    raw = json.dumps(state, sort_keys=True).encode()
    doc["data"]["transitions"][-1]["after"] = sha256(raw).hexdigest()
    doc["checksum"] = sha256(json.dumps(doc["data"], sort_keys=True).encode()).hexdigest()
    (root / PATH).write_bytes(json.dumps(doc, sort_keys=True).encode())
    (root / b.path).write_bytes(raw)
    before = snapshot(b)
    with pytest.raises(ValueError, match="(?i)binding"):
        b.request_binding("lost")
    assert snapshot(b) == before
    for action in (lambda: b.dispatch("lost"), lambda: b.dispatch("peer"),
                   lambda: b.reserve("lost", "A", 20, 5, role="coder"),
                   lambda: b.reserve("new", "A", 1, 1, role="coder"),
                   lambda: b.reconcile("lost", 0, 0, outcome="not_sent"),
                   lambda: settle(b, "invented")):
        with pytest.raises(ValueError):
            action()
    assert b.report()["waiting"] and b.totals() == (22, 6)
    assert stored(b, "lost") == call and snapshot(source) == original


def test_unshared_compatibility(tmp_path):
    b = ledger(tmp_path)
    b.begin_cycle(1, "old", {"A": ("A",)})
    b.reserve("op", "A", 20, 5)
    assert "binding" not in stored(b, "op")
    with pytest.raises(ValueError):
        b.request_binding("op")
    b.reconcile("op", 5, 1)
    assert b.totals() == (5, 1)
