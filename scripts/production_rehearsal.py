"""Offline M10 measurements. Run from the trusted framework checkout."""
import argparse
from collections.abc import Callable
import json
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from unity_coder.core.rehearsal import (
    accepted_report, assessment_feature, compare, coverage, inventory, journey, reconcile, require,
)
from unity_coder.core.execution_ledger import digest, encode

PLAN = ROOT / "tests/fixtures/production_rehearsal/protocol.json"


def source_pin() -> str:
    paths = subprocess.check_output(["git", "ls-files", "--cached", "--others",
                                     "--exclude-standard", "-z", "src", "scripts",
                                     "tests", "conftest.py", "pyproject.toml",
                                     "uv.lock", "pnpm-lock.yaml"], cwd=ROOT)
    hashes = {p: sha256((ROOT/p).read_bytes()).hexdigest()
              for p in paths.decode().split("\0") if p}
    return digest([subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT).decode(), hashes])


def protocol() -> dict:
    raw = PLAN.read_bytes().replace(b"\r\n", b"\n")
    require(sha256(raw).hexdigest() == "306e2d12a0a2f337bdab4072d7a1851a2a393d566bdbbde349e84c7f93c463ea", "Protocol drift")
    data = json.loads(raw)
    for name, pin in data["pins"].items():
        require(sha256((ROOT/name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == pin,
                f"Changed protocol input {name}")
    inventory((ROOT/"docs/requirements-traceability.md").read_text(encoding="utf8"))
    return data


REPAIR_REFERENCE_SHA256 = "0d268ba6866c7063f7c4579209c36228b1b5921adc145b1f73116d97bad59ef6"


def _repair_reference() -> dict:
    try:
        raw = PLAN.with_name("repair-reference.json").read_bytes().replace(b"\r\n", b"\n")
    except OSError:
        raise ValueError("Repair reference unavailable") from None
    require(sha256(raw).hexdigest() == REPAIR_REFERENCE_SHA256, "Repair reference drift")
    return json.loads(raw)


def check_repair(repair: dict) -> None:
    """Check a complete lexical experiment, including both sides of every repeat."""
    expected = _repair_reference()
    require(type(repair) is dict, "Missing repair measurements")
    require(repair.get("units") == expected["units"], "Wrong repair units")
    pairs = repair.get("pairs")
    require(type(pairs) is list and len(pairs) == len(expected["pairs"]) == 3,
            "Expected three repair pairs")
    for number, (pair, reference) in enumerate(zip(pairs, expected["pairs"]), 1):
        require(type(pair) is list and len(pair) == 2, f"Invalid repair pair {number}")
        for side, sample, pinned in zip(("broad", "scoped"), pair, reference, strict=True):
            label = f"Repair pair {number} {side}"
            require(type(sample) is dict, f"{label}: invalid sample")
            for field, value in pinned.items():
                actual = sample.get(field)
                require(type(actual) is type(value) and actual == value,
                        f"{label}: invalid {field}")
            require(sample.keys() == pinned.keys(), f"{label}: unexpected fields")
        broad, scoped = pair
        require(all(0 < scoped[k] < broad[k] for k in ("input", "output"))
                and broad["marker"] and not scoped["marker"]
                and broad["version"] == scoped["version"] == 1
                and all(broad[k] == scoped[k] for k in ("original", "result")),
                f"Repair pair {number}: invalid treatment")

    counts = [[pair[side][field] for pair in pairs]
              for side in (0, 1) for field in ("input", "output")]
    spread = max(max(column) - min(column) for column in counts)
    require(type(repair.get("spread")) is int and repair["spread"] == spread == expected["spread"],
            "Wrong repair spread")
    require(repair.keys() == expected.keys(), "Unexpected repair fields")


def measure(out: Path) -> dict:
    import framework_compatibility as reference
    from unity_coder.core import model_calls
    require(Path(model_calls.__file__).resolve() == ROOT/"src/unity_coder/core/model_calls.py",
            "Unexpected runtime")
    candidate = reference.replay(reference.FIXTURE, reference.PIN, out/"cases")
    sys.path.insert(0, str(ROOT/"tests"))
    from test_contracts import bundle
    from worker_context_probe import measure as repair
    fixture = out/"repair"
    fixture.mkdir()
    job = bundle.__wrapped__(fixture)
    samples = [[repair(job, False), repair(job, True)] for _ in range(3)]
    measurements = dict(pairs=samples, units="lexical-v1", spread=0)
    check_repair(measurements)
    return dict(candidate=candidate, repair=measurements)


def offline(event: str, args: tuple) -> None:
    if event in ("socket.connect", "socket.getaddrinfo", "socket.sendto"):
        raise PermissionError("No network during rehearsal measurement")


HistoryReader = Callable[[str], object]


def _history(reader: HistoryReader, key: str) -> object:
    """The host authenticates originals under current read rights on every call."""
    try:
        value = reader(key)
        require(value is not None, f"Missing evidence for {key}")
        return json.loads(json.dumps(value, allow_nan=False))
    except (KeyError, OSError, ValueError, TypeError) as exc:
        raise ValueError(f"Cannot inspect {key}") from exc


def _successors(record: dict, reader: HistoryReader) -> None:
    proof = record["proof"]
    for key in ("before", "resumed"):
        require(_history(reader, key) == record[key], f"Changed restart evidence: {key}")
    ledger = _history(reader, "ledger")
    require(isinstance(ledger, dict), "Missing feature ledger")
    steps = ledger["handoffs"]
    require(isinstance(steps, list) and 0 < len(steps) < proof["contract_version"],
            "Invalid handoff count")
    origin = record["before"]["run"]
    target = proof["run_id"]
    links = []
    path = steps[-1]["path"]
    seen = set()
    for step in reversed(steps):
        if target == origin:
            break
        key = "revision/" + target
        link = _history(reader, key)
        require(isinstance(link, dict), f"Missing {key}")
        version = link["version"]
        require(type(version) is int and version > 1, f"Invalid version at {key}")
        sources = step["sources"]
        require(step["target"] == target == link["target"] and step["path"] == path
                and path[1] == link["project"] and path[3] == link["feature"]
                and step["actor"] and link["handoff"] == digest(step)
                and isinstance(sources, list) and len(sources) == len(set(sources)) and target not in sources
                and link["source"] in sources and not seen.intersection(sources)
                and step["contracts"][str(version)]["sha256"] == link["contract"]
                and step["contracts"][str(version-1)]["sha256"] == link["previous"],
                f"Unproven handoff at {key}")
        require(_history(reader, "snapshot/" + target) == link["snapshot"],
                f"Changed dependency snapshot at {key}")
        seen.update(sources)
        links.append(link)
        target = link["source"]
    require(links and target == origin, "Missing restart predecessor")
    record["lineage"] = links[::-1]
    if path[3] != "feature/" + proof["change"]:
        record["feature_binding"] = _history(reader, "trace/" + proof["run_id"])
    journey(record)

    entries = {}
    for entry in ledger["entries"]:
        run, op = entry["run"], entry["operation"]
        require((run, op) not in entries and entry["feature"] == path[3],
                "Duplicate or foreign feature charge")
        entries[run, op] = entry
        if entry["status"] == "actual":
            require(_history(reader, f"receipt/{run}/{op}") == digest(entry),
                    f"Changed usage receipt for {run}/{op}")
    first = links[-1]
    for op in record["before"]["settled"]:
        entry = entries.get((origin, op))
        require(entry and entry["contract"] == first["previous"]
                and entry["version"] == first["version"] - 1 and entry["status"] == "actual",
                f"Unproven restart operation {op}")
    record["ledger_digest"] = digest(ledger)


def reopen(config: dict, archive: str, repository: Path, checkpoints: dict, *,
           resolve_history: HistoryReader | None = None) -> dict:
    """Use the trusted history and local ref readers. Never request another transfer."""
    from unity_coder.controlled_delivery import destination, observe
    from unity_coder.core.production_retention import identity
    from unity_coder.delivery_planning import Session

    session = Session(**config)
    history = session.perform("history", pin=archive)
    proof = history["proof"]
    require(proof == session.record("verify.json") and proof["pin"] ==
            identity({k: v for k, v in proof.items() if k != "pin"}), "Different Verify proof")
    for name in ("review", "provider", "tool"):
        path = f"playable/{name}.json"
        require(history["inventory"][path] == proof["inputs"][path], "Archive input mismatch")
    require(identity(proof["playable"]) == proof["inputs"]["playable/review.json"],
            "Different playable")
    receipt = session.record("transfer.json")
    require(receipt == session.record("intent.json") and receipt["operation"] == identity({
        k: v for k, v in receipt.items() if k not in ("operation", "witness")}), "Receipt mismatch")
    ref = receipt["ref"]
    require(destination(repository, ref, receipt["base"], proof["completion"])
            == receipt["destination"], "Foreign destination")
    record = dict(checkpoints, archive=archive, proof=proof, transfers=[receipt],
                  observed=list(observe(repository, ref, receipt["witness"])))
    require(not {"ledger_digest", "lineage", "feature_binding"}.intersection(checkpoints),
            "Supply original checkpoints only")
    if record["before"]["run"] != proof["run_id"]:
        require(resolve_history is not None, "Missing successor reader")
        try:
            _successors(record, resolve_history)
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("Malformed successor evidence") from exc
    journey(record)
    return record


def _check_matrix(rows: dict, seals: dict[str, str], records: dict, outcomes: dict,
                  current: dict | None = None) -> None:
    """Report only trusted matrix IDs, including claims depending on a changed row."""
    affected = set()
    for key, row in rows.items():
        try:
            changed = key in seals and (key not in records or digest(records[key]) != seals[key])
        except (TypeError, ValueError):
            changed = True
        if (changed or (current is not None and current.get(key) != outcomes.get(key))
                or affected.intersection(row["needs"])):
            affected.add(key)
    require(not affected and seals.keys() == records.keys(),
            "Assessment evidence changed or unavailable: " + ", ".join(sorted(affected)))


def assess(record: dict, measurements: dict, records: dict, reports: list[dict],
           resolve: Callable[[str], bytes | None], excluded: Callable[[str], bool],
           decision: Callable[[str], bool], *,
           refresh: Callable[[], dict] | None = None) -> dict:
    """Operator API for trusted, re-opened records and authenticated owner callbacks."""
    def measurement_pin() -> str:
        try:
            return digest(measurements)
        except (ValueError, TypeError):
            raise ValueError("Invalid measurement encoding") from None

    measured = measurement_pin()
    snapshot = json.loads(json.dumps(records, allow_nan=False))
    seals = {key: digest(item) for key, item in snapshot.items()}
    original = digest(record)
    cross_run = record["before"]["run"] != record["proof"]["run_id"]

    def recheck() -> None:
        if cross_run:
            require(refresh is not None and digest(refresh()) == original == digest(record),
                    "Successor evidence changed")
            require(len(reports) == 1 and digest(reports[0]) == record["ledger_digest"],
                    "Changed accounting snapshot")

    recheck()
    data = protocol()
    candidate = source_pin()
    require(measurements["source"] == candidate and measurements["reference"] == data["reference"],
            "Wrong measurement")
    check_repair(measurements.get("repair"))
    expected = dict(simulated=data["expected"], provider_receipts=None, missing=[])
    comparison = compare(expected, expected, data)
    require(encode(measurements.get("compatibility")) == encode(comparison), "Invalid pairs")
    proof = record["proof"]
    require(proof["playable"]["live"] is True and proof["judge"]
            and set(proof["decisions"]) == {"behavior", "visual"}, "Unreviewed feature")
    feature = assessment_feature(record)
    costs = reconcile(reports, {feature})
    require(any(e["run"] == proof["run_id"] and e["contract"] == proof["contract"]
                and e["feature"] == feature for e in costs["entries"]),
            "Missing measured contract")
    rows = inventory((ROOT/"docs/requirements-traceability.md").read_text(encoding="utf8"))

    def authorized(key: str) -> bool:
        try:
            return excluded(key) is True
        except (OSError, KeyError, ValueError):
            return False

    def evaluate() -> dict:
        return coverage(rows, snapshot, candidate, resolve, authorized)

    outcomes = evaluate()
    report = dict(candidate=candidate, rows=outcomes, evidence=digest(snapshot),
                  measurements=measured, completion=journey(record),
                  lineage=digest(record), receipts=digest(reports), usage=costs)
    recheck()
    pin = digest(report)

    def revalidate_evidence() -> None:
        _check_matrix(rows, seals, records, outcomes)
        _check_matrix(rows, seals, records, outcomes, evaluate())
        require(measurement_pin() == measured, "Measurements changed during review")

    def request_decision(proposed: str) -> bool:
        revalidate_evidence()
        require(digest(report) == proposed == pin, "Assessment changed before decision")
        return decision(pin)

    ready = costs["cost_per_feature"] is not None and accepted_report(report, request_decision)
    if ready:
        recheck()
        revalidate_evidence()
        require(digest(report) == pin, "Assessment changed during decision")
    return dict(report=report, pin=pin, accepted=ready)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["pin", "compare"])
    parser.add_argument("--pin")
    parser.add_argument("--reference", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    sys.addaudithook(offline)
    data = protocol()
    pin = source_pin()
    if args.command == "pin":
        print(pin)
        return
    require(args.pin == pin, "Candidate drift")
    require(args.reference and args.output, "Supply reference checkout and new output")
    ref, out = args.reference.resolve(), args.output.resolve()
    require(not out.is_relative_to(ROOT) and not out.is_relative_to(ref), "Private output required")
    require(not subprocess.check_output(["git", "--no-optional-locks", "status", "--porcelain"],
                                        cwd=ref), "Dirty reference")
    out.mkdir(mode=0o700)
    before = subprocess.check_output([sys.executable, "-B", str(ROOT/"scripts/framework_compatibility.py"),
                                      data["reference"], str(out/"original")], cwd=ref)
    result = measure(out)
    paired = compare(json.loads(before), result["candidate"], data)
    require(protocol() == data and source_pin() == pin, "Inputs changed during replay")
    report = dict(source=pin, reference=data["reference"], compatibility=paired, repair=result["repair"])
    (out/"measurement.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    print(digest(report))


if __name__ == "__main__":
    main()
