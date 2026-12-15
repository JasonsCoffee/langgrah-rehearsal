"""Trusted operator amendment for a fully settled Antigravity call-limit stop."""
from collections.abc import Callable, Mapping
from hashlib import sha256
import json
from pathlib import Path
from types import MappingProxyType

from .antigravity import AntigravityCoder
from .journal import run_prefix
from .ownership import confined_path
from .storage import atomic_write, file_guard


def _require(valid: bool) -> None:
    if not valid:
        raise ValueError("Unreconciled coder limit stop or invalid authorization")


def _read(root: Path, name: str) -> dict:
    value = json.loads(confined_path(root, name).read_bytes())
    if not isinstance(value, dict):
        raise ValueError("Expected recovery record")
    return value


def _settled(root: Path, client: AntigravityCoder, result: Mapping[str, object]) -> str:
    """Only a whole stopped group with zero usage and no claims can retry."""
    _require(_read(root, "result.json") == result and result["outcome"] == "operational"
             and result["reason"] == "Model transport requires reconciliation"
             and result["contract_version"] == 1)
    executor = _read(root, "executor-v1.json")
    last = executor["steps"][-1]
    stage, operation = last["stage"], last["operation_id"]
    _require(executor["stage"] == "ended" and executor["pending"] is None
             and stage in ("code", "refactor") and last["result"] == result)
    effects = confined_path(root, "services-v1/effects")
    tx = _read(effects, "transaction.json")
    plan = _read(effects, f"code-{operation}.json")
    _require(tx["complete"] is True and tx["operation"] == operation and plan["group"]
             and plan["base"] == result["candidate_revision"] and plan["stage"] == stage)
    rejected = {f"{operation}-{unit}": unit for unit in plan["group"]}
    budget = _read(root, "budget.json")
    _require("stopped" not in budget and rejected.keys() <= budget["calls"].keys())
    paid, receipts = set(), set()
    for op, charge in budget["calls"].items():
        name = sha256(op.encode()).hexdigest() + ".json"
        receipts.add(name)
        wire = _read(root, "model-calls/" + name)
        identity = wire["identity"]
        _require(identity["call_id"] == op and identity["unit_id"] == charge["unit"])
        if op in rejected:
            unit = rejected[op]
            _require(identity["role"] == "coder" and charge["unit"] == unit
                     and charge["actual"] == [0, 0] and "reply" not in wire
                     and wire["failure"] == {"input_tokens": 0, "output_tokens": 0})
            _require(_read(effects, f"worker-{op}.json") == {
                "identity": {"base": plan["base"], "stage": stage, "unit": unit}})
        else:
            reply = wire["reply"]
            _require("failure" not in wire and identity["role"] in ("judge", "coder")
                     and charge["actual"] == [reply["input_tokens"], reply["output_tokens"]])
        if identity["role"] != "coder":
            continue
        _require(client.request_identity().items() <= identity.items())
        if op not in rejected:
            paid.add(name)
            usage = _read(root, "antigravity/usage/" + name)
            _require(usage["operation_id"] == op and charge["actual"] ==
                     [usage["usage"]["input_tokens"], usage["usage"]["output_tokens"]])
            _require(_read(root, "antigravity/claims/" + name) == client.request_identity())
    _require(len(paid) == client.max_calls)
    for folder, expected in (("antigravity/claims", paid), ("antigravity/usage", paid),
                             ("model-calls", receipts)):
        _require({p.name for p in confined_path(root, folder).glob("*.json")} == expected)
    return operation


def extend_coder(client: AntigravityCoder, result: Mapping[str, object], *,
                 new_limit: int, authorization_ref: str,
                 authorize: Callable[[Mapping[str, object]], bool]) -> AntigravityCoder:
    """Under the run lease, validate one extension and return the replacement client.

    The trusted host authenticates the exact grant. No model dispatch, ledger
    reset, binding rewrite or automatic executor restart occurs here.
    """
    run = result.get("run_id")
    if not isinstance(run, str) or not authorization_ref.strip():
        raise ValueError("Missing run or authorization")
    client.validate_run(client.state, run)
    _require(type(new_limit) is int and new_limit > client.max_calls)
    root = confined_path(client.state, run_prefix(run))
    with file_guard(client.state, client.prefix + "/claims.guard"):
        try:
            operation = _settled(root, client, result)
        except (KeyError, TypeError, OSError, IndexError, AttributeError) as exc:
            raise ValueError("Incomplete recovery evidence") from exc
        approved: set[str] = set()
        updated = AntigravityCoder(client.state, run, max_calls=new_limit,
                                   executable=client.executable, session_timeout=client.session_timeout,
                                   authorize=approved.__contains__)
        grant = dict(run_id=run, operation=operation, contract_sha256=result["contract_sha256"],
                     candidate=result["candidate_revision"], authorization_ref=authorization_ref,
                     old_limit=client.max_calls, new_limit=new_limit,
                     old_policy=client.policy_sha256, new_policy=updated.policy_sha256)
        if authorize(MappingProxyType(grant)) is not True:
            raise ValueError("Explicit coder limit amendment required")
        path = client.prefix + "/limit-extension.json"
        if confined_path(client.state, path).exists():
            _require(_read(client.state, path) == grant)
        else:
            atomic_write(client.state, path, json.dumps(grant, sort_keys=True).encode())
        approved.add(updated.policy_sha256)
        return updated

def reconnect_coder(client: AntigravityCoder, run_id: str, *,
                    authorize: Callable[[Mapping[str, object]], bool]) -> AntigravityCoder:
    """Reconstruct the approved client under the lease, without resuming a stage."""
    client.validate_run(client.state, run_id)
    with file_guard(client.state, client.prefix + "/claims.guard"):
        try:
            grant = _read(client.state, client.prefix + "/limit-extension.json")
            limit = grant["new_limit"]
            _require(grant["run_id"] == run_id and grant["old_policy"] == client.policy_sha256
                     and grant["old_limit"] == client.max_calls and type(limit) is int
                     and limit > client.max_calls)
            approved: set[str] = set()
            updated = AntigravityCoder(client.state, run_id, max_calls=limit,
                                       executable=client.executable, session_timeout=client.session_timeout,
                                       authorize=approved.__contains__)
            _require(updated.policy_sha256 == grant["new_policy"])
        except (KeyError, OSError, TypeError) as exc:
            raise ValueError("Missing or invalid extension") from exc
        if authorize(MappingProxyType(grant)) is not True:
            raise ValueError("Explicit coder limit amendment required")
        approved.add(updated.policy_sha256)
        return updated
