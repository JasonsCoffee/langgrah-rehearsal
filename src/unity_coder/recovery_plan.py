"""Read-only allocation advice for an operator after a settled coding overrun."""
import argparse
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
from typing import Sequence

from .core.coding_workers import StageTokenBudgets
from .core.journal import run_prefix
from .core.ownership import confined_path


def _require(condition: bool) -> None:
    if not condition:
        raise ValueError("Inconsistent or unsettled coding stop")


def _amounts(values: object, size: int) -> list[int]:
    if (not isinstance(values, list) or len(values) != size
            or any(type(v) is not int or v < 0 for v in values)):
        raise ValueError("Invalid budget amounts")
    return values


def plan(state_root: Path, run_id: str, *, coder_limit: int, judge_limit: int,
         parallel_coders: int) -> dict[str, object]:
    """Calculate a single-cycle estimate. Never authorize or dispatch a replacement."""
    try:
        return _inspect(confined_path(state_root, run_prefix(run_id)), run_id,
                        coder_limit, judge_limit, parallel_coders)
    except (KeyError, OSError, TypeError, AttributeError, IndexError, json.JSONDecodeError):
        raise ValueError("Missing or malformed recovery evidence") from None


def _inspect(root: Path, run_id: str, coder_limit: int, judge_limit: int,
             parallel: int) -> dict[str, object]:
    hashes = {}

    def read(name: str) -> dict:
        raw = confined_path(root, name).read_bytes()
        hashes[name] = sha256(raw).hexdigest()
        obj = json.loads(raw)
        _require(isinstance(obj, dict))
        return obj

    _require(all(type(n) is int and n > 0 for n in (coder_limit, judge_limit, parallel)))
    result = read("result.json")
    executor = read("executor-v1.json")
    invocation = read("invocation.json")
    budget = read("budget.json")
    _require(result["outcome"] == "operational" and executor["stage"] == "ended"
             and executor["pending"] is None and "stopped" not in budget)
    last = executor["steps"][-1]
    _require(last["result"] == result and last["stage"] in ("code", "refactor"))
    _require(set(budget["cycles"]) == {"1"})
    cycle = budget["cycles"]["1"]
    for record in (result, executor, invocation):
        _require(record["run_id"] == run_id and record["contract_version"] == 1
                 and record["contract_sha256"] == cycle["sha256"])

    inputs, outputs, _, _ = _amounts(budget["limits"], 4)
    remaining = dict(input=inputs, output=outputs, coder=coder_limit, judge=judge_limit)
    overruns = {}
    expected = set()
    coder_input = judge_input = judge_output = 0
    test_units = set()
    coder_units = set()
    for op, charge in budget["calls"].items():
        name = sha256(op.encode()).hexdigest() + ".json"
        expected.add(name)
        wire = read("model-calls/" + name)
        identity = wire["identity"]
        role = identity["role"]
        unit = charge["unit"]
        _require(role in ("coder", "judge") and charge["version"] == 1
                 and unit in cycle["lineages"] and identity["unit_id"] == unit
                 and identity["call_id"] == op)
        reserved_in, reserved_out = _amounts(charge["reserved"], 2)
        actual_in, actual_out = _amounts(charge["actual"], 2)
        _require(reserved_out == identity["output_limit"] and actual_in <= reserved_in)
        _require(("failure" in wire) != ("reply" in wire))
        receipt = wire["failure"] if "failure" in wire else wire["reply"]
        _require(_amounts([receipt["input_tokens"], receipt["output_tokens"]], 2)
                 == charge["actual"])
        if "failure" in wire:
            _require(role == "coder" and op == last["operation_id"] + "-" + unit
                     and actual_out > reserved_out)
            _require(receipt.get("failure_kind", "allocation_overrun") == "allocation_overrun")
            overruns[op] = actual_out
        else:
            _require(actual_out <= reserved_out)
        if role == "coder":
            coder_input = max(coder_input, reserved_in)
            coder_units.add(unit)
        else:
            judge_input = max(judge_input, reserved_in)
            judge_output = max(judge_output, reserved_out)
            if op.endswith("-prepare-review-" + unit):
                test_units.add(unit)
        remaining[role] -= 1
        remaining["input"] -= actual_in
        remaining["output"] -= actual_out

    _require(bool(overruns) and expected == {p.name for p in
             confined_path(root, "model-calls").glob("*.json")})
    # Allow up to twice the observed peak, rounded to a 4 Ki-token block.
    # Do not squeeze a concurrent wave down to the already failed allowance.
    peak = max(overruns.values())
    suggested = ((2 * peak + 4095) // 4096) * 4096
    _require(len(coder_units) == parallel and not coder_units.intersection(test_units))
    stages = StageTokenBudgets.for_frozen_run(
        implementers=parallel, test_units=len(test_units), remaining=remaining,
        coder_output=suggested, judge_output=judge_output)
    if remaining["input"] < 2 * parallel * coder_input + (len(test_units) + 1) * judge_input:
        raise ValueError("Insufficient estimated input allowance")
    # Detect a concurrent resume or receipt change during inspection.
    for path, digest in hashes.items():
        _require(sha256(confined_path(root, path).read_bytes()).hexdigest() == digest)
    return dict(run_id=run_id, contract_sha256=result["contract_sha256"],
                candidate_revision=result["candidate_revision"], remaining=remaining,
                overruns=overruns, suggested_coder_output=suggested, parallel_coders=parallel,
                evidence_sha256=sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest(),
                stage_budgets=asdict(stages), advisory_only=True)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state-root", type=Path, required=True)
    parser.add_argument("--run-id", required=True)
    for flag in ("--coder-limit", "--judge-limit", "--parallel-coders"):
        parser.add_argument(flag, type=int, required=True)
    args = parser.parse_args(argv)
    try:
        report = plan(**vars(args))
    except ValueError:
        parser.exit(2, "No allocation proposal. Check stop identity, receipts and remaining limits.\n")
    print(json.dumps(report, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
