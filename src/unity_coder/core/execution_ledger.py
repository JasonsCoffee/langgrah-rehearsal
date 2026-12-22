"""Shared admission and publication behind BudgetLedger, on one trusted state root."""
from collections.abc import Callable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
from typing import TYPE_CHECKING

from .ownership import confined_path
from .storage import atomic_write, file_guard

if TYPE_CHECKING:
    from .budget import BudgetLedger

PATH = ".agent/execution-ledger.json"
GUARD = ".agent/execution-ledger.guard"
RESOURCES = ("input", "output", "calls")
LEVELS = ("provider", "project", "milestone", "feature", "contract")
Approval = Callable[[Mapping[str, object]], bool]


def encode(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, allow_nan=False).encode()


def digest(value: object) -> str:
    return sha256(encode(value)).hexdigest()


def _decode(raw: bytes) -> dict:
    doc = json.loads(raw)
    if not isinstance(doc, dict) or type(doc.get("version")) is not int or doc["version"] != 1:
        raise ValueError("Unsupported ledger version")
    if (not isinstance(doc.get("data"), dict) or doc.get("checksum") != digest(doc["data"])
            or not all(isinstance(doc["data"].get(k), dict) for k in ("runs","scopes","grants"))):
        raise ValueError("Corrupt execution ledger")
    return doc["data"]


def inspect_snapshot(path: Path) -> str:
    try:
        raw = path.read_bytes()
        value = json.loads(raw)
        if not isinstance(value, dict):
            return "corrupt"
        if "version" in value and value["version"] != 1:
            return "unsupported"
        if "version" not in value and {"limits", "cycles", "calls"} <= value.keys():
            return "projection" if "shared" in value else "legacy"
        _decode(raw)
        return "current"
    except (ValueError, TypeError, OSError):
        return "corrupt"


def _write(root: Path, book: dict) -> None:
    atomic_write(root, PATH, encode(dict(version=1, data=book, checksum=digest(book))))


def _finish(b: "BudgetLedger", book: dict) -> None:
    pending = book["pending"]
    if pending["run"] != b.run:
        raise ValueError("Another run requires ledger reconciliation")
    target = confined_path(b.root, b.path)
    observed = sha256(target.read_bytes()).hexdigest() if target.exists() else None
    desired = book["runs"][b.run]["state"]
    if observed == pending["before"]:
        atomic_write(b.root, b.path, encode(desired))
    elif observed != digest(desired):
        raise ValueError("Run projection conflicts with transition")
    del book["pending"]
    _write(b.root, book)


@contextmanager
def locked(b: "BudgetLedger", *, recovering: bool = False) -> Iterator[dict]:
    # Caller holds any lease and operation lock. No provider or authorization callbacks here.
    with file_guard(b.root, GUARD), file_guard(b.root, b.guard):
        path = confined_path(b.root, PATH)
        book = _decode(path.read_bytes()) if path.exists() else dict(runs={}, scopes={}, grants={})
        if "pending" in book:
            if not recovering:
                raise ValueError("Interrupted ledger publication requires leased recovery")
            _finish(b, book)
        target = confined_path(b.root, b.path)
        state = json.loads(target.read_bytes()) if target.exists() else {}
        run = book["runs"].get(b.run)
        if not isinstance(state, dict) or "version" in state:
            raise ValueError("Unsupported budget projection")
        if (run and digest(run["state"]) != digest(state)) or (not run and "shared" in state):
            raise ValueError("Missing or mismatched shared accounting records")
        b._book = book
        try:
            yield book
        finally:
            b._book = None


def publish(b: "BudgetLedger", state: dict) -> None:
    book = b._book
    if book is None:
        raise ValueError("Publication requires the ledger guards")
    if b.run not in book["runs"]:
        atomic_write(b.root, b.path, encode(state))
        return
    target = confined_path(b.root, b.path)
    before = sha256(target.read_bytes()).hexdigest() if target.exists() else None
    book.setdefault("transitions", []).append(dict(run=b.run, before=before, after=digest(state)))
    book["runs"][b.run]["state"] = state
    book["pending"] = dict(run=b.run, before=before)
    _write(b.root, book)
    _finish(b, book)


def _amounts(values: Mapping[str, int]) -> None:
    if set(values) != set(RESOURCES) or any(type(v) is not int or v < 0 for v in values.values()):
        raise ValueError("Expected nonnegative input, output and call bounds")


