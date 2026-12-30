"""The planning change is not necessarily the budget feature."""
import json
from pathlib import Path
import sys
from unittest.mock import patch

import pytest
from test_successor_assessment import packet
from unity_coder.core.execution_ledger import digest
from unity_coder.core.production_retention import identity

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
import production_rehearsal as op


def scenario(mode):
    data = packet()
    p = data["proof"]
    p["change"] = "show-demo"
    p["tasks"] = {"show-demo:1": "done"}
    link = dict(criteria=["demo"], task_ref="show-demo:1", unit_ids=["U"])
    p["links"] = [link]
    trace = dict(anchor="demo", task="show-demo:1", units=["U"])
    binding = dict(contract=p["contract"], trace={"demo": trace})
    data["trace/c"] = binding
    if mode == "missing":
        del data["trace/c"]
    if mode == "contract":
        binding["contract"] = digest("stale")
    if mode == "criterion":
        link["criteria"] = ["else"]
    if mode == "task":
        trace["task"] = "show-demo:2"
    if mode == "units":
        trace["units"] = ["other"]
    if mode == "anchor":
        trace["anchor"] = "other"
    if mode == "duplicate":
        p["links"].append(link)
    del p["pin"]
    p["pin"] = identity(p)
    tx = data["transfer"]
    tx["proof"] = p["pin"]
    del tx["operation"], tx["witness"]
    tx["operation"] = identity(tx)
    tx["witness"] = "refs/rehearsal/delivery/" + tx["operation"]
    return data


def run(mode):
    data = scenario(mode)
    checks = dict(before=data["before"], resumed=data["resumed"], revision=data["revision/c"]["revision"])
    def refresh():
        return op.reopen({}, data["archive"], Path.cwd(), checks, resolve_history=data.__getitem__)
    reference = Path(__file__).parent / "fixtures/production_rehearsal/repair-reference.json"
    protocol = op.protocol()
    expected = dict(simulated=protocol["expected"], provider_receipts=None, missing=[])
    measures = dict(source="src", reference=protocol["reference"], repair=json.loads(reference.read_bytes()),
                    compatibility=op.compare(expected, expected, protocol))
    with patch("unity_coder.delivery_planning.Session") as host, \
         patch("unity_coder.controlled_delivery.destination", return_value="local"), \
         patch("unity_coder.controlled_delivery.observe", return_value=data["observed"]), \
         patch.object(op, "source_pin", return_value="src"), \
         patch.object(op, "coverage", return_value={"Q1": "PASS"}):
        host.return_value.perform.return_value = dict(proof=data["proof"], inventory=data["proof"]["inputs"])
        host.return_value.record.side_effect = lambda key: data["proof" if key == "verify.json" else "transfer"]
        record = refresh()
        if mode == "drift":
            data["trace/c"]["trace"]["demo"]["decision"] = digest("changed")
        return op.assess(record, measures, {}, [data["ledger"]], lambda _: None,
                         lambda _: False, lambda _: True, refresh=refresh)


def test_criterion_binding():
    result = run("valid")
    assert result["accepted"]
    assert {e["feature"] for e in result["report"]["usage"]["entries"]} == {"feature/demo"}


@pytest.mark.parametrize("mode", "missing contract criterion task units anchor duplicate drift".split())
def test_invalid_binding(mode):
    with pytest.raises(ValueError):
        run(mode)


def test_single_run_compatibility():
    from test_successor_lineage import example
    record = example()
    record.pop("lineage")
    record["before"]["run"] = record["resumed"]["run"] = "c"
    assert op.journey(record) == "d"*40

