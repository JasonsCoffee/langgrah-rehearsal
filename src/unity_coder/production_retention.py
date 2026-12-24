"""Trusted production host. Scratch creation is separate from inventory import."""
from collections import Counter
from collections.abc import Callable, Iterator, Mapping
from contextlib import contextmanager
from hashlib import sha256
import json
from pathlib import Path
import tempfile

from .core.knowledge_policy import Item, reclaim
from .core.ownership import PathRules, confined_path
from .core.production_retention import check_digest, classify, closure, encode, identity, tiers, usage
from .core.storage import atomic_write, file_guard

Permit = Callable[[str, str], bool]
CATALOG = ".retention/catalog.json"


def location(root: Path, name: str) -> Path:
    if not isinstance(name, str) or name.startswith(".retention"):
        raise ValueError("Invalid production path")
    path = confined_path(root, name)
    if path != root/name or any(p.is_symlink() or p.is_junction()
                                for p in (path, *path.parents) if p.is_relative_to(root)):
        raise ValueError("Aliased production path")
    return path


def read(path: Path) -> bytes:
    try:
        return path.read_bytes()
    except OSError as exc:
        raise ValueError("Unavailable retained file") from exc


def require(permit: Permit, action: str, subject: str) -> None:
    if permit(action, subject) is not True:
        raise ValueError("Unauthorized retention operation")