def enroll(b: "BudgetLedger", path: Sequence[str], limits: Mapping[str, dict],
           ceilings: Mapping[str, dict]) -> None:
    if (len(path) != len(LEVELS) or any(not key.startswith(level+"/") or not key.split("/",1)[1]
                                      for key,level in zip(path,LEVELS))):
        raise ValueError("Incomplete accounting path")
    with locked(b) as book:
        state = b._read()
        cycle = state["cycles"].get(str(len(state["cycles"])))
        if not cycle or state.get("stopped"):
            raise ValueError("Active cycle required")
        units = {"unit/"+u for u in cycle["lineages"]}
        if set(limits) != set(path) | units | {"request"} or not set(ceilings) <= set(path):
            raise ValueError("Missing or unknown scope")
        binding = digest([b.run, list(path), limits, ceilings])
        if b.run in book["runs"]:
            if state.get("shared") != binding:
                raise ValueError("Immutable accounting path changed")
            return
        if state["calls"]:
            raise ValueError("Historical calls require explicit migration")
        for key,value in limits.items():
            _amounts(value)
            if key not in path:
                continue
            cap = ceilings.get(key,value)
            _amounts(cap)
            if any(cap[r] < value[r] for r in RESOURCES):
                raise ValueError("Allowance exceeds ceiling")
            parent = list(path[:path.index(key)])
            spec = dict(initial=value, ceiling=cap, parents=parent)
            node = book["scopes"].setdefault(key, dict(spec=spec, allowance=dict(value)))
            if node["spec"] != spec:
                raise ValueError("Inconsistent parent or allocation")
        state["shared"] = binding
        book["runs"][b.run] = dict(path=list(path), units={k[5:]:limits[k] for k in units},
                                   request=limits["request"], state=state)
        check_capacity(book, b.run, state)
        publish(b,state)


def admission_binding(run: str, state: dict, operation: str, request: dict, binding: str) -> str:
    """Bind immutable admission fields after attempt resolution and before publication."""
    if not isinstance(binding, str) or (binding and not binding.strip()):
        raise ValueError("Invalid request binding")
    if binding:
        return binding
    return "direct-v1:" + digest({
        "run": run, "enrollment": state["shared"], "operation": operation,
        "contract": state["cycles"][str(request["version"])]["sha256"], "request": request,
    })


def stored_binding(call: dict) -> str | None:
    binding = call.get("binding")
    return binding if isinstance(binding, str) and binding.strip() else None


def requires_review(state: dict) -> bool:
    """Missing historical evidence must block even before leased recovery."""
    return bool(state.get("blocked") or any(
        call.get("unknown") or ("actual" not in call and stored_binding(call) is None)
        for call in state["calls"].values()
    ))


def usage(call: dict) -> tuple[str, dict]:
    i,o = call.get("actual", call["reserved"])
    kind = "actual" if "actual" in call else ("unknown" if call.get("unknown") else "active")
    return kind, dict(input=i, output=o, calls=int(call.get("outcome") != "not_sent"))


def protection(state: dict) -> dict:
    policy = state.get("final_capacity")
    if not policy or state.get("final_converted"):
        return dict.fromkeys(RESOURCES,0)
    return dict(input=policy["input"],output=policy["output"],calls=1)


def balances(book: dict, key: str) -> dict:
    node = book["scopes"][key]
    rows = {r:dict(allowance=node["allowance"][r], ceiling=node["spec"]["ceiling"][r],
                   actual=0, active=0, unknown=0, protected=0) for r in RESOURCES}
    for run in book["runs"].values():
        if key not in run["path"]:
            continue
        state = run["state"]
        for call in state["calls"].values():
            kind, amounts = usage(call)
            for r in RESOURCES:
                rows[r][kind] += amounts[r]
        for r,n in protection(state).items():
            rows[r]["protected"] += n
    for row in rows.values():
        row["remaining"] = row["allowance"]-row["actual"]-row["active"]-row["unknown"]
        row["spendable"] = row["remaining"]-row["protected"]
    return rows


def unit_usage(run: dict, unit: str) -> tuple[dict, list[dict]]:
    """Descendants cannot spend their common ancestor's allowance independently."""
    state = run["state"]
    lineages = state["cycles"][str(len(state["cycles"]))]["lineages"]
    owners = set(lineages[unit]).intersection(run["units"])
    if not owners:
        raise ValueError("Missing unit allocation")
    cap = {r:min(run["units"][u][r] for u in owners) for r in RESOURCES}
    calls = [c for c in state["calls"].values() if owners.intersection(lineages.get(c["unit"], ()))]
    return cap, calls


