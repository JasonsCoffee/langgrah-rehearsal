"""Validate playable journeys and compute deterministic scheduling possibilities."""
from copy import deepcopy

from .architect_boundary import PlanningContext
from .design_decisions import Model
from .design_scope import propose
from .ownership import PathRules, portable_path, within


def _order(units: dict) -> tuple[list[list[str]], list[str]]:
    paths: dict[str, tuple[int, list[str]]] = {}
    groups = []
    while len(paths) < len(units):
        ready = sorted(k for k, u in units.items()
                       if k not in paths and paths.keys() >= u["needs"].keys())
        if not ready:
            raise ValueError(f"Unresolved dependency cycle: {sorted(units.keys() - paths.keys())}")
        groups.append(ready)
        for k in ready:
            node = units[k]
            cost, path = max((paths[p] for p in node["needs"]), default=(0, []))
            paths[k] = cost + node["duration"], path + [k]
    return groups, max(paths.values())[1]


def _interfaces(units: dict, rules: PathRules) -> None:
    owners = {}
    scenes = set()
    assets = {}
    for key, node in units.items():
        path = portable_path(node["path"])
        role = node["scope"]
        root = {"test": "Tests", "impl": "Runtime"}.get(role)
        if not root or not within(path, root, rules) or "/" not in path:
            raise ValueError(f"Invalid ownership scope for {key}")
        identity = rules.normalise_path(path)
        if not rules.is_generated(path):
            if identity in owners:
                raise ValueError(f"Duplicate output: {key} and {owners[identity]}")
            owners[identity] = key
        kind, _, name = node["provides"].partition(":")
        if kind not in ("behavior", "spatial", "asset") or not name:
            raise ValueError(f"Untyped output for {key}")
        if kind == "asset" and name != "scene":
            identity = (name, tuple(node["bounds"]))
            if identity in assets:
                raise ValueError(f"Shared asset already produced by {assets[identity]}")
            assets[identity] = key
        if node["provides"] == "asset:scene":
            scenes.add(key)
        if (type(node["duration"]) is not int or node["duration"] <= 0
                or not node["bounds"] or any(type(n) is not int or n <= 0 for n in node["bounds"])):
            raise ValueError(f"Invalid estimate or bounds for {key}")
        for producer, required in node["needs"].items():
            source = units.get(producer)
            if source and not set(source["features"]).intersection(node["features"]):
                raise ValueError(f"Unrelated dependency {producer} -> {key}")
            if (not source or source["provides"] != required
                    or source["bounds"] != node["bounds"]
                    or (role == "test" and source["scope"] != "test")):
                raise ValueError(f"Incompatible interface {producer} -> {key}")
    if len(scenes) > 1:
        raise ValueError(f"Competing scene writers: {sorted(scenes)}")


def build_graph(model: Model, request: dict, context: PlanningContext, rules: PathRules) -> dict:
    """Trusted context and live model bound the untrusted requested subset."""
    plan = deepcopy(request)
    journeys = plan["journeys"]
    units = plan["units"]
    module = plan["module"]
    if (not model.complete or plan["project"] != model.scope or module not in model.approved
            or module in model.held or model.items[module].type != "module"
            or not journeys or propose(model, journeys)["discrepancies"]):
        raise ValueError("Selection exceeds approved design scope")
    tasks = {task.task_ref for task in context.tasks if not task.done}
    if not units or not any(u["scope"] == "test" for u in units.values()):
        raise ValueError("Independent test ownership required")
    for key, unit in units.items():
        if (not isinstance(unit["features"], list) or not unit["features"] or not set(unit["features"]) <= journeys.keys()
                or not unit["package"] or not unit["task"]):
            raise ValueError(f"Unmapped assignment {key}")
        unit["features"] = sorted(set(unit["features"]))
    _interfaces(units, rules)
    plan["frontiers"], plan["critical"] = _order(units)
    for feature, journey in journeys.items():
        if journey["task"] not in tasks or not journey["goal"]:
            raise ValueError(f"Unlinked journey {feature}")
        pending = [journey["end"]]
        seen = set()
        while pending:
            key = pending.pop()
            if key in seen:
                continue
            if key not in units or feature not in units[key]["features"] or units[key]["scope"] != "impl":
                raise ValueError(f"Invalid producer {key} in {feature}")
            seen.add(key)
            # A shared integrator consumes the union of its journeys' branches.
            pending.extend(dep for dep in units[key]["needs"]
                           if feature in units[dep]["features"])
        expected = {k for k, u in units.items() if feature in u["features"] and u["scope"] == "impl"}
        if seen != expected:
            raise ValueError(f"Orphan deliverables for {feature}: {sorted(expected - seen)}")
    return plan