class Store:
    """One private project root. All managed writers coordinate on the host guard."""

    def __init__(self, root: Path, project: str, run: str, rules: PathRules,
                 permit: Permit, referenced: Callable[[str], bool], *, actor: str):
        self.root = root.resolve(strict=True)
        if not self.root.is_dir() or not all((project, run, actor)):
            raise ValueError("Incomplete host binding")
        self.project, self.run, self.actor = project, run, actor
        self.rules, self.permit, self.referenced = rules, permit, referenced
        self.scope = identity([project, str(self.root)])
        if confined_path(self.root, CATALOG) != self.root/CATALOG:
            raise ValueError("Untrusted metadata directory")

    @contextmanager
    def _guard(self, *, cleanup: bool = False) -> Iterator[None]:
        # The inner lock also covers M04 callers. reclaim acquires it itself.
        with file_guard(self.root, ".retention/production.guard"):
            if cleanup:
                yield
            else:
                with file_guard(self.root, ".retention.guard"):
                    yield

    def _state(self) -> dict:
        path = self.root/CATALOG
        if not path.exists():
            return dict(schema=1, scope=self.scope, project=self.project, records={},
                        decisions={}, receipts={}, pending=None, preserved={})
        state = json.loads(read(path))
        if (not isinstance(state, dict) or state.get("schema") != 1
                or state.get("scope") != self.scope or state.get("project") != self.project
                or state.pop("checksum", None) != identity(state)):
            raise ValueError("Invalid retention catalog")
        return state

    def _save(self, state: dict) -> None:
        state["tiers"] = tiers(state)
        atomic_write(self.root, CATALOG, encode(dict(state, checksum=identity(state))))

    def _register(self, state: dict, revision: str, files: Mapping[str, str],
                  producer: str, refs: tuple[str, ...], owned: bool = False,
                  expected: Mapping[str, str] | None = None) -> None:
        if not revision or not producer or not files or revision in refs:
            raise ValueError("Incomplete production record")
        for ref in refs:
            closure(state["records"], ref)
        keys = {self.rules.normalise_path(k) for k in files}
        if len(keys) != len(files) or any(k.startswith(".retention") for k in keys):
            raise ValueError("Ambiguous production path")
        items = {}
        for name, kind in files.items():
            path = location(self.root, name)
            if not kind or not path.is_file():
                raise ValueError("Missing production item")
            data = read(path)
            items[name] = dict(kind=kind, size=len(data), sha256=sha256(data).hexdigest())
            if owned:
                stat = path.stat()
                items[name]["created"] = identity([stat.st_dev, stat.st_ino, stat.st_mtime_ns])
        if expected is not None and {k: v["sha256"] for k, v in items.items()} != expected:
            raise ValueError("Production inputs changed")
        record = dict(files=items, run=self.run, producer=producer, refs=sorted(set(refs)),
                      owner="engine" if owned else "observed")
        old = state["records"].get(revision)
        if old is not None:
            if old != record:
                raise ValueError("Immutable revision conflict")
            return
        state["records"][revision] = record
        self._save(state)

    def register(self, revision: str, files: Mapping[str, str], producer: str,
                 *, refs: tuple[str, ...] = (), expected: Mapping[str, str] | None = None) -> None:
        with self._guard():
            require(self.permit, "register", revision)
            self._register(self._state(), revision, files, producer, refs, expected=expected)

    def scratch(self, revision: str, name: str, data: bytes) -> None:
        """Only exclusive creation by this trusted writer establishes ownership."""
        with self._guard():
            state = self._state()
            require(self.permit, "scratch", revision)
            if (revision in state["records"] or not data
                    or self.rules.normalise_path(name).startswith(".retention")):
                raise ValueError("Invalid scratch revision")
            path = location(self.root, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as stream:
                stream.write(data)
            self._register(state, revision, {name: "scratch"}, "scratch", (), True)

    def decision(self, revision: str, decision: str, accepted: bool) -> None:
        with self._guard():
            state = self._state()
            if not decision or type(accepted) is not bool:
                raise ValueError("Missing owner decision")
            closure(state["records"], revision)
            event = dict(actor=self.actor, revision=revision, accepted=accepted)
            require(self.permit, "decision", identity([self.scope, decision, event]))
            old = state["decisions"].get(decision)
            if old is not None and old != event:
                raise ValueError("Decision already bound")
            if old is None:
                state["decisions"][decision] = event
                self._save(state)

    def _report(self, state: dict) -> dict:
        rows = []
        records = state["records"]
        levels = tiers(state)
        linked = {ref for record in records.values() for ref in record["refs"]}
        counts = Counter(self.rules.normalise_path(name)
                         for record in records.values() for name in record["files"])
        removed = {r for receipt in state["receipts"].values() for r in receipt["revisions"]}
        for rev, record in sorted(records.items()):
            if rev in removed:
                continue
            for name, meta in sorted(record["files"].items()):
                tier = classify(meta["kind"], record["owner"] == "engine", levels[rev])
                reason = tier if tier != "disposable" else ""
                physical = None
                size = meta["size"]
                try:
                    path = location(self.root, name)
                    stat = path.stat()
                    size = stat.st_size
                    physical = identity([stat.st_dev, stat.st_ino])
                    if not path.is_file() or stat.st_nlink != 1 or not stat.st_ino:
                        reason = "linked or uncertain"
                    elif ("created" in meta and
                          meta["created"] != identity([stat.st_dev, stat.st_ino, stat.st_mtime_ns])):
                        reason = "replaced or edited"
                    elif counts[self.rules.normalise_path(name)] != 1 or rev in linked:
                        reason = "shared reference"
                    elif size != meta["size"] or sha256(read(path)).hexdigest() != meta["sha256"]:
                        reason = "edited"
                    elif not reason and record["run"] != self.run:
                        reason = "different run"
                    elif not reason and self.referenced(name) is not False:
                        reason = "live or uncertain"
                    elif not reason and state["pending"]:
                        reason = "pending reconciliation"
                except (OSError, ValueError):
                    reason = "missing or unsafe"
                rows.append(dict(path=name, revision=rev, run=record["run"], tier=tier,
                                 kind=meta["kind"], size=size, physical_id=physical,
                                 sha256=meta["sha256"], reason=reason))
        result = dict(project=self.project, actor=self.actor, scope=self.scope, run=self.run,
                      policy=1, items=rows, **usage(rows))
        return dict(result, plan=identity([result, state]))

    def preview(self) -> dict:
        require(self.permit, "report", self.scope)
        return self._report(self._state())

    def preserve(self, revision: str, vault: Path) -> str:
        """Copy objects first. Only a complete, checked manifest is a recovery point."""
        vault = separate(self.root, vault)
        with self._guard():
            state = self._state()
            records = state["records"]
            selected = closure(records, revision)
            decisions = {k: v for k, v in state["decisions"].items() if v["revision"] in selected}
            if not any(v["revision"] == revision and v["accepted"] for v in decisions.values()):
                raise ValueError("No matching acceptance")
            subject = identity([self.scope, revision, str(vault)])
            require(self.permit, "preserve", subject)
            files = {}
            for key in sorted(selected):
                for name, meta in records[key]["files"].items():
                    if files.setdefault(name, meta["sha256"]) != meta["sha256"]:
                        raise ValueError("Conflicting dependency")
            package = dict(schema=1, project=self.project, revision=revision, scope=self.scope,
                           records={k: records[k] for k in selected}, decisions=decisions, files=files)
            raw = encode(package)
            pin = sha256(raw).hexdigest()
            vault.mkdir(parents=True, exist_ok=True)
            with file_guard(vault, "packages.guard"):
                intent = "attempts/"+pin+".json"
                atomic_write(vault, intent, encode(dict(pin=pin, state="copying")))
                for name, digest in files.items():
                    require(self.permit, "preserve", subject)
                    data = verified(location(self.root, name), digest)
                    obj = "objects/"+digest
                    path = location(vault, obj)
                    if not path.exists():
                        atomic_write(vault, obj, data)
                    verified(path, digest)
                for name, digest in files.items():
                    verified(location(self.root, name), digest)
                require(self.permit, "preserve", subject)
                key = "packages/"+pin+".json"
                if not location(vault, key).exists():
                    atomic_write(vault, key, raw)
                verified(location(vault, key), pin)
                atomic_write(vault, intent, encode(dict(pin=pin, state="verified")))
            state["preserved"][revision] = pin
            self._save(state)
            return pin

    def execute(self, plan: str) -> dict:
        """Revalidate the exact preview, then journal each confirmed scratch removal."""
        check_digest(plan)
        with self._guard(cleanup=True):
            state = self._state()
            require(self.permit, "execute", plan)
            if plan in state["receipts"]:
                receipt = state["receipts"][plan]
                if (receipt["actor"], receipt["run"]) != (self.actor, self.run):
                    raise ValueError("Different operation owner")
                return receipt
            if state["pending"]:
                raise ValueError("Reconcile interrupted cleanup")
            report = self.preview()
            if report["plan"] != plan:
                raise ValueError("Stale retention plan")
            selected = [row for row in report["items"] if not row["reason"]]
            if not selected:
                raise ValueError("No eligible files")
            receipt = dict(plan=plan, actor=self.actor, run=self.run, removed=[], revisions=[],
                           bytes=0, skipped=[], failed=[])
            state["pending"] = dict(receipt=receipt, selected=selected, current=None)
            self._save(state)
            for row in selected:
                item = Item(row["path"], row["tier"], row["kind"], "engine", row["sha256"])
                state["pending"]["current"] = item.path
                self._save(state)

                def authorized(entry: Item) -> bool:
                    stat = location(self.root, entry.path).stat()
                    return (identity([stat.st_dev, stat.st_ino]) == row["physical_id"]
                            and identity([stat.st_dev, stat.st_ino, stat.st_mtime_ns]) ==
                            state["records"][row["revision"]]["files"][entry.path]["created"]
                            and self.permit("execute", plan) is True)

                try:
                    removed = reclaim(self.root, [item], authorized,
                                      lambda entry: self.referenced(entry.path))
                except OSError:
                    receipt["failed"].append(item.path)
                    self._save(state)
                    raise
                if not removed:
                    receipt["skipped"].append(item.path)
                    self._save(state)
                    raise ValueError("Removal held for reconciliation")
                receipt["removed"].append(item.path)
                receipt["revisions"].append(row["revision"])
                receipt["bytes"] += row["size"]
                state["pending"]["current"] = None
                self._save(state)
            state["receipts"][plan] = receipt
            state["pending"] = None
            self._save(state)
            return receipt

    def reconcile(self, plan: str) -> dict:
        """Close an interrupted intent without retrying or crediting unexplained loss."""
        with self._guard():
            require(self.permit, "reconcile", plan)
            state = self._state()
            pending = state["pending"]
            if not pending or pending["receipt"]["plan"] != plan:
                raise ValueError("No matching intent")
            receipt = pending["receipt"]
            if (receipt["actor"], receipt["run"]) != (self.actor, self.run):
                raise ValueError("Different operation owner")
            for row in pending["selected"]:
                name = row["path"]
                if name in receipt["removed"]:
                    if location(self.root, name).exists():
                        raise ValueError("Unexpected replacement after removal")
                else:
                    verified(location(self.root, name), row["sha256"])
                    if name not in receipt["skipped"]:
                        receipt["skipped"].append(name)
            receipt["interrupted"] = True
            state["receipts"][plan] = receipt
            state["pending"] = None
            self._save(state)
            return receipt


def separate(root: Path, other: Path) -> Path:
    resolved = other.resolve()
    if (resolved != other.absolute() or root.is_relative_to(resolved)
            or resolved.is_relative_to(root)):
        raise ValueError("Expected separate physical roots")
    return resolved


def verified(path: Path, digest: str) -> bytes:
    check_digest(digest)
    data = read(path)
    if sha256(data).hexdigest() != digest:
        raise ValueError("Digest mismatch for "+path.name)
    return data


def restore(vault: Path, pin: str, destination: Path, permit: Permit) -> dict:
    """Restore from an externally trusted package pin without reading the production root."""
    check_digest(pin)
    vault = vault.resolve(strict=True)
    destination = separate(vault, destination)
    subject = identity([str(vault), pin, str(destination)])
    require(permit, "restore", subject)
    if destination.exists():
        raise ValueError("Restore destination occupied")
    raw = verified(location(vault, "packages/"+pin+".json"), pin)
    package = json.loads(raw)
    if not isinstance(package, dict) or package.get("schema") != 1:
        raise ValueError("Unsupported recovery package")
    try:
        records = package["records"]
        revision = package["revision"]
        selected = closure(records, revision)
        files = package["files"]
        expected = {}
        for key in selected:
            for name, meta in records[key]["files"].items():
                if expected.setdefault(name, meta["sha256"]) != meta["sha256"]:
                    raise ValueError("Conflicting recovery item")
        if (not files or files != expected or set(records) != selected
                or not any(d["revision"] == revision and d["accepted"] is True
                           for d in package["decisions"].values())):
            raise ValueError("Incomplete package")
    except (KeyError, TypeError, AttributeError) as exc:
        raise ValueError("Malformed recovery record") from exc
    for name, digest in files.items():
        check_digest(digest)
        location(destination, name)
    with file_guard(vault, "packages.guard"):
        temp = Path(tempfile.mkdtemp(prefix=".restore-", dir=destination.parent))
        for name, digest in files.items():
            require(permit, "restore", subject)
            data = verified(location(vault, "objects/"+digest), digest)
            path = location(temp, name)
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as f:
                f.write(data)
            verified(path, digest)
        require(permit, "restore", subject)
        if destination.exists():
            raise ValueError("Restore destination changed")
        temp.rename(destination)
    return package
