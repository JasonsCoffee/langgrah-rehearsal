"""Judge admission and exact human decisions never confer publication."""
from dataclasses import replace
import json

import pytest

from test_production_authority import Denied, grant, material, policy, request
from test_authority_dispatch import calls, pay
from test_human_review import review
from unity_coder.core.authority import Reviewer
from unity_coder.core.review import ReviewGate

READER = Reviewer("reader", "session-2", "model-judge", "independent",
                  ("writer",), ("session-1",), ("model-coder",))


def test_independent_originals_and_mutation_denial(tmp_path):
    g = grant(role="judge", actor="reader", resource="model-judge",
              categories=["criteria", "spec", "evidence", "candidate", "notes"])
    parts = tuple(material(k, k) for k in ("criteria", "spec", "evidence", "candidate"))
    gate = policy(tmp_path, g, reviewer=READER, inspect=lambda *_: parts)
    req = request(role="judge", resource="model-judge")
    seen = []
    text = gate.packet(req, parts + (material("author-W", "notes", optional=True),))
    pay(calls(tmp_path, gate, seen, role="judge"), "check", text=text)
    assert [item[1] for item in seen] == ["criteriaspecevidencecandidate"]
    for action in ("write", "edit-tests", "accept", "release"):
        with pytest.raises(Denied):
            gate.require(replace(req, operation=action))
    with pytest.raises(Denied):
        gate.packet(req, parts + (material("private", "capture"),))
    audit = (tmp_path / gate.path).read_text()
    assert "independent" in audit and "reader" in audit and "author-W" not in audit


@pytest.mark.parametrize("bad", [dict(actor="writer"), dict(session="session-1"),
                                 dict(contributor_models=("MODEL-JUDGE",)), dict(read_only=False)])
def test_no_self_review_before_dispatch(tmp_path, bad):
    seen = []
    g = grant(role="judge", actor="reader", resource="model-judge")
    with pytest.raises(Denied):
        gate = policy(tmp_path, g, reviewer=replace(READER, **bad))
        pay(calls(tmp_path, gate, seen, role="judge"), "judge")
    assert not seen


def scoped(review):
    factory, evidence, files, root = review
    original = factory()
    gate = ReviewGate(original.lifecycle, authenticate_human=original.authenticate,
                      required_decisions=("visual", "behavior"))
    (root / "evidence").mkdir()
    (root / "evidence/tests.json").write_text("passed")
    gate.offer(evidence, files, evidence_refs=("evidence/tests.json",))
    return gate, evidence.request, files, root


def test_visual_only_then_changed_candidate(review):
    gate, req, files, root = scoped(review)
    with pytest.raises(ValueError):
        gate.decide("bot", req, "accept", findings=(), component="visual")
    partial = gate.decide("human-token", req, "accept", findings=(),
                          component="visual", deferred=("contrast polish",))
    assert partial["decision"] == "pending"
    assert partial["decisions"]["visual"]["reviewer"] == "reviewer1"
    assert partial["decisions"]["visual"]["deferred"] == ["contrast polish"]
    for other in (req, replace(req, candidate_revision="changed")):
        with pytest.raises(ValueError):
            gate.finalize(other, parent_revision=other.candidate_revision,
                          completion_revision="done", files=files)
    with pytest.raises(ValueError):
        gate.decide("human-token", req, "accept", findings=())
    (root / "evidence/tests.json").write_text("different")
    with pytest.raises(ValueError):
        gate.decide("human-token", req, "accept", findings=(), component="behavior")
    assert gate.state() == partial


def test_two_decisions_and_separate_transfer(review):
    gate, req, files, root = scoped(review)
    for component in ("visual", "behavior"):
        decision = gate.decide("human-token", req, "accept", findings=(), component=component)
    assert decision["decision"] == "accept"
    assert gate.finalize(req, parent_revision="candidate1", completion_revision="done",
                         files=files)["outcome"] == "pass"
    grant1 = grant(operation="transfer", resource="candidate1", destination="sandbox",
                   role="engine", actor="engine")
    auth = policy(root / "delivery", grant1)
    transfer = request(operation="transfer", role="engine", resource="candidate1", destination="sandbox")
    auth.require(transfer)
    for change in (dict(resource="changed"), dict(destination="production"),
                   dict(operation="merge"), dict(operation="push"), dict(operation="release")):
        with pytest.raises(Denied):
            auth.require(replace(transfer, **change))