def check_capacity(book: dict, run_id: str, state: dict, call: dict | None = None) -> None:
    run = book["runs"][run_id]
    run["state"] = state
    protected = protection(state)
    if any(protected[r] > run["request"][r] for r in RESOURCES):
        raise ValueError("Final protection exceeds request envelope")
    if call:
        uid = call["unit"]
        _, amounts = usage(call)
        if any(amounts[r] > run["request"][r] for r in RESOURCES):
            raise ValueError("Request allocation exceeded")
        if call["role"] == "coder" and amounts["output"] > 50000:
            raise ValueError("Coder output exceeds per-request ceiling")
        if uid is not None:
            cap, calls = unit_usage(run, uid)
            for r in RESOURCES:
                used = sum(usage(c)[1][r] for c in calls)
                if used > cap[r]:
                    raise ValueError("Unit allocation exceeded")
    for key in run["path"]:
        if any(row["spendable"] < 0 for row in balances(book,key).values()):
            raise ValueError("Insufficient shared capacity including mandatory review")


def _proposal(book: dict, request: dict) -> dict:
    key, resource = request["key"], request["resource"]
    prior = book["grants"].get(key)
    if prior:
        if prior["request"] != request:
            raise ValueError("Grant identity changed")
        return prior
    run = book["runs"].get(request["run"])
    if not run:
        raise ValueError("Expected enrolled source")
    source = run["path"][3]
    state = run["state"]
    version = len(state["cycles"])
    changes = {}
    def change(scope: str, delta: int) -> None:
        node = book["scopes"][scope]
        row = balances(book, scope)[resource]
        after = row["allowance"] + delta
        if (row["spendable"] + delta < 0 or after > row["ceiling"]
                or any(after > book["scopes"][p]["allowance"][resource]
                       for p in node["spec"]["parents"] if delta > 0)):
            raise ValueError("Insufficient capacity or parent limit exceeded")
        changes[scope] = dict(before=row["allowance"], after=after, predecessor=node.get("head"))

    if "to" in request:
        dest = book["runs"].get(request["to"])
        if not dest or dest["path"][:3] != run["path"][:3] or dest["path"][3] == source:
            raise ValueError("Expected sibling features")
        change(source, -request["amount"])
        change(dest["path"][3], request["amount"])
    else:
        if book["scopes"][source]["allowance"][resource] != request["old"]:
            raise ValueError("Stale grant")
        change(source, request["new"] - request["old"])
    return dict(request=request, changes=changes, version=version,
                contract=state["cycles"][str(version)]["sha256"], scope=run["path"])


def amend(b: "BudgetLedger", key: str, resource: str, actor: str, authorize: Approval,
          **terms: int | str) -> None:
    if (not all(isinstance(x,str) and x.strip() for x in (key,actor))
            or resource not in RESOURCES):
        raise ValueError("Invalid grant")
    request = dict(run=b.run, key=key, actor=actor, resource=resource, **terms)
    with locked(b) as book:
        proposal = _proposal(book, request)
    if authorize(json.loads(encode(proposal))) is not True:
        raise ValueError("Explicit grant required")
    with locked(b) as book:
        if _proposal(book, request) != proposal:
            raise ValueError("Grant changed during authorization")
        if key in book["grants"]:
            return
        state = b._read()
        for scope, change in proposal["changes"].items():
            node = book["scopes"][scope]
            node["allowance"][resource] = change["after"]
            node["head"] = key
        book["grants"][key] = proposal
        state.setdefault("amendments", []).append(key)
        publish(b, state)


def recover_receipt(b: "BudgetLedger", operation: str, call: dict) -> bool:
    """Read only durable, identity-matched evidence under an exclusive recovery lease."""
    if not call.get("dispatched") or stored_binding(call) is None:
        return False
    name = sha256(operation.encode()).hexdigest()
    path = confined_path(b.root, b.path.rsplit("/", 1)[0] + "/model-calls/" + name + ".json")
    if not path.exists():
        return False
    wire = json.loads(path.read_bytes())
    if (not isinstance(wire, dict) or digest(wire.get("identity")) != call["binding"]
            or "reply" in wire and "failure" in wire):
        raise ValueError("Conflicting dispatch evidence")
    evidence = wire.get("reply", wire.get("failure"))
    if not isinstance(evidence, dict):
        return False
    counts = [evidence.get(k) for k in ("input_tokens","output_tokens")]
    if any(type(n) is not int or n < 0 for n in counts):
        return False
    call.update(actual=counts, outcome="accepted" if "reply" in wire else "rejected",
                evidence=digest(wire))
    return True
