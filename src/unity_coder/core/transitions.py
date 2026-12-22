"""Private decision evidence linking a stopped operation to one successor."""
from hashlib import sha256
import json
from pathlib import Path

from .contracts import Contract, _unique_object
from .execution_ledger import digest, encode
from .ownership import confined_path
from .storage import atomic_write

STAGES = ("prepare", "red", "code", "verify", "refactor", "final_verify", "review", "finalize", "repair", "rework")
TRANSITIONS = {"prepare": {"prepare", "red"}, "red": {"prepare", "code"}, "code": {"code", "verify"},
               "verify": {"code", "refactor"}, "refactor": {"final_verify"},
               "final_verify": {"code", "review"}, "review": set(), "finalize": set(), "repair":{"code"}, "rework":set()}


REVIEW_STAGES = {"implementation": "repair", "contract": "rework", "accept": "finalize"}


def archive_name(version: int, index: int) -> str:
    # Keep existing first-cycle references. Later cycles reuse step numbers.
    directory = "resumed-results/" if version == 1 else f"resumed-results/v{version}/"
    return directory + f"step{index}.json"


def _receipt_name(step: dict) -> str:
    return "transitions/" + step["operation_id"] + ".json"


def _binding(step: dict, successor: str) -> dict:
    result = step["result"]
    return dict(format_version=1, run=result["run_id"], contract=result["contract_sha256"],
                version=result["contract_version"], operation=step["operation_id"],
                candidate=result.get("candidate_revision"), result=digest(result), successor=successor)


def _review_matches(record: dict, step: dict, successor: str) -> bool:
    result = step["result"]
    request = record["request"]
    return (step["stage"] == "review" and bool(record.get("reviewer"))
            and bool(result.get("candidate_revision"))
            and record.get("contract_version", result["contract_version"]) == result["contract_version"]
            and bool(record.get("findings")) == (successor != "finalize")
            and REVIEW_STAGES.get(record.get("decision")) == successor
            and record.get("action", successor) == successor
            and record.get("candidate_revision") == result["candidate_revision"]
            and record.get("evidence_refs") == result["evidence_refs"]
            and all(request.get(key) == result[key] for key in
                    ("run_id", "contract_sha256", "contract_version", "candidate_revision")))


def issue(root: Path, prefix: str, state: dict, successor: str, *,
          review: dict | None = None, bounded: bool = False) -> None:
    """Called under the executor guard only after explicit host or human authorization."""
    step = state["steps"][-1]
    record = _binding(step, successor)
    folder = confined_path(root, prefix)
    if review is not None:
        if not _review_matches(review, step, successor):
            raise ValueError("Review and stopped candidate differ")
        _check_hashes(folder, review.get("evidence_hashes", {}))
        record.update(kind="review", decision=review)
    elif bounded:
        proof = _proof(folder, record)
        _check_hashes(folder, proof["evidence"])
        record.update(kind="operational", decision=proof)
    else:
        record.update(kind="host", decision="reconciled")
    name = prefix + "/" + _receipt_name(step)
    target = confined_path(root, name)
    if target.exists():
        if json.loads(target.read_bytes()) != record:
            raise ValueError("Conflicting transition decision")
    else:
        atomic_write(root, name, json.dumps(record, sort_keys=True).encode())
    step["transition"] = digest(record)
    state.update(stage=successor, pending=None, retire_result=step["result"])


def _proof(folder: Path, binding: dict) -> dict:
    token = digest([binding["contract"], binding["operation"]])
    proof = json.loads(confined_path(folder, f"reconciled/{token}.json").read_bytes())
    if (not proof["actor"] or not proof["evidence"]
            or any(proof[k] != v for k, v in binding.items() if k != "successor")):
        raise ValueError("Operational decision does not cover this stop")
    return proof


def _decision(folder: Path, step: dict, successor: str, current: bool) -> None:
    binding = _binding(step, successor)
    receipt = json.loads(confined_path(folder, _receipt_name(step)).read_bytes())
    if digest(receipt) != step["transition"] or any(receipt[k] != v for k, v in binding.items()):
        raise ValueError("Transition decision changed")
    kind, decision = receipt["kind"], receipt["decision"]
    if step["result"]["outcome"] == "awaiting_human_review":
        if kind != "review" or not _review_matches(decision, step, successor):
            raise ValueError("Mismatched review")
        if current:
            live = json.loads(confined_path(folder, "review.json").read_bytes())
            if live != decision:
                raise ValueError("Review changed after authorization")
            _check_hashes(folder, decision.get("evidence_hashes", {}))
    elif step["result"]["outcome"] == "operational" and successor == step["stage"]:
        if kind == "host" and decision == "reconciled":
            return
        if kind != "operational" or decision != _proof(folder, binding):
            raise ValueError("Missing operational authority")
        if current:
            _check_hashes(folder, decision["evidence"])
    else:
        raise ValueError("Terminal outcome cannot resume")


