"""Read-only OpenSpec verification against trusted run state and the completed Git tree."""
from collections.abc import Callable
from hashlib import sha256
import json
from pathlib import Path
import re

from .core.architect_boundary import _relative
from .core.contract_compiler import Bundle, Compiler
from .core.contracts import _object, _text
from .core.final_review import read_final, validate_review
from .core.journal import run_prefix
from .core.lifecycle import RunLifecycle
from .core.playable_review import Decisions
from .core.review import ReviewGate
from .core.ownership import confined_path
from .core.workspaces import git


def _check(condition: bool, reason: str) -> None:
    if not condition:
        raise ValueError(reason)


def _planning(root: Path, raw: dict, context: dict, *, pending: bool = False) -> set[str]:
    """Permit only checkbox reconciliation, preserving exact planning bytes otherwise."""
    _check(raw["schemaName"] == context["schema"] and raw["changeName"] == context["change"],
           "Planning identity changed")
    tasks = context["tasks"]
    _check(bool(tasks) and len(tasks) == len(raw["tasks"]), "Task list changed")
    edits: dict[str, set[int]] = {}
    refs = set()
    locations = set()
    _check(not raw.get("unavailableTrackingFiles"), "Incomplete task discovery")
    for old, current in zip(tasks, raw["tasks"], strict=True):
        path = _relative(root, current["sourcePath"])
        ref = context["change"] + ":" + current["id"]
        key = path, current["line"]
        _check(ref not in refs and key not in locations, "Duplicate planning task")
        locations.add(key)
        _check((current["done"] is True or (pending and not old["done"] and current["done"] is False))
               and old["task_ref"] == ref and old["source_path"] == path
               and old["description"] == current["description"] and old["line"] == current["line"],
               "Task identity or progress changed")
        refs.add(ref)
        if not old["done"] and current["done"]:
            edits.setdefault(path, set()).add(old["line"])
    artifacts = context["artifacts"]
    _check(set(artifacts) == set(raw["contextFiles"]), "Planning artifacts changed")
    for key, items in artifacts.items():
        _check([i["path"] for i in items] == [_relative(root, p) for p in raw["contextFiles"][key]],
               "Planning locations changed")
    for item in [i for items in artifacts.values() for i in items] + list(context["sources"].values()):
        path = item["path"]
        data = confined_path(root, path).read_bytes()
        if path in edits:
            lines = data.splitlines(keepends=True)
            for number in edits[path]:
                lines[number-1] = re.sub(rb"^(\s*[-*+] )\[[xX]\]", rb"\1[ ]", lines[number-1])
            data = b"".join(lines)
        _check(sha256(data).hexdigest() == item["sha256"], "Planning source changed")
    return refs


def playable_proof(book: Decisions, binding: dict, run: str, parent: str, contract: str,
                   tasks: set[str], sources: set[str]) -> dict:
    """Join a trusted live observation to the exact graph request and original brief."""
    scope = binding["scope"]
    _check(binding.get("live") is True and binding.get("contract") == contract
           and binding.get("source") in sources and sorted(binding["tasks"]) == sorted(tasks)
           and scope.get("run") == run and scope.get("candidate") == parent
           and scope.get("revision") and scope.get("policy") and scope.get("reference")
           and all(re.fullmatch("[a-f0-9]{64}", value or "") for value in
                   (scope.get("build"), scope.get("evidence"), binding.get("provider"),
                    binding.get("tool"))), "Unbound live observation")
    _check(isinstance(book, Decisions) and book.complete(scope), "Incomplete playable review")
    votes = [r for r in book.history() if r["scope"] == scope
             and r["action"] in ("behavior", "visual")]
    _check(len(votes) == 2 and all(v["actor"] for v in votes) and book.complete(scope),
           "Changed playable decisions")
    return dict(binding, votes=votes)


RevisionSource = Callable[[], tuple[Compiler, Bundle]]


def require_revision(version: int, run_id: str, contract: str,
                     source: RevisionSource | None) -> Bundle | None:
    """Reopen original publication and live owner authority, never a cached pass."""
    _check(type(version) is int and 1 <= version <= 4, "Unsupported revision cycle")
    if version <= 3:
        return None
    if source is None:
        raise ValueError("Fourth-cycle revision requires a trusted host")
    try:
        compiler, bundle = source()
        _check(isinstance(compiler, Compiler) and isinstance(bundle, Bundle),
               "Invalid revision source")
        grant = compiler.revision_grant
        _check(grant is not None and grant.run == run_id and bundle.previous is not None
               and bundle.previous.contract_version == 3 and sha256(bundle.raw).hexdigest() == contract,
               "Wrong revision scope")
        admitted = compiler.admit(bundle)
        _check(admitted.contract_version == version and admitted.sha256 == contract,
               "Wrong admitted revision")
    except Exception as exc:
        raise ValueError("Cannot authenticate current revision authority") from exc
    return bundle


