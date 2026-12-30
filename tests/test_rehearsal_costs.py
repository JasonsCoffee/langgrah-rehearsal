"""Cost controls use the operational ledger, including unresolved reservations."""
from copy import deepcopy
import json
from pathlib import Path

import pytest
from test_ledger_admission import enroll


def test_unknown_is_not_a_saving(tmp_path):
    from unity_coder import core
    from importlib.util import find_spec
    b = enroll(tmp_path)
    b.reserve("lost", "A", 50000, 20, role="coder")
    b.uncertain("lost")
    report = b.report(accepted_features=1)
    if find_spec(core.__name__ + ".rehearsal"):
        from unity_coder.core.rehearsal import reconcile
        report = reconcile([report], {"feature/one"})
    assert report["cost_per_feature"] is None
    assert report["resources"]["input"]["unknown"] == 50000


def test_accounting(tmp_path):
    from unity_coder.core.rehearsal import reconcile
    b = enroll(tmp_path)
    for i, outcome in enumerate(("rejected", "retry", "replacement"), 1):
        b.reserve(str(i), "A", 20, 10, role="coder", binding="test", stage="green", attempt=i)
        b.settle(str(i), binding="test", outcome=outcome, actor="owner", proof="p"+str(i),
                 input_tokens=10, output_tokens=4, authorize=lambda _: True)
    r = b.report()
    assert reconcile([r], set())["cost_per_feature"] is None
    out = reconcile([r, deepcopy(r)], {"feature/one"})
    assert out["cost_per_feature"] == dict(input=30, output=12, calls=3)
    assert len(out["entries"]) == 3 and out["metrics"]["cache"] is None
    for field in ("unit", "stage", "contract", "role", "attempt", "outcome"):
        other = deepcopy(r)
        del other["entries"][0][field]
        with pytest.raises(ValueError):
            reconcile([other], set())
    r["entries"].pop()
    with pytest.raises(ValueError):
        reconcile([r], set())


def test_pairs():
    from unity_coder.core.rehearsal import compare
    pin = json.loads((Path(__file__).parent/"fixtures/production_rehearsal/protocol.json").read_bytes())
    base = dict(simulated=pin["expected"], missing=[], provider_receipts=None)
    assert len(compare(base, deepcopy(base), pin)["pairs"]) == 5
    for field, value in (("calls", 1), ("confirmed", [0, 0]), ("outcome", "failed")):
        changed = deepcopy(base)
        changed["simulated"]["repair"][field] = value
        with pytest.raises(ValueError):
            compare(base, changed, pin)
    with pytest.raises(ValueError):
        compare(base, dict(base, missing=["final review"]), pin)
    changed = deepcopy(base)
    del changed["simulated"]["oversized"]
    with pytest.raises(ValueError):
        compare(base, changed, pin)
