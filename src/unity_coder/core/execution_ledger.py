"""Shared admission and publication behind BudgetLedger, on one trusted state root."""
from collections.abc import Callable, Iterator, Mapping, Sequence
from contextlib import contextmanager
from hashlib import sha256
import json
import time
import re
from pathlib import Path
from typing import TYPE_CHECKING

from .ownership import confined_path
from .storage import atomic_write, file_guard

if TYPE_CHECKING:
    from .budget import BudgetLedger
    from .lifecycle import RunLease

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
    if not isinstance(doc, dict) or type(doc.get("version")) is not int or doc["version"] not in (1, 2, 3):
        raise ValueError("Unsupported ledger version")
    if (not isinstance(doc.get("data"), dict) or doc.get("checksum") != digest(doc["data"])
            or not all(isinstance(doc["data"].get(k), dict) for k in ("runs","scopes","grants"))):
        raise ValueError("Corrupt execution ledger")
    book = doc["data"]
    if doc["version"] >= 2:
        if not isinstance(book.get("handoffs"), list) or not book["handoffs"]:
            raise ValueError("Missing successor history")
        if (doc["version"] == 3) != any("settled" in p for p in book["handoffs"]):
            raise ValueError("Unexpected review history")
        for plan in book["handoffs"]:
            if "settled" in plan:
                source = _check_review(book, plan["sources"], plan["actor"], plan["settled"])
                if digest(book["runs"][source]["state"]) != plan["retired"][source]["state"]:
                    raise ValueError("Changed retired review")
            target = book["runs"].get(plan["target"])
            if (not target or target["state"].get("handoff") != digest(plan)
                    or target["state"].get("final_capacity") != plan["final"]):
                raise ValueError("Conflicting successor policy")
    elif "handoffs" in book or any("handoff" in r["state"] for r in book["runs"].values()):
        raise ValueError("Unexpected successor history")
    return book


def inspect_snapshot(path: Path) -> str:
    try:
        raw = path.read_bytes()
        value = json.loads(raw)
        if not isinstance(value, dict):
            return "corrupt"
        if "version" in value and value["version"] not in (1, 2, 3):
            return "unsupported"
        if "version" not in value and {"limits", "cycles", "calls"} <= value.keys():
            return "projection" if "shared" in value else "legacy"
        _decode(raw)
        return "current"
    except (ValueError, TypeError, OSError):
        return "corrupt"


def _write(root: Path, book: dict) -> None:
    version = 2 if book.get("handoffs") else 1
    if any("settled" in p for p in book.get("handoffs", ())):
        version = 3
    atomic_write(root, PATH, encode(dict(version=version, data=book, checksum=digest(book))))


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
            if book.get("handoffs"):
                _mirrors(b.root, book, pending=b.run)
            _finish(b, book)
        target = confined_path(b.root, b.path)
        state = json.loads(target.read_bytes()) if target.exists() else {}
        run = book["runs"].get(b.run)
        if not isinstance(state, dict) or "version" in state:
            raise ValueError("Unsupported budget projection")
        if (run and digest(run["state"]) != digest(state)) or (not run and "shared" in state):
            raise ValueError("Missing or mismatched shared accounting records")
        if book.get("handoffs"):
            _mirrors(b.root, book)
            if recovering:
                require_current(book, b.run)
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
    if b.run in _retired(book):
        raise ValueError("Superseded accounting is read-only")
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
        if book.get("handoffs") and list(path) != book["handoffs"][-1]["path"]:
            raise ValueError("Exclusive path already reconciled")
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


def _retired(book: dict) -> set[str]:
    return {source for entry in book.get("handoffs", ()) for source in entry["sources"]}


def require_current(book: dict, run: str) -> None:
    if book.get("handoffs") and run != book["handoffs"][-1]["target"]:
        raise ValueError("Only the approved successor may spend")


def _mirrors(root: Path, book: dict, *, pending: str | None = None) -> None:
    from .journal import run_prefix
    for name, run in book["runs"].items():
        if name == pending:
            continue  # _finish verifies both possible target images.
        path = confined_path(root, run_prefix(name) + "/budget.json")
        if not path.is_file() or digest(json.loads(path.read_bytes())) != digest(run["state"]):
            raise ValueError("Missing or inconsistent run projection")


def _counts(book: dict) -> dict[str, int]:
    counts = dict(coder=0, judge=0)
    for run in book["runs"].values():
        for call in run["state"]["calls"].values():
            if call.get("role") not in counts or not stored_binding(call):
                raise ValueError("Unattributed spending history")
            counts[call["role"]] += usage(call)[1]["calls"]
    return counts


