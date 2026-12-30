"""Trusted Architect operations on one configured target and one private accepted run."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
from hashlib import sha256
import json
from pathlib import Path
import re

from .core.authority import Authority
from .core.contract_compiler import Bundle
from .core.contracts import load_contract
from .core.contract_snapshots import Snapshots
from .core.journal import run_prefix
from .core.ownership import PathRules, portable_path
from .core.production_retention import encode, identity
from .core.storage import atomic_write, file_guard
from .core.workspaces import git
from .openspec_verify import RevisionSource, accepted_pass, playable_proof, require_revision
from .core.playable_review import Decisions
from .production_retention import location, read, require, verified


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


@dataclass(frozen=True)
class Session:
    root: Path
    state: Path
    candidate: Path
    runtime: Path
    contract: str
    run_id: str
    change: str
    rules: PathRules
    actor: str
    permit: Callable[[str, str], bool]
    checkpoint: Callable[[str], None] = lambda _: None
    authority: Authority | None = None
    max_cycles: int = 3
    max_added_units: int = 2
    revision_source: RevisionSource | None = None
    playable: Callable[[], tuple[Decisions, dict, Callable[[str], bytes]]] | None = None

    snapshots: Snapshots | None = None

    @property
    def folder(self) -> Path:
        return location(self.state, run_prefix(self.run_id) + "/delivery")

    def record(self, name: str) -> dict:
        record = json.loads(read(location(self.folder, name)))
        check(type(record["format_version"]) is int and record["format_version"] == 1,
              "Unsupported delivery record")
        return record

    def once(self, name: str, data: dict) -> dict:
        path = location(self.folder, name)
        if path.exists():
            check(read(path) == encode(data), "Conflicting operation record")
        else:
            atomic_write(self.folder, name, encode(data))
        return data

    def perform(self, action: str, **options: object) -> dict:
        for path in (self.root, self.state, self.candidate, self.runtime):
            check(path.is_absolute() and path.resolve() == path and not path.is_symlink()
                  and not path.is_junction(), "Untrusted host root")
        check(self.actor == "architect" and "/" not in portable_path(self.change),
              "Architect session required")
        require(self.permit, "inspect", self.change)
        with file_guard(self.state, run_prefix(self.run_id) + "/delivery.guard"):
            if action in ("preview", "reconcile", "verify"):
                check(not options, "Unexpected planning arguments")
                return self.planning(action)
            if action in ("plan", "archive", "history"):
                from .delivery_archive import plan, archive, history
                return {"plan": plan, "archive": archive, "history": history}[action](self, **options)
            if action in ("offer", "transfer"):
                from .controlled_delivery import transfer
                return transfer(self, publish=action == "transfer", **options)
            reason = "Operation outside controlled feature delivery"
            self.once("denied/" + identity([action, self.actor]) + ".json",
                      dict(format_version=1, actor=self.actor, action=action, reason=reason))
            raise ValueError(reason)

    def _revision(self, record: dict, contract: str) -> Bundle | None:
        version = record["contract_version"]
        check(record["run_id"] == self.run_id and self.contract.endswith(f"/contract.v{version}.json"),
              "Wrong revision for delivery")
        # A current grant may extend the default three, never a stricter policy.
        check(type(version) is int and type(self.max_cycles) is int
              and min(version, 3) <= self.max_cycles, "Host revision limit exceeded")
        return require_revision(version, self.run_id, contract, self.revision_source)

    def check_revision(self, proof: dict) -> None:
        """An inspection receipt alone cannot authorize another operation."""
        self._revision(proof, proof["contract"])
        check(proof.get("snapshot_format") == (1 if self.snapshots else None),
              "Changed snapshot enrollment")
        if self.snapshots:
            _, files = self.snapshots.resolve(
                self.contract, proof["contract"], self.rules,
                max_cycles=proof["contract_version"], max_added_units=self.max_added_units)
            expected = {k: v for k, v in proof["inputs"].items()
                        if k.startswith(("manifests/", "runtime/"))}
            check({k: digest(v) for k, v in files.items()} == expected, "Changed snapshot inputs")

    def evidence(self) -> tuple[dict, dict, dict[str, bytes]]:
        """Resolve contracts, dependencies and final decisions from the enrolled host."""
        prefix = run_prefix(self.run_id)
        files: dict[str, bytes] = {}

        def get(root: Path, group: str, name: str) -> bytes:
            data = read(location(root, name))
            files[group + "/" + name] = data
            return data

        def record(name: str) -> dict:
            return json.loads(get(self.state, "state", f"{prefix}/{name}.json"))

        invocation = record("invocation")
        review = record("review")
        result = record("result")
        version = invocation["contract_version"]
        bundle = self._revision(invocation, invocation["contract_sha256"])
        if self.snapshots is not None:
            current, inputs = self.snapshots.resolve(
                self.contract, invocation["contract_sha256"], self.rules,
                max_cycles=4 if bundle else min(3, self.max_cycles),
                max_added_units=self.max_added_units)
            check(current.contract_version == version, "Wrong snapshot cycle")
            if bundle is not None:
                check(bundle.previous is not None and
                      self.snapshots.project == json.loads(bundle.plan)["project"] and
                      inputs["runtime/v4/" + self.contract] == bundle.raw and
                      digest(inputs["runtime/v3/" + self.contract.rsplit("/", 1)[0] +
                                    "/contract.v3.json"]) == bundle.previous.sha256, "Wrong predecessor")
            files.update(inputs)
        else:
            current = None
            for cycle in range(1, version + 1):
                name = self.contract.rsplit("/", 1)[0] + f"/contract.v{cycle}.json"
                data = get(self.runtime, "runtime", name)
                bound = self.max_cycles
                if cycle == 4:
                    check(bundle is not None and bundle.raw == data and current is not None
                          and bundle.previous == current, "Changed revision lineage")
                    bound = 4
                current = load_contract(data, self.runtime, self.rules, previous=current,
                                        max_cycles=bound, max_added_units=self.max_added_units)
                check(current.contract_version == cycle, "Nonconsecutive contract")
                for ref in (current.spec, current.environment_ref, current.coding_profile_ref,
                            current.presentation_ref):
                    check(digest(get(self.runtime, "runtime", ref.path)) == ref.sha256,
                          "Contract dependency changed")
        check(current is not None and current.sha256 == invocation["contract_sha256"],
              "Wrong runtime contract")
        context = invocation["context"]
        check(context["change"] == self.change and context["schema"] in ("superpowers", "spec-driven"),
              "Wrong planning binding")
        links = [asdict(link) for link in current.task_links]
        check(len(links) == len(context["tasks"]) and
              {link["task_ref"] for link in links} == {task["task_ref"] for task in context["tasks"]},
              "Incomplete contract task mapping")
        for ref in review["evidence_refs"]:
            check(ref.startswith(prefix + "/") and
                  digest(get(self.state, "state", ref)) == review["evidence_hashes"][ref],
                  "Stale final evidence")
        intent = record(f"completion-v{version}")
        check(intent["request"] == review["request"] and intent["before"] == result["approved_parent"]
              and intent["after"] == result["candidate_revision"], "Completion intent mismatch")
        package = review["package"]
        check(package["scope"] in ("code", "visual") and review["required_decisions"],
              "Scoped review required")
        for name in set(package["entries"] + package["visual_references"]):
            data = get(self.candidate, "candidate", name)
            check(digest(data) == review["files"][name], "Changed review input")
        for source in context["sources"].values():
            check(digest(get(self.root, "source", source["path"])) == source["sha256"],
                  "Changed design source")
        detail = dict(contract=current.sha256, contract_version=version, links=links,
                      decisions=review["decisions"], package=package)
        if self.snapshots is not None:
            detail["snapshot_format"] = 1
        if self.playable is not None:
            check(package["scope"] == "visual" and set(review["decisions"]) == {"behavior", "visual"}
                  and all(v["decision"] == "accept" for v in review["decisions"].values()),
                  "A visual graph pass and both decisions are required")
            book, binding, resolve = self.playable()
            live = playable_proof(book, binding, self.run_id, result["approved_parent"],
                                  current.sha256, {link["task_ref"] for link in links},
                                  {source["sha256"] for source in context["sources"].values()})
            for role in ("provider", "tool"):
                data = resolve(live[role])
                check(digest(data) == live[role], "Changed live receipt")
                receipt = json.loads(data)
                check(receipt["kind"] == role and receipt["live"] is True
                      and receipt["scope"] == live["scope"] and receipt["source"] == live["source"]
                      and receipt["contract"] == current.sha256 and receipt["observations"],
                      "Wrong live receipt")
                files["playable/" + role + ".json"] = data
            files["playable/review.json"] = encode(live)
            detail["playable"] = live
        return context, detail, files

    def planning(self, action: str) -> dict:
        from .delegated_apply import instructions
        pending = action != "verify"
        raw = instructions(self.root, self.change, verifying=not pending, reconciling=pending)
        context, detail, files = self.evidence()
        report = accepted_pass(self.root, raw, self.state, self.run_id, self.candidate,
                               pending=pending, revision_source=self.revision_source)
        edits: dict[str, list[int]] = {}
        for task in context["tasks"]:
            if not task["done"]:
                edits.setdefault(task["source_path"], []).append(task["line"])
        sources = {entry["path"]: entry["sha256"] for group in context["artifacts"].values()
                   for entry in group}
        check(len({self.rules.normalise_path(n) for n in sources}) == len(sources),
              "Aliased planning files")
        before, after = {}, {}
        for name, seal in sources.items():
            data = read(location(self.root, name))
            lines = data.splitlines(keepends=True)
            for line in edits.get(name, []):
                lines[line-1] = re.sub(rb"^(\s*[-*+] )\[[xX ]\]", rb"\1[ ]", lines[line-1])
            before[name] = b"".join(lines)
            check(digest(before[name]) == seal, "Changed task source")
            for line in edits.get(name, []):
                lines[line-1] = re.sub(rb"^(\s*[-*+] )\[ \]", rb"\1[x]", lines[line-1])
            after[name] = b"".join(lines)
        proof = dict(report, **detail, format_version=1, schema=context["schema"],
                     inputs={k:digest(v) for k,v in files.items()}, sources=sources,
                     reconciled={k:digest(v) for k,v in after.items()}, edits=edits)
        # Normalize tuples before comparing with reopened JSON.
        proof = json.loads(encode(proof))
        pin = identity(proof)
        if action == "preview":
            return dict(proof, pin=pin)
        require(self.permit, action, pin)
        if action == "reconcile":
            if not location(self.folder, "reconcile.json").exists():
                for name in edits:
                    verified(location(self.root, name), sources[name])
            check(self.evidence()[2] == files, "Decision or proof changed before reconciliation")
            self.check_revision(proof)
            self.once("reconcile.json", dict(format_version=1, pin=pin, proof=proof))
            for name in edits:
                path = location(self.root, name)
                if read(path) == after[name]:
                    continue
                require(self.permit, action, pin)
                verified(path, sources[name])
                self.check_revision(proof)
                atomic_write(self.root, name, after[name])
            checked = instructions(self.root, self.change, verifying=True)
            check(accepted_pass(self.root, checked, self.state, self.run_id, self.candidate,
                                pending=False, revision_source=self.revision_source) == report
                  and self.evidence()[2] == files,
                  "Reconciled evidence changed")
            require(self.permit, action, pin)
            return dict(proof, pin=pin)
        check(self.record("reconcile.json") == dict(format_version=1, pin=pin, proof=proof),
              "No corresponding Architect reconciliation")
        self.checkpoint("before_verify_receipt")
        require(self.permit, action, pin)
        for name, seal in proof["reconciled"].items():
            verified(location(self.root, name), seal)
        check(self.evidence()[2] == files and git(self.candidate, "rev-parse", "HEAD").decode().strip()
              == proof["completion"] and not git(self.candidate, "status", "--porcelain", "-uall"),
              "Evidence changed during verification")
        return self.once("verify.json", dict(proof, pin=pin))
