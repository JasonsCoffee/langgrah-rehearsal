"""Exercise real decision storage, a real code-only pass and isolated journey records."""
from hashlib import sha256

import pytest
from test_delivery_verify import (accepted, bundle, call, local, needs_cli, project, workspace)
from unity_coder.core.playable_review import Decisions, Eligibility


@needs_cli
def test_review_code_only_pass(project, local, bundle):
    case = accepted(project, local, bundle, "superpowers")
    assert call(case, "preview")["package"]["scope"] == "code"
    # An opted-in production rehearsal must reject code scope even with an accepted graph.
    from unity_coder.delivery_planning import Session
    if "playable" in Session.__dataclass_fields__:
        case.config["playable"] = lambda: None
    with pytest.raises(ValueError, match="visual"):
        call(case, "preview")


def pin(text):
    return sha256(text.encode()).hexdigest()


def test_review_reopen_and_drift(tmp_path):
    from unity_coder.openspec_verify import playable_proof
    scope = dict(run="run1", revision="revision2", candidate="c"*40, build=pin("player"),
                 evidence=pin("media"), policy=pin("policy"), reference=pin("ref"))
    def reopen():
        return Decisions(tmp_path, lambda: Eligibility(scope.copy(), True), lambda _: "owner")
    book = reopen()
    book.record(scope, "behavior", "a", "", True)
    binding = dict(scope=scope.copy(), contract=pin("contract"), source=pin("source"),
                   tasks=["feature:1"], provider=pin("model"), tool=pin("tool"), live=True)
    def proof():
        return playable_proof(reopen(), binding, "run1", "c"*40, pin("contract"),
                              {"feature:1"}, {pin("source")})
    with pytest.raises(ValueError):
        proof()
    book.record(scope, "visual", "b", "", True)
    assert proof()["scope"] == scope
    for key in scope:
        scope[key] += "x"
        with pytest.raises(ValueError):
            proof()
        scope[key] = scope[key][:-1]
    for key, value in dict(live=False, source=pin("different"), contract=pin("old"),
                           tasks=[], tool="", provider="").items():
        old = binding[key]
        binding[key] = value
        with pytest.raises(ValueError):
            proof()
        binding[key] = old
    assert len(book.history()) == 2


def test_journey_assessment():
    from unity_coder.core.rehearsal import journey
    before = dict(checkpoint="unit1", settled=["op1"], holds=[], run="f")
    revision = dict(parent="a"*40, candidate="b"*40, request=pin("larger"), invalidated=["media"])
    proof = dict(run_id="f", approved_parent="b"*40, completion="c"*40, pin=pin("verify"),
                 contract=pin("contract"), playable=dict(scope=dict(candidate="b"*40, run="f",
                 build=pin("player"), evidence=pin("media"))))
    transfer = dict(operation=pin("move"), witness="refs/rehearsal/delivery/"+pin("move"),
                    completion="c"*40, proof=proof["pin"], archive=pin("archive"),
                    contract=proof["contract"], run="f", action="transfer")
    record = dict(before=before, resumed=before.copy(), revision=revision, proof=proof,
                  archive=pin("archive"), transfers=[transfer], observed=["c"*40, "c"*40])
    assert journey(record) == "c"*40
    for changes in [dict(resumed=dict(before, settled=["op1","op1"])),
                    dict(resumed=dict(before, holds=["unknown"])),
                    dict(observed=["c"*40, None]), dict(transfers=[transfer]*2),
                    dict(transfers=[dict(transfer, action="release")]),
                    dict(revision=dict(revision, candidate="a"*40)),
                    dict(archive=pin("changed")), dict(proof=dict(proof, completion="d"*40))]:
        with pytest.raises(ValueError):
            journey(record | changes)


def test_report_acceptance():
    from unity_coder.core.rehearsal import accepted_report
    report = dict(rows={"H3":"PASS","J4":"PASS"}, candidate="reviewed")
    seen = []
    assert not accepted_report(report, lambda digest: seen.append(digest))
    assert accepted_report(report, lambda digest: digest == seen[0])
    assert not accepted_report(dict(report, candidate="other"), lambda digest: digest == seen[0])
    assert not accepted_report(dict(report, rows={"H3":"BLOCKED"}), lambda _: True)