def verify(root: Path, raw: dict, state: Path, run_id: str, candidate: Path, *,
           revision_source: RevisionSource | None = None) -> dict:
    return accepted_pass(root, raw, state, run_id, candidate, pending=False,
                         revision_source=revision_source)


def accepted_pass(root: Path, raw: dict, state: Path, run_id: str, candidate: Path,
                  *, pending: bool, revision_source: RevisionSource | None = None) -> dict:
    """Only Architect preflight can inspect an accepted pass before reconciliation."""
    prefix = run_prefix(run_id)

    def read(path: str) -> dict:
        return _object(json.loads(confined_path(state, path).read_bytes()))

    invocation = read(prefix + "/invocation.json")
    result = read(prefix + "/result.json")
    review = read(prefix + "/review.json")
    request = review["request"]
    version = request["contract_version"]
    _check(all(type(row.get("format_version")) is int and row["format_version"] == 1
               for row in (invocation, result)), "Unsupported verification record")
    for record in (invocation, result, request):
        _check(record["run_id"] == run_id and type(record["contract_version"]) is int
               and record["contract_version"] == version
               and record["contract_sha256"] == request["contract_sha256"], "Run identity changed")
    require_revision(version, run_id, request["contract_sha256"], revision_source)
    parent = request["candidate_revision"]
    head = result["candidate_revision"]
    _check(result["outcome"] == "pass" and review["decision"] == "accept"
           and _text(review["reviewer"]) == result["reviewer"]
           and result["review_ref"] == prefix + "/review.json"
           and review["candidate_revision"] == result["approved_parent"] == parent
           and result["evidence_refs"] == review["evidence_refs"], "Authenticated pass required")
    _check(not git(candidate, "status", "--porcelain")
           and git(candidate, "rev-list", "--parents", "-n", "1", "HEAD").decode().split() == [head, parent]
           and set(git(candidate, "diff", "--name-only", parent, head).decode().splitlines()) <= {"AGENTS.md"},
           "Wrong or modified completion tree")
    package = review.get("package", {})
    if package or "format_version" in review or review.get("required_decisions"):
        required = ("behavior", "visual") if package.get("scope") == "visual" else ("code",)
        if package:
            _check(package.get("request") == request and package.get("scope") in ("code", "visual"),
                   "Review package changed")
        life = RunLifecycle(state, run_id, contract_version=version,
                            contract_sha256=request["contract_sha256"])
        ReviewGate(life, authenticate_human=lambda _: None,
                   required_decisions=required).check_scope(review, complete=True)
        votes = review["decisions"]
        _check(len(votes) == len(review["required_decisions"])
               and set(votes) == set(review["required_decisions"])
               and set(votes) <= {"visual", "behavior", "code"}
               and all(_text(v["reviewer"]) and not v["findings"] for v in votes.values())
               and review["reviewer"] in {v["reviewer"] for v in votes.values()},
               "Invalid decision scope")
    tasks = _planning(root, raw, invocation["context"], pending=pending)
    base = prefix + f"/services-v{version}"
    operation = request["request_id"]
    tests_ref = base + "/evidence/" + operation + ".json"
    refs = review["evidence_refs"]
    _check(len(refs) == 2 and refs[0] == tests_ref, "Missing review evidence")
    tests = read(tests_ref)
    _check(tests["request"] == request and request["full_suite"] is True
           and tests["status"] == "passed" and tests["full_suite_verified"] is True
           and tests["behavioral"] is True and not tests["failed_tests"] and not tests["violations"],
           "Full-suite evidence missing")
    receipt = read_final(state, (tests_ref, refs[1]), request)
    identity = receipt["identity"]
    _check(identity["request"] == request and len(identity["tasks"]) == len(tasks)
           and {t["task_ref"] for t in identity["tasks"]} == tasks,
           "Judge coverage differs from OpenSpec tasks")
    record = receipt["result"]
    validate_review(record, tasks, set())
    verdict = record["verdict"]
    _check(not verdict["findings"], "Unresolved Judge findings")
    return {"change": raw["changeName"], "run_id": run_id, "approved_parent": parent,
            "completion": head, "judge": record["judge"], "summary": verdict["summary"],
            "tasks": verdict["tasks"], "evidence_refs": review["evidence_refs"]}
