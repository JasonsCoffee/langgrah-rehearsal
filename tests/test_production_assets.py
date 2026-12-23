from dataclasses import replace

import pytest
from asset_fixture import digest, library


def test_reuse_and_missing(library):
    f = library
    rows = f.assets()
    host = f.open(rows)
    choice = host.select("model", "desktop")
    assert (choice.action, choice.id, choice.revision) == ("reuse", "model", rows["model"].revision)
    assert "missing" in str(choice.reasons) and "restricted" not in str(choice)
    assert host.select("unknown", "desktop").action == "missing"
    rows["model"] = replace(rows["model"], needs=rows["broken"].needs)
    assert f.open(rows).select("model", "desktop").action == "adapt"
    rows.pop("variant")
    assert f.open(rows).select("model", "desktop").action == "missing"
    with pytest.raises(ValueError):
        host.select("model", "desktop")
    assert not (f.generated or f.sent or f.rendered or f.packets) and f.original == f.hashes()


def test_held_dependency_and_ties(library):
    rows = library.assets()
    rows["texture"] = replace(rows["texture"], content=digest("new"))
    host = library.open(rows)
    assert host.select("scene", "desktop").action == "missing"
    assert host.select("model", "desktop").action == "reuse"
    rows["variant"] = replace(rows["variant"], target="desktop")
    assert library.open(rows).select("model", "desktop").action == "decide"


def test_review_selection_and_recipient(library):
    f = library
    host = f.open()
    host.preview("sheet", ("model", "icon"))
    packet = host.review(("model",), "judge")
    req, data = f.packets[0]
    assert req.destination == "judge" and req.operation == "review"
    assert data == packet and b"model" in data and b"icon" not in data
    count = len(f.rendered)
    with pytest.raises(ValueError):
        host.review(("model",), "other")
    f.denied.add("model")
    with pytest.raises(ValueError):
        host.review(("model",), "judge")
    assert len(f.rendered) == count and len(f.packets) == 1
    assert not f.sent and host.stats.transfers == 0


@pytest.mark.parametrize("change", [dict(provenance=""), dict(approved=False), dict(rights=("reuse",))])
def test_no_disclosure_without_evidence(library, change):
    f = library
    rows = f.assets()
    rows["model"] = replace(rows["model"], **change)
    with pytest.raises(ValueError):
        f.open(rows).review(("model",), "judge")
    assert not (f.packets or f.sent or f.rendered)
