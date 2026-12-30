"""Normalized evidence from an interrupted run followed by two revisions."""
from copy import deepcopy
import pytest
from unity_coder.core.execution_ledger import digest
from unity_coder.core.rehearsal import journey


def example():
    before = dict(checkpoint=digest("cp"), settled=["work"], holds=[], run="a")
    links = []
    for i, (old, new) in enumerate(("ab", "bc"), 2):
        revision = dict(parent=old*40, candidate=new*40, request=digest(new), invalidated=["media"])
        links.append(dict(project="project/demo", feature="feature/demo", source=old, target=new,
                          version=i, previous=digest(i-1), contract=digest(i),
                          revision=revision, seed=digest(["seed", i]), owner=digest(["vote", i]),
                          handoff=digest(["handoff", i]), snapshot=digest(["snapshot", i])))
    scope = dict(candidate="c"*40, run="c", build=digest("player"), evidence=digest("frames"))
    proof = dict(change="demo", run_id="c", approved_parent="c"*40, completion="d"*40,
                 contract_version=3, contract=digest(3), judge="final",
                 decisions=dict(behavior="yes", visual="yes"),
                 playable=dict(scope=scope, live=True), pin=digest("verify"))
    transfer = dict(operation=digest("move"), witness="refs/rehearsal/delivery/"+digest("move"),
                    completion="d"*40, proof=proof["pin"], archive=digest("archive"),
                    contract=digest(3), run="c", action="transfer")
    return dict(before=before, resumed=deepcopy(before), revision=deepcopy(links[-1]["revision"]),
                proof=proof, archive=transfer["archive"], transfers=[transfer],
                observed=["d"*40]*2, lineage=links)


def test_two_revisions():
    assert journey(example()) == "d"*40


def test_legacy_and_extra():
    record = example()
    for key in ("before", "resumed"):
        record[key]["run"] = "c"
    with pytest.raises(ValueError):
        journey(record)
    del record["lineage"]
    assert journey(record) == "d"*40


@pytest.mark.parametrize("field,value", [
    ("source", "unrelated"), ("target", "a"), ("previous", digest("foreign")),
    ("version", 4), ("snapshot", ""), ("project", "project/other"),
    ("feature", "feature/other"), ("contract", digest("other")), ("owner", ""),
])
def test_broken_edge(field, value):
    record = example()
    record["lineage"][1][field] = value
    with pytest.raises(ValueError, match="(?i)lineage"):
        journey(record)


def test_missing_duplicate_or_wrong_parent():
    record = example()
    a, b = record["lineage"]
    for links in ([], [b], [a, a, b], [b, a],
                  [a, b | dict(revision=b["revision"] | dict(parent="x"*40))]):
        with pytest.raises(ValueError):
            journey(record | dict(lineage=links))


@pytest.mark.parametrize("changes", [dict(run="c"), dict(checkpoint="other"),
                                     dict(holds=["lost"]), dict(settled=["work", "work"])])
def test_resume(changes):
    record = example()
    record["resumed"].update(changes)
    with pytest.raises(ValueError, match="restart"):
        journey(record)
