"""Offline J3 evidence must survive both measurement and decision boundaries."""
from hashlib import sha256
from pathlib import Path

import pytest

from test_assessment_evidence import study, op
from unity_coder.core.execution_ledger import digest


def blocked(study, *fields, votes=0):
    with pytest.raises(ValueError) as exc:
        study.assess()
    message = str(exc.value).lower()
    assert all(field in message for field in fields), message
    assert "private-payload" not in message
    assert len(study.calls) == votes


@pytest.mark.parametrize("field", ["original", "result", "input", "response", "units", "spread"])
def test_w2(study, field):
    repair = study.measurement["repair"]
    for broad, scoped in repair["pairs"]:
        if field in ("original", "result"):
            broad[field] = scoped[field] = digest("different")
            scoped["output"] = 1
        elif field == "input":
            scoped.update(input=1, output=1)
        elif field == "response":
            del scoped["response"]
        elif field == "units":
            repair["units"] = "provider tokens"
        else:
            repair["spread"] = 999
    blocked(study, field)


@pytest.mark.parametrize("field,value", [
    ("prompt", "private-payload"), ("response", digest("foreign")),
    ("result", digest("wrong")), ("output", 1), ("input", -1),
    ("input", 580.0), ("output", "80"), ("version", True), ("version", 2),
    ("marker", 0), ("marker", True),
])
def test_one_sided(study, field, value):
    study.measurement["repair"]["pairs"][1][1][field] = value
    blocked(study, "2", "scoped", field)


@pytest.mark.parametrize("case", ["count", "order", "extra", "missing", "boolean"])
def test_structure(study, case):
    repair = study.measurement["repair"]
    if case == "count":
        repair["pairs"].pop()
        blocked(study, "pair")
    elif case == "order":
        repair["pairs"][0].reverse()
        blocked(study, "1", "broad")
    elif case == "extra":
        repair["private-payload"] = 0
        blocked(study, "repair")
    elif case == "missing":
        del repair["units"]
        blocked(study, "units")
    else:
        repair["spread"] = False
        blocked(study, "spread")


@pytest.mark.parametrize("when", ["initial", "vote"])
@pytest.mark.parametrize("field", ["repair", "compatibility"])
def test_changed_measurement(study, when, field):
    study.trigger = when
    study.action = lambda: study.measurement[field].update(units="private-payload")
    blocked(study, "measurement", votes=int(when == "vote"))


@pytest.mark.parametrize("allow", [True, False])
def test_current_report(study, allow):
    study.allow = allow
    pin = digest(study.measurement)
    result = study.assess()
    assert result["accepted"] is allow
    assert result["report"]["measurements"] == pin == digest(study.measurement)
    assert study.calls == [digest(result["report"])]


def test_reference_pin(study, monkeypatch):
    path = op.PLAN.with_name("repair-reference.json")
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    assert sha256(raw).hexdigest() == "0d268ba6866c7063f7c4579209c36228b1b5921adc145b1f73116d97bad59ef6"
    read = Path.read_bytes
    monkeypatch.setattr(Path, "read_bytes", lambda p: raw + b" " if p == path else read(p))
    blocked(study, "reference")
