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


def _settled(root: Path, client: AntigravityCoder, result: Mapping[str, object],
             history: list[dict]) -> str:
    """Only a whole stopped group with zero usage and no claims can retry."""
    _require(_read(root, "result.json") == result and result["outcome"] == "operational"
             and result["reason"] == "Model transport requires reconciliation"
             and type(result["contract_version"]) is int and result["contract_version"] >= 1)
    version = result["contract_version"]
    executor = _read(root, f"executor-v{version}.json")
    last = executor["steps"][-1]
    stage, operation = last["stage"], last["operation_id"]
    _require(executor["stage"] == "ended" and executor["pending"] is None
             and stage in ("code", "refactor") and last["result"] == result)
    effects = confined_path(root, f"services-v{version}/effects")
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
        historical = any(op.startswith(g["operation"]+"-") and
                         identity.get("backend_policy_sha256") == g["old_policy"] for g in history)
        failed = op in rejected or (historical and "failure" in wire)
        if failed:
            unit = charge["unit"] if historical else rejected[op]
            _require(identity["role"] == "coder" and charge["unit"] == unit
                     and charge["actual"] == [0, 0] and "reply" not in wire
                     and wire["failure"] == {"input_tokens": 0, "output_tokens": 0})
            if not historical:
                _require(_read(effects, f"worker-{op}.json") == {
                    "identity": {"base": plan["base"], "stage": stage, "unit": unit}})
        else:
            reply = wire["reply"]
            _require("failure" not in wire and identity["role"] in ("judge", "coder")
                     and charge["actual"] == [reply["input_tokens"], reply["output_tokens"]])
        if identity["role"] != "coder":
            continue
        policy = identity["backend_policy_sha256"]
        _require(policy == client.policy_sha256 or
                 (op not in rejected and any(policy == g["old_policy"] for g in history)))
        expected_identity = dict(client.request_identity(), backend_policy_sha256=policy)
        _require(expected_identity.items() <= identity.items())
        if not failed:
            paid.add(name)
            usage = _read(root, "antigravity/usage/" + name)
            _require(usage["operation_id"] == op and charge["actual"] ==
                     [usage["usage"]["input_tokens"], usage["usage"]["output_tokens"]])
            _require(_read(root, "antigravity/claims/" + name) == expected_identity)
    _require(len(paid) == client.max_calls)
    for folder, expected in (("antigravity/claims", paid), ("antigravity/usage", paid),
                             ("model-calls", receipts)):
        _require({p.name for p in confined_path(root, folder).glob("*.json")} == expected)
    return operation


def _client(base: AntigravityCoder, run: str, limit: int) -> AntigravityCoder:
    _require(type(limit) is int and limit > 0)
    approved: set[str] = set()
    updated = AntigravityCoder(base.state, run, max_calls=limit, executable=base.executable,
                               session_timeout=base.session_timeout, authorize=approved.__contains__)
    approved.add(updated.policy_sha256)
    return updated


def _name(index: int) -> str:
    return "limit-extension" + (f"-{index}" if index > 1 else "") + ".json"


def _history(client: AntigravityCoder, run: str, authorize: Callable) -> list[dict]:
    folder = confined_path(client.state, client.prefix)
    history: list[dict] = []
    try:
        count = len(list(folder.glob("limit-extension*.json")))
        for index in range(1, count+1):
            grant = _read(folder, _name(index))
            old, new = grant["old_limit"], grant["new_limit"]
            _require(grant["run_id"] == run and grant["authorization_ref"].strip()
                     and grant["old_policy"] == _client(client, run, old).policy_sha256
                     and grant["new_policy"] == _client(client, run, new).policy_sha256
                     and new > old and (not history or history[-1]["new_limit"] == old)
                     and authorize(MappingProxyType(grant)) is True)
            history.append(grant)
    except (KeyError, OSError, TypeError, AttributeError) as exc:
        raise ValueError("Invalid extension history") from exc
    return history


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
    with file_guard(client.state, client.prefix + "/claims/claims.guard"):
        history = _history(client, run, authorize)
        for prior in history:
            if prior["old_policy"] == client.policy_sha256:
                _require(prior["new_limit"] == new_limit and prior["authorization_ref"] == authorization_ref
                         and prior["contract_sha256"] == result["contract_sha256"]
                         and prior["candidate"] == result["candidate_revision"])
                return _client(client, run, history[-1]["new_limit"])
        _require(not history or history[-1]["new_policy"] == client.policy_sha256)
        try:
            operation = _settled(root, client, result, history)
        except (KeyError, TypeError, OSError, IndexError, AttributeError) as exc:
            raise ValueError("Incomplete recovery evidence") from exc
        updated = _client(client, run, new_limit)
        grant = dict(run_id=run, operation=operation, contract_sha256=result["contract_sha256"],
                     candidate=result["candidate_revision"], authorization_ref=authorization_ref,
                     old_limit=client.max_calls, new_limit=new_limit,
                     old_policy=client.policy_sha256, new_policy=updated.policy_sha256)
        _require(authorize(MappingProxyType(grant)) is True)
        path = client.prefix + "/" + _name(len(history)+1)
        atomic_write(client.state, path, json.dumps(grant, sort_keys=True).encode())
        return updated


def reconnect_coder(client: AntigravityCoder, run_id: str, *,
                    authorize: Callable[[Mapping[str, object]], bool]) -> AntigravityCoder:
    """Reauthorize the complete chain from the original policy without starting work."""
    client.validate_run(client.state, run_id)
    with file_guard(client.state, client.prefix + "/claims/claims.guard"):
        history = _history(client, run_id, authorize)
        _require(bool(history) and history[0]["old_policy"] == client.policy_sha256)
        return _client(client, run_id, history[-1]["new_limit"])
