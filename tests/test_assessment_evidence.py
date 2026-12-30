"""Decision boundary regressions using real matrix evaluation and synthetic votes."""
from collections import Counter
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

import pytest

from test_successor_assessment import example, packet
from unity_coder.core.execution_ledger import digest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import production_rehearsal as op


@pytest.fixture(params=["single", "successor"])
def study(request, monkeypatch):
    monkeypatch.setattr(op, "source_pin", lambda: "candidate")
    return Study(request.param == "successor")


class Study:
    def __init__(self, successor):
        self.successor = successor
        self.data = packet()
        self.calls = []
        self.reads = Counter()
        self.rights = True
        self.exclusions = []
        self.allow = True
        self.action = lambda: None
        self.trigger = "vote"
        self.rows = op.inventory((op.ROOT/"docs/requirements-traceability.md").read_text(encoding="utf8"))
        assert len(self.rows) == 122
        self.files = {key: key.encode() for key in self.rows}
        self.records = {
            k: dict(method=row["method"], candidate="candidate", locator=k, status="PASS",
                    digest=sha256(self.files[k]).hexdigest(), policy="policy", inputs="inputs",
                    command="check", observed="ok", expected="ok", environment="test", cost=0)
            for k, row in self.rows.items()}
        protocol = op.protocol()
        expected = dict(simulated=protocol["expected"], provider_receipts=None, missing=[])
        reference = Path(__file__).parent / "fixtures/production_rehearsal/repair-reference.json"
        self.measurement = dict(source="candidate", reference=protocol["reference"],
                                compatibility=op.compare(expected, expected, protocol),
                                repair=json.loads(reference.read_bytes()))

    def reopen(self):
        record = example()
        record.update(proof=self.data["proof"], transfers=[self.data["transfer"]])
        if self.successor:
            op._successors(record, self.data.__getitem__)
        else:
            record.pop("lineage")
            for side in ("before", "resumed"):
                record[side]["run"] = "c"
        return record

    def resolve(self, key):
        self.reads[key] += 1
        if key == "G4" and self.reads[key] == 1 and self.trigger == "initial":
            self.action()
        return self.files.get(key)

    def exclude(self, key):
        self.exclusions.append(key)
        if self.rights is None:
            raise PermissionError("private-path")
        return self.rights

    def decide(self, pin):
        self.calls.append(pin)
        if self.trigger == "vote":
            self.action()
        return self.allow

    def assess(self):
        before = digest(self.data)
        try:
            return op.assess(self.reopen(), self.measurement, self.records, [self.data["ledger"]],
                             self.resolve, self.exclude, self.decide,
                             refresh=self.reopen if self.successor else None)
        finally:
            assert digest(self.data) == before

    def expect_drift(self):
        with pytest.raises(ValueError) as error:
            self.assess()
        message = str(error.value)
        assert "ART-002" in message and "Q6" in message and "private-path" not in message
        assert len(self.calls) == (0 if self.trigger == "initial" else 1)


@pytest.mark.parametrize("when", ["initial", "vote"])
def test_disappearing_observation(study, when):
    study.trigger = when
    study.action = lambda: study.files.pop("ART-002")
    study.expect_drift()
    result = study.assess()
    assert not result["accepted"]
    assert result["report"]["rows"]["ART-002"] == result["report"]["rows"]["Q6"] == "BLOCKED"
    assert len(study.calls) == (0 if when == "initial" else 1)


@pytest.mark.parametrize("when", ["initial", "vote"])
@pytest.mark.parametrize("kind", ["bytes", "denied", "exemption", "permission", "replace", "metadata"])
def test_change_at_boundary(study, when, kind):
    study.trigger = when
    key = "ART-002"
    if kind in ("exemption", "permission"):
        study.records[key]["status"] = "NOT_APPLICABLE"

    def mutate():
        if kind == "bytes":
            study.files[key] = b"replacement"
        elif kind == "denied":
            resolve = study.files.get

            class Restricted(dict):
                def get(self, locator):
                    if locator == key:
                        raise PermissionError("private-path")
                    return resolve(locator)
            study.files = Restricted()
        elif kind in ("exemption", "permission"):
            study.rights = False if kind == "exemption" else None
        elif kind == "replace":
            study.files["private-path"] = b"still valid"
            study.records[key] = dict(study.records[key], locator="private-path",
                                      digest=sha256(b"still valid").hexdigest())
        else:
            study.records[key]["policy"] = "private-path"
    study.action = mutate
    study.expect_drift()


@pytest.mark.parametrize("approve", [True, False])
def test_stable_decision(study, approve):
    study.records["ART-002"]["status"] = "NOT_APPLICABLE"
    study.allow = approve
    records = deepcopy(study.records)
    result = study.assess()
    assert result["accepted"] is approve
    assert study.calls == [result["pin"]] == [digest(result["report"])]
    assert study.records == records and result["report"]["evidence"] == digest(records)
    passes = 3 if approve else 2
    assert study.reads == Counter({k: passes for k in study.rows})
    assert study.exclusions == ["ART-002"] * passes


def test_hold_remains_outstanding(study):
    ledger = study.data["ledger"]
    entry = ledger["entries"][0]
    entry["status"] = "unknown"
    for amounts in ledger["resources"].values():
        amounts.update(actual=3, unknown=1)
    result = study.assess()
    assert not result["accepted"] and not study.calls
    assert result["report"]["usage"]["resources"]["calls"]["unknown"] == 1
    assert max(study.reads.values()) == 1