def _check_hashes(folder: Path, hashes: dict) -> None:
    # Private records are relative to the state root containing .agent/runs/<run>.
    if not hashes:
        return
    if folder.parent.name != "runs" or folder.parent.parent.name != ".agent":
        raise ValueError("Expected the original private state layout")
    for name, expected in hashes.items():
        if sha256(confined_path(folder.parents[2], name).read_bytes()).hexdigest() != expected:
            raise ValueError("Decision evidence changed")


class ArchiveConflict(ValueError):
    """The stopped result cannot be reconciled with its archive."""


def _archive_present(folder: Path, version: int, index: int, result: dict) -> bool:
    """A missing archive is allowed before retirement. An existing one must agree."""
    try:
        name = archive_name(version, index)
        path = confined_path(folder, name)
        try:
            (folder / name).lstat()
        except FileNotFoundError:
            return False
        archived = json.loads(path.read_bytes(), object_pairs_hook=_unique_object)
        if encode(archived) != encode(result):
            raise ValueError("Different result")
    except (OSError, ValueError, RuntimeError) as exc:
        raise ArchiveConflict("Reconcile the stopped result and archive") from exc
    return True


def validate_transitions(folder: Path, state: dict) -> None:
    """Check stopped and retired results, including the interval after marker clearance."""
    steps = state["steps"]
    for index, step in enumerate(steps, 1):
        current = index == len(steps)
        successor = state["stage"] if current else steps[index]["stage"]
        stopped = step["next_stage"] == "ended"
        if "transition" in step and (not stopped or successor == "ended"):
            raise ValueError("Misplaced decision")
        if not stopped:
            continue
        previous = step["result"]
        archived = _archive_present(folder, state["contract_version"], index, previous)
        if successor == "ended":
            continue
        _decision(folder, step, successor, current)
        retiring = current and "retire_result" in state
        if not archived and not retiring:
            raise ValueError("Missing archive after retirement")
        if not current:
            continue
        active = confined_path(folder, "result.json")
        if retiring:
            if state["pending"] is not None or state["retire_result"] != previous:
                raise ValueError("Invalid retirement intent")
            if active.exists():
                if json.loads(active.read_bytes()) != previous:
                    raise ValueError("Active result changed")
            elif not archived:
                raise ValueError("Missing retirement evidence")
        elif active.exists():
            # A pending successor may already have published its own terminal receipt.
            result = json.loads(active.read_bytes())
            if (not state["pending"] or result == previous or
                    any(result[k] != previous[k] for k in
                        ("format_version", "run_id", "contract_version", "contract_sha256"))):
                raise ValueError("Unexpected result after retirement")


def classify(state: dict, folder: Path, run: str, contract: Contract) -> str:
    """Classify a snapshot without permissions, callbacks or status publication."""
    try:
        version = state["format_version"]
        if type(version) is not int:
            return "corrupt"
        if version != 1:
            return "archival" if version == 0 else "unsupported"
        if (type(state["contract_version"]) is not int or state["run_id"] != run or state["contract_sha256"] != contract.sha256
                or state["contract_version"] != contract.contract_version):
            return "mismatch"
        expected = "prepare"
        steps = state["steps"]
        if not isinstance(steps, list):
            return "corrupt"
        for i, step in enumerate(steps, 1):
            stage = step["stage"]
            if stage not in STAGES or step["operation_id"] != f"v{contract.contract_version}-step{i}-{stage}":
                return "corrupt"
            if stage != expected and expected != "ended":
                return "corrupt"
            expected = step["next_stage"]
            if expected == "ended":
                result = step["result"]
                if (result["format_version"] != 1 or result["run_id"] != run or result["contract_sha256"] != contract.sha256
                        or result["contract_version"] != contract.contract_version):
                    return "mismatch"
            elif expected not in TRANSITIONS[stage] or step["result"] is not None:
                return "corrupt"
        current = state["stage"]
        if current not in (*STAGES, "ended"):
            return "corrupt"
        if current != expected and expected != "ended":
            return "corrupt"
        if "retire_result" in state and (expected != "ended" or current == "ended"
                                         or state["retire_result"] != steps[-1]["result"]):
            return "corrupt"
        if state["pending"] is not None and (current == "ended" or
                state["pending"] != f"v{contract.contract_version}-step{len(steps)+1}-{current}"):
            return "corrupt"
        if current != "ended" and state["pending"] is None and "retire_result" not in state:
            if confined_path(folder, "result.json").exists():
                return "corrupt"
        validate_transitions(folder, state)
        return "current"
    except ArchiveConflict:
        return "archive-conflict"
    except (KeyError, TypeError, ValueError, OSError, AttributeError, IndexError):
        return "corrupt"