def roles(book: dict) -> dict:
    if not book.get("handoffs"):
        return {}
    plan = book["handoffs"][-1]
    state = book["runs"][plan["target"]]["state"]
    rows = {}
    for role, actual in _counts(book).items():
        left = plan[role] - actual
        reserved = protection(state)["calls"] if role == "judge" else 0
        rows[role] = dict(limit=plan[role], used=actual, remaining=left,
                          protected=reserved, spendable=left-reserved)
    return rows


def _resolve_review(b: "BudgetLedger", sources: list[str]) -> dict | None:
    """Only the trusted installation can reopen and authenticate external evidence."""
    if b.settled_review is None:
        return None
    if not isinstance(sources, list) or len(sources) != 1 or not isinstance(sources[0], str):
        raise ValueError("Expected one reviewed predecessor")
    proof = b.settled_review(sources[0])
    if not isinstance(proof, dict):
        raise ValueError("Missing settled final evidence")
    return json.loads(encode(proof))


def _check_review(book: dict, sources: list[str], actor: str, proof: dict) -> str:
    if (not isinstance(proof, dict) or not isinstance(proof.get("source"), str)
            or sources != [proof["source"]] or proof["source"] not in book["runs"]):
        raise ValueError("Wrong reviewed source")
    source = proof["source"]
    old = book["runs"][source]["state"]
    version = len(old["cycles"])
    finals = [(key, c) for key, c in old["calls"].items()
              if c["unit"] is None and c.get("outcome") != "not_sent"]
    if (old.get("final_converted") is not True or old.get("stopped") or requires_review(old)
            or len(finals) != 1 or not version or any("actual" not in c for c in old["calls"].values())):
        raise ValueError("Expected one settled review and no outstanding work")
    operation, call = finals[0]
    if (call.get("role") != "judge" or call["version"] != version or not stored_binding(call)
            or call.get("dispatched") is not True or call.get("outcome") != "accepted"
            or not re.fullmatch(rf"final-review-v{version}-step[1-9][0-9]*-final_verify", operation)):
        raise ValueError("Final review request is not settled")
    expected = dict(source=source, actor=actor, operation=operation, binding=call["binding"],
                    contract=old["cycles"][str(version)]["sha256"], actual=call["actual"],
                    independent=True, outcome="passed", accepted=False, cancelled=False,
                    execution="contract", playable="request_changes")
    for key in ("verification", "review", "provider", "revision", "candidate"):
        value = proof.get(key)
        pattern = r"[0-9a-f]{40}(?:[0-9a-f]{24})?" if key == "candidate" else r"[0-9a-f]{64}"
        if not isinstance(value, str) or not re.fullmatch(pattern, value):
            raise ValueError("Missing authenticated review identity")
        expected[key] = value
    if digest(expected) != digest(proof):
        raise ValueError("Inconsistent final review or owner decisions")
    return source


def _terms(book: dict, target: str, *, key: str, actor: str, expires: int,
           sources: list[str], coder: int, judge: int, input_tokens: int,
           output_tokens: int, settled: dict | None = None) -> dict:
    if (not all(isinstance(v, str) and v.strip() for v in (key, actor))
            or not all(type(v) is int and v > 0 for v in
                       (expires, coder, judge, input_tokens, output_tokens))
            or expires <= time.time() or not sources or key in book["grants"]
            or any(row["key"] == key for row in book.get("handoffs", ()))):
        raise ValueError("Invalid or expired successor terms")
    runs = book["runs"]
    if target not in runs or target in _retired(book):
        raise ValueError("Expected enrolled replacement")
    current = runs[target]
    path = current["path"]
    state = current["state"]
    expected = sorted(set(runs) - _retired(book) - {target})
    if (not isinstance(sources, list) or not all(isinstance(s, str) for s in sources)
            or sorted(sources) != expected or any(r["path"] != path for r in runs.values())
            or set(book["scopes"]) != set(path)):
        raise ValueError("Expected exclusive accounting path and complete source set")
    if (state["calls"] or state.get("final_capacity") or state.get("stopped")
            or requires_review(state) or any(n > limit for n, limit in
                zip((input_tokens, output_tokens), state["limits"]))):
        raise ValueError("Successor must be pristine and able to fund review")
    history = state["cycles"]
    prior = {k: v for k, v in history.items() if int(k) < len(history)}
    if settled is not None:
        _check_review(book, expected, actor, settled)
    sources_info = {}
    for name in expected:
        old = runs[name]["state"]
        policy = old.get("final_capacity")
        if (old["cycles"] != prior or not prior or not policy
                or (settled is None and old.get("final_converted"))
                or requires_review(old) or policy["input"] > input_tokens
                or policy["output"] > output_tokens or any(
                    "actual" not in call or (settled is None and call["unit"] is None
                                             and call.get("outcome") != "not_sent")
                    for call in old["calls"].values())):
            raise ValueError("Unresolved work or incompatible review obligation")
        sources_info[name] = dict(protection=protection(old), state=digest(old))
    counts = _counts(book)
    if coder < counts["coder"] or judge <= counts["judge"]:
        raise ValueError("Insufficient role limits")
    total = coder + judge
    bounds = {}
    for scope in path:
        row = balances(book, scope)["calls"]
        if total < row["ceiling"]:
            raise ValueError("Cannot reduce a shared ceiling")
        bounds[scope] = dict(allowance=row["allowance"], ceiling=row["ceiling"], after=total)
    return dict(key=key, actor=actor, expires=expires, sources=expected, target=target,
                coder=coder, judge=judge, input_tokens=input_tokens, output_tokens=output_tokens,
                before=digest(book), bounds=bounds, usage=counts, path=path, contracts=history,
                retired=sources_info, final=dict(input=input_tokens, output=output_tokens,
                                                 calls=judge-counts["judge"]),
                **({"settled": settled} if settled is not None else {}))


