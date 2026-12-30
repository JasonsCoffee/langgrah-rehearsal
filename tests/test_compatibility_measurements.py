"""Compatibility evidence must retain the types required by the pinned comparison."""
import json

import pytest

from test_assessment_evidence import op, study
from unity_coder.core.execution_ledger import digest


def independent_pairs(study):
    # The synthetic fixture shares expected objects. Real reports cross a JSON boundary.
    study.measurement = json.loads(json.dumps(study.measurement))
    return study.measurement["compatibility"]["pairs"]


def rejected(study):
    before = digest(study.measurement)
    with pytest.raises(ValueError) as error:
        study.assess()
    assert "private-payload" not in str(error.value)
    assert not study.calls
    assert digest(study.measurement) == before


@pytest.mark.parametrize("case", ["clean", "repair", "oversized", "interrupted", "visual"])
@pytest.mark.parametrize("sides", [(0,), (1,), (0, 1)])
def test_float_calls(study, case, sides):
    pairs = independent_pairs(study)
    for side in sides:
        sample = pairs[case][side]
        sample["calls"] = float(sample["calls"])
    rejected(study)


@pytest.mark.parametrize("path,value", [
    (("pairs", "clean", 0, "calls"), True),
    (("pairs", "clean", 1, "repairs"), False),
    (("pairs", "clean", 1, "calls"), 2),
    (("pairs", "clean", 1, "outcome"), "private-payload"),
    (("pairs", "clean", 0, "confirmed", 0), 66.0),
    (("pairs", "clean", 1, "confirmed"), [6, 66]),
    (("pairs", "interrupted", 1, "held", 0), 1090.0),
    (("pairs", "interrupted", 0, "held"), [32, 1090]),
    (("pairs", "clean", 0, "held", 1), False),
    (("pairs", "visual"), []),
    (("pairs", "extra"), []),
    (("pairs", "repair", 0, "extra"), "private-payload"),
    (("samples_per_case",), True),
    (("samples_per_case",), 1.0),
    (("samples_per_case",), 2),
    (("variation",), 0),
    (("units",), "provider tokens"),
    (("extra",), "private-payload"),
])
def test_invalid_field(study, path, value):
    independent_pairs(study)
    parent = study.measurement["compatibility"]
    for part in path[:-1]:
        parent = parent[part]
    parent[path[-1]] = value
    rejected(study)


@pytest.mark.parametrize("missing", ["section", "malformed", "case", "field", "limitations"])
def test_incomplete_comparison(study, missing):
    pairs = independent_pairs(study)
    if missing == "section":
        del study.measurement["compatibility"]
    elif missing == "malformed":
        study.measurement["compatibility"] = []
    elif missing == "case":
        del pairs["visual"]
    elif missing == "field":
        del pairs["repair"][0]["calls"]
    else:
        del study.measurement["compatibility"]["limitations"]
    rejected(study)


@pytest.mark.parametrize("allow", [False, True])
def test_reordered_report(study, allow):
    pairs = independent_pairs(study)
    study.allow = allow
    first = study.assess()
    assert study.calls == [first["pin"]]
    assert first["accepted"] is allow
    comparison = study.measurement["compatibility"]
    comparison["pairs"] = dict(reversed(pairs.items()))
    study.measurement["compatibility"] = dict(reversed(comparison.items()))
    second = study.assess()
    assert second["pin"] == first["pin"]
    assert second["accepted"] is allow
    assert study.calls == [first["pin"], first["pin"]]


@pytest.mark.parametrize("when", ["initial", "vote"])
def test_type_change_during_review(study, when):
    pairs = independent_pairs(study)
    study.trigger = when
    study.action = lambda: pairs["clean"][1].update(calls=True)
    with pytest.raises(ValueError, match="Measurements changed"):
        study.assess()
    assert len(study.calls) == (1 if when == "vote" else 0)


@pytest.mark.parametrize("case", ["clean", "repair", "oversized", "interrupted", "visual"])
@pytest.mark.parametrize("side", [0, 1])
def test_generation_rejects_float_calls(case, side):
    protocol = op.protocol()
    reports = [dict(simulated=json.loads(json.dumps(protocol["expected"])),
                    provider_receipts=None, missing=[]) for _ in range(2)]
    sample = reports[side]["simulated"][case]
    sample["calls"] = float(sample["calls"])
    with pytest.raises(ValueError, match=f"drift in {case}"):
        op.compare(*reports, protocol)
