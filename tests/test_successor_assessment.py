"""Run the operator in new interpreters against a local, synthetic trusted host."""
import json
from pathlib import Path
import subprocess
import sys
from unittest.mock import patch

import pytest
from test_successor_lineage import example
from unity_coder.core.execution_ledger import digest, RESOURCES
from unity_coder.core.production_retention import identity


def packet():
    row = example()
    proof = row["proof"]
    proof["inputs"] = {"playable/"+k+".json": identity(proof["playable"]) for k in
                       ("review", "provider", "tool")}
    del proof["pin"]
    proof["pin"] = identity(proof)
    tx = row["transfers"][0]
    del tx["witness"], tx["operation"]
    tx.update(destination="local", ref="feature/demo", base="seed", proof=proof["pin"])
    tx["operation"] = identity(tx)
    tx["witness"] = "refs/rehearsal/delivery/"+tx["operation"]
    entries = [dict(run=r, operation="work", contract=digest(i), version=i, feature="feature/demo",
                    stage="code", attempt=1, role="coder", outcome="ok", unit="U",
                    status="actual", amounts=dict.fromkeys(RESOURCES, 1))
               for r, i in zip("xabc", [1, 1, 2, 3])]
    ledger = dict(entries=entries, metrics={}, handoffs=[], resources={
        k: dict(actual=4, unknown=0, active=0) for k in RESOURCES})
    data = dict(before=row["before"], resumed=row["resumed"], ledger=ledger,
                proof=proof, transfer=tx, observed=row["observed"], archive=row["archive"])
    for i, link in enumerate(row["lineage"], 2):
        sources = ["x", "a"] if i == 2 else ["b"]
        handoff = dict(sources=sources, target=link["target"], actor="owner",
                       path=["provider/p", "project/demo", "milestone/m", "feature/demo", "contract/c"],
                       contracts={str(n): dict(sha256=digest(n)) for n in range(1, i+1)})
        ledger["handoffs"].append(handoff)
        link["handoff"] = digest(handoff)
        data["revision/"+link["target"]] = link
        data["snapshot/"+link["target"]] = link["snapshot"]
    for e in entries:
        data["receipt/"+e["run"]+"/work"] = digest(e)
    return data


def exercise(path, mode):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"scripts"))
    import production_rehearsal as op
    data = json.loads(path.read_bytes())
    read = lambda key: json.loads(path.read_bytes())[key]
    proof = data["proof"]
    checks = dict(before=data["before"], resumed=data["resumed"], revision=data["revision/c"]["revision"])
    reports = [data["ledger"]]
    if mode == "omit":
        reports[0]["entries"].pop(0)
    if mode == "double":
        reports[0]["entries"].append(reports[0]["entries"][0])
    if mode == "hold":
        e = reports[0]["entries"][0]
        e["status"] = "unknown"
        for amounts in reports[0]["resources"].values():
            amounts.update(actual=3, unknown=1)
        data["receipt/x/work"] = digest(e)
    if mode in ("tamper", "snapshot", "prior", "lost", "hold", "dest"):
        if mode == "tamper":
            data["receipt/a/work"] = "forged"
        if mode == "lost":
            del data["receipt/b/work"]
        if mode == "snapshot":
            data["snapshot/b"] = digest("stale")
        if mode == "prior":
            data["revision/c"]["revision"]["candidate"] = "a"*40
        if mode == "dest":
            data["observed"][1] = "moved"
        path.write_text(json.dumps(data))
    original = path.read_bytes()
    def resolve(key):
        if mode == "deny":
            raise PermissionError("no access")
        return read(key)
    class Host:
        def perform(self, action, **kwargs):
            assert action == "history"
            return dict(proof=read("proof"), inventory=proof["inputs"])
        def record(self, key):
            assert key in ("intent.json", "transfer.json", "verify.json")
            return read("proof" if key == "verify.json" else "transfer")
    calls = []
    decisions = []
    def refresh():
        calls.append(1)
        if mode == "drift" and len(calls) == 3:
            raise ValueError("access expired")
        return op.reopen({}, data["archive"], path.parent, checks, resolve_history=resolve)
    reference = Path(__file__).parent / "fixtures/production_rehearsal/repair-reference.json"
    protocol = op.protocol()
    expected = dict(simulated=protocol["expected"], provider_receipts=None, missing=[])
    measurements = dict(source="src", reference=protocol["reference"], repair=json.loads(reference.read_bytes()),
                        compatibility=op.compare(expected, expected, protocol))
    with patch("unity_coder.delivery_planning.Session", Host), \
         patch("unity_coder.controlled_delivery.destination", return_value="local"), \
         patch("unity_coder.controlled_delivery.observe", side_effect=lambda *_: read("observed")), \
         patch.object(op, "source_pin", return_value="src"), \
         patch.object(op, "coverage", return_value={"Q1": "PASS"}):
        try:
            result = op.assess(refresh(), measurements, {}, reports, lambda _: None, lambda _: False,
                               lambda pin: decisions.append(pin) or True, refresh=refresh)
        except ValueError:
            assert mode != "ok" and not decisions
        else:
            if mode == "hold":
                assert not result["accepted"] and not decisions
            else:
                assert mode == "ok" and result["accepted"] and decisions == [result["pin"]]
                assert result["report"]["usage"]["resources"]["calls"]["actual"] == 4
                assert len(calls) >= 3
    assert path.read_bytes() == original


@pytest.mark.parametrize("mode", "ok deny tamper lost snapshot prior omit double hold dest drift".split())
def test_operator(tmp_path, mode):
    path = tmp_path/"records.json"
    path.write_text(json.dumps(packet()))
    subprocess.run([sys.executable, "-B", __file__, str(path), mode], check=True, timeout=60)


if __name__ == "__main__":
    exercise(Path(sys.argv[1]), sys.argv[2])
