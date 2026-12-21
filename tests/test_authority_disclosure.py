"""Synthetic disclosure rights, immutable material and recipient checks."""
from dataclasses import replace

import pytest
from test_production_authority import Denied, grant, material, policy, request, URL
from test_authority_dispatch import calls, pay
from test_codex_backend import backend
from unity_coder.core.model_calls import ModelCalls


def test_recipient_and_material_spy(tmp_path):
    seen = []
    def classify(req, text):
        return (material(text, "capture" if "PIXEL" in text else "code"),)
    gate = policy(tmp_path, inspect=classify)
    client = calls(tmp_path, gate, seen)
    pay(client, "allowed")
    with pytest.raises(Denied):
        pay(client, "restricted", text="PIXEL-PRIVATE")
    with pytest.raises(Denied):
        pay(calls(tmp_path, gate, seen, endpoint="https://other.invalid"), "fallback")
    with pytest.raises(Denied):
        pay(calls(tmp_path, gate, seen, upstream="unapproved"), "upstream")
    assert seen == [(URL, "code")] and client.budget.totals() == (5, 2)
    audit = (tmp_path / gate.path).read_text()
    assert "PIXEL-PRIVATE" not in audit and "secret" not in audit and "category" in audit


def test_rights_hash_and_optional_withholding(tmp_path):
    gate = policy(tmp_path)
    allowed = material("assertion", "assertion")
    motion = material("private-interval", "motion", optional=True)
    assert gate.packet(request(), (allowed, motion)) == "assertion"
    for part in (replace(allowed, rights=False), replace(allowed, digest="stale"),
                 replace(motion, optional=False)):
        with pytest.raises(Denied):
            gate.packet(request(), (part,))
    assert "private-interval" not in (tmp_path / gate.path).read_text()


def test_classifier_cannot_authorize_different_bytes(tmp_path):
    gate = policy(tmp_path, inspect=lambda *_: (material("safe"),))
    seen = []
    client = calls(tmp_path, gate, seen)
    with pytest.raises(Denied):
        pay(client, "mismatch", text="different")
    assert not seen and client.budget.totals() == (0, 0)


def test_unapproved_cli_context_cannot_leave(tmp_path):
    client, _, ledger, seen = backend(tmp_path)
    (client.working_root / "private.txt").write_text("unapproved")
    gate = policy(tmp_path / "state", grant(destination="stdio://codex-app-server"))
    model = ModelCalls(client, ledger, "run", authority=gate)
    with pytest.raises(Denied):
        pay(model, "cli")
    assert not seen and ledger.totals() == (0, 0)