def _install(book: dict, plan: dict) -> dict:
    target = plan["target"]
    state = book["runs"][target]["state"]
    state["final_capacity"] = plan["final"]
    state["handoff"] = digest(plan)
    book.setdefault("handoffs", []).append(plan)
    check_capacity(book, target, state)
    return state


def preview(b: "BudgetLedger", *, key: str, actor: str, expires: int, sources: list[str],
            coder: int, judge: int, input_tokens: int, output_tokens: int) -> dict:
    evidence = _resolve_review(b, sources)
    with locked(b) as book:
        _mirrors(b.root, book)
        plan = _terms(book, b.run, key=key, actor=actor, expires=expires, sources=sources,
                      settled=evidence, coder=coder, judge=judge, input_tokens=input_tokens, output_tokens=output_tokens)
        _install(book, plan)  # Private decoded snapshot only.
        return plan


def reconcile_successor(b: "BudgetLedger", proposal: dict, lease: "RunLease",
                        authorize: Approval) -> None:
    plan = json.loads(encode(proposal))
    if not isinstance(plan, dict) or plan.get("target") != b.run:
        raise ValueError("Invalid successor proposal")
    if lease.run_id != b.run or lease.root.resolve() != b.root.resolve():
        raise ValueError("Wrong successor lease")
    lease.assert_held()
    if authorize(json.loads(encode(plan))) is not True:
        raise ValueError("Current owner authorization required")
    evidence = _resolve_review(b, plan.get("sources"))
    # RunLease covers the entire state root. Pin it through shared publication.
    with file_guard(b.root, ".agent/lease.guard"):
        owner = json.loads(confined_path(b.root, ".agent/run.lock").read_bytes())
        if owner != dict(run_id=b.run, owner=lease.owner) or not lease._held:
            raise ValueError("Lease changed during authorization")
        with locked(b) as book:
            _mirrors(b.root, book)
            for prior in book.get("handoffs", ()):
                if prior["key"] == plan.get("key"):
                    if prior["target"] != b.run or digest(prior) != digest(plan):
                        raise ValueError("Conflicting handoff")
                    return
            fields = ("key", "actor", "expires", "sources", "coder", "judge",
                      "input_tokens", "output_tokens")
            checked = _terms(book, b.run, settled=evidence, **{k: plan.get(k) for k in fields})
            if digest(checked) != digest(plan):
                raise ValueError("Stale successor approval")
            publish(b, _install(book, checked))


def balances(book: dict, key: str) -> dict:
    node = book["scopes"][key]
    rows = {r:dict(allowance=node["allowance"][r], ceiling=node["spec"]["ceiling"][r],
                   actual=0, active=0, unknown=0, protected=0) for r in RESOURCES}
    retired = _retired(book)
    if book.get("handoffs"):
        total = book["handoffs"][-1]["bounds"][key]["after"]
        rows["calls"].update(allowance=total, ceiling=total)
    for name, run in book["runs"].items():
        if key not in run["path"]:
            continue
        state = run["state"]
        for call in state["calls"].values():
            kind, amounts = usage(call)
            for r in RESOURCES:
                rows[r][kind] += amounts[r]
        if name in retired:
            continue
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
    if book.get("handoffs"):
        if call:
            require_current(book, run_id)
            if call["unit"] is None and any(
                    n > state["final_capacity"][k]
                    for k, n in zip(("input", "output"), call["reserved"])):
                raise ValueError("Final request exceeds protected envelope")
        if any(row["spendable"] < 0 for row in roles(book).values()):
            raise ValueError("Shared role capacity exhausted")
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
    require_current(book, request["run"])
    if book.get("handoffs") and resource == "calls":
        raise ValueError("Use an exclusive successor grant")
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
