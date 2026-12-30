"""Independent coverage controls for the approved documents."""
from hashlib import sha256
from pathlib import Path

import pytest

MATRIX = (Path(__file__).parents[1]/"docs/requirements-traceability.md").read_text(encoding="utf8")


def test_inventory():
    from unity_coder.core.rehearsal import inventory
    rows = inventory(MATRIX)
    assert len(rows) == 122
    assert rows["ART-002"]["method"] == "Live"
    assert "ART-002" in rows["Q6"]["needs"]
    assert "RES-006" in rows["J4"]["needs"]


@pytest.mark.parametrize("original,changed", [
    ("[ARC-002]", "[ARC-001]"),
    ("Q1, Q6 | H1, G3", "Q1 | H1, G3"),
    ("H1, G3 | —", "H1, G3 | [ARC-002](framework-capabilities.md#arc-002)"),
])
def test_bad_links(original, changed):
    from unity_coder.core.rehearsal import inventory
    assert original in MATRIX
    with pytest.raises(ValueError):
        inventory(MATRIX.replace(original, changed))


def test_methods_and_stale_evidence():
    from unity_coder.core.rehearsal import inventory, coverage
    rows = inventory(MATRIX)
    records = {}
    files = {}
    for key, row in rows.items():
        files[key] = key.encode()
        records[key] = dict(method=row["method"], candidate="r2", locator=key,
                            digest=sha256(files[key]).hexdigest(), status="PASS",
                            observed="verified", expected="verified", command="probe",
                            policy="p", inputs="i", environment="lab", cost=0)
    def run():
        return coverage(rows, records, "r2", files.get, lambda key: key == "ART-002")

    assert set(run().values()) == {"PASS"}
    art = records["ART-002"]
    art["method"] = "Offline"
    assert run()["ART-002"] == run()["Q6"] == "BLOCKED"
    art["method"] = "Live"
    files["ART-002"] = b"changed"
    assert run()["ART-002"] == "BLOCKED"
    files["ART-002"] = b"ART-002"
    art["status"] = "NOT_APPLICABLE"
    records["DEV-003"]["status"] = "NOT_APPLICABLE"
    assert run()["ART-002"] == "NOT_APPLICABLE"
    assert run()["DEV-003"] == "BLOCKED"
    records.pop("H3")
    records["J4"]["candidate"] = "old"
    assert run()["H3"] == run()["J4"] == "BLOCKED"
