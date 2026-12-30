"""Trusted per-lineage snapshots. The host owns the private root and authorization."""
from collections.abc import Callable, Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from .contracts import Contract, load_contract
from .ownership import PathRules, portable_path
from .storage import atomic_write, file_guard


def _hash(data: bytes) -> str:
    return sha256(data).hexdigest()


def _encode(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()


def _path(root: Path, name: str) -> Path:
    if not root.is_absolute() or root.resolve() != root:
        raise ValueError("Expected canonical snapshot root")
    path = root
    for part in portable_path(name).split("/"):
        path /= part
        if path.is_symlink() or path.is_junction():
            raise ValueError(f"Linked snapshot entry {name}")
    if path.exists() and (not path.is_file() or path.stat().st_nlink != 1):
        raise ValueError(f"Aliased snapshot entry {name}")
    return path


def _read(root: Path, name: str) -> bytes:
    try:
        path = _path(root, name)
        data = path.read_bytes()
        if _path(root, name).read_bytes() != data:
            raise ValueError(f"Changing snapshot entry {name}")
        return data
    except OSError as exc:
        raise ValueError(f"Unavailable snapshot entry {name}") from exc


def _put(root: Path, name: str, data: bytes) -> None:
    if not _path(root, name).exists():
        atomic_write(root, name, data)
    if _read(root, name) != data:
        raise ValueError(f"Conflicting snapshot entry {name}")


@dataclass(frozen=True)
class _Cycle:
    contract: Contract
    files: dict[str, bytes]
    manifest: bytes


@dataclass(frozen=True)
class Snapshots:
    root: Path
    project: str
    feature: str
    lineage: str
    permit: Callable[[str, str], bool]
    checkpoint: Callable[[str], None] = lambda _: None

    def __post_init__(self) -> None:
        if not self.project or not self.lineage or "/" in portable_path(self.feature):
            raise ValueError("Expected a project, feature and lineage")
        _path(self.root, "publication.guard")

    def _allow(self, action: str, tip: str) -> None:
        if self.permit(action, tip) is not True:
            raise ValueError("Snapshot access denied")

    def _name(self, version: int) -> str:
        return f"specs/{self.feature}/contract.v{version}.json"

    def _binding(self, version: int) -> str:
        key = _hash(_encode([self.project, self.feature, self.lineage]))
        return f"bindings/{key}/v{version}"

    def _cycle(self, raw: bytes, fetch: Callable[[str, str], bytes], rules: PathRules,
               previous: Contract | None, limit: int, added: int) -> _Cycle:
        version = 1 if previous is None else previous.contract_version + 1
        name = self._name(version)
        role = "contract"
        try:
            wire = json.loads(raw)
            if wire["contract_version"] != version:
                raise ValueError("Unexpected cycle")
            files = {name: raw}
            refs = {}
            seen = {rules.normalise_path(name)}
            for role in ("spec", "environment", "presentation", "coding_profile"):
                ref = wire[role + "_ref"]
                path, pin = ((ref, wire["spec_sha256"]) if role == "spec"
                             else (ref["path"], ref["sha256"]))
                if not isinstance(path, str) or not isinstance(pin, str):
                    raise ValueError("Invalid dependency reference")
                key = rules.normalise_path(portable_path(path))
                if key in seen:
                    raise ValueError("Duplicate role path")
                seen.add(key)
                data = fetch(path, pin)
                if _hash(data) != pin:
                    raise ValueError("Digest mismatch")
                files[path] = data
                refs[role] = dict(path=path, sha256=pin, size=len(data))
            role = "contract"
            with TemporaryDirectory() as folder:
                view = Path(folder)
                for path, data in files.items():
                    target = view/path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with target.open("xb") as stream:
                        stream.write(data)
                contract = load_contract(raw, view, rules, previous=previous,
                                         max_cycles=limit, max_added_units=added)
            manifest = _encode(dict(format_version=1, project=self.project, feature=self.feature,
                                    lineage=self.lineage, contract_version=version, path=name,
                                    contract=contract.sha256, size=len(raw), references=refs,
                                    previous=previous.sha256 if previous else None))
            return _Cycle(contract, files, manifest)
        except (ValueError, KeyError, TypeError, OSError) as exc:
            raise ValueError(f"Invalid snapshot v{version} {role}") from exc

    def _blob(self, pin: str) -> bytes:
        if not isinstance(pin, str) or len(pin) != 64 or set(pin) - set("0123456789abcdef"):
            raise ValueError("Invalid snapshot digest")
        data = _read(self.root, "objects/" + pin)
        if _hash(data) != pin:
            raise ValueError("Damaged snapshot object")
        return data

    def _load(self, version: int, rules: PathRules, previous: Contract | None,
              limit: int, added: int) -> _Cycle:
        prefix = self._binding(version)
        try:
            pin = _read(self.root, prefix + ".pin")
            if _read(self.root, prefix + ".intent") != pin:
                raise ValueError("Invalid enrollment")
            manifest = self._blob(pin.decode("ascii"))
            raw = self._blob(json.loads(manifest)["contract"])
            cycle = self._cycle(raw, lambda _, h: self._blob(h), rules, previous, limit, added)
            if cycle.manifest != manifest:
                raise ValueError("Changed snapshot manifest")
            return cycle
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"Cannot reopen v{version}: {exc}") from exc

    def resolve(self, name: str, tip: str, rules: PathRules, *, max_cycles: int = 3,
                max_added_units: int = 2) -> tuple[Contract, dict[str, bytes]]:
        self._allow("read", tip)
        if not 1 <= max_cycles <= 4:
            raise ValueError("Unsupported snapshot cycle limit")
        previous = None
        inventory = {}
        for i in range(1, max_cycles + 1):
            cycle = self._load(i, rules, previous, max_cycles, max_added_units)
            previous = cycle.contract
            inventory[f"manifests/v{i}.json"] = cycle.manifest
            inventory.update({f"runtime/v{i}/{k}": v for k, v in cycle.files.items()})
            if name == self._name(i):
                if previous.sha256 != tip:
                    raise ValueError("Unexpected enrolled tip")
                self._allow("read", tip)
                return previous, inventory
        raise ValueError("Snapshot version outside authorized range")

    def _stage(self, cycle: _Cycle) -> None:
        version = cycle.contract.contract_version
        prefix = self._binding(version)
        pin = _hash(cycle.manifest).encode()
        if _path(self.root, prefix + ".pin").exists():
            if _read(self.root, prefix + ".pin") != pin or _read(self.root, prefix + ".intent") != pin:
                raise ValueError(f"Conflicting enrollment v{version}")
            for data in (*cycle.files.values(), cycle.manifest):
                self._blob(_hash(data))
            return
        _put(self.root, prefix + ".intent", pin)
        for data in (*cycle.files.values(), cycle.manifest):
            _put(self.root, "objects/" + _hash(data), data)

    def _commit(self, cycle: _Cycle) -> None:
        for data in (*cycle.files.values(), cycle.manifest):
            self._blob(_hash(data))
        prefix = self._binding(cycle.contract.contract_version)
        pin = _hash(cycle.manifest).encode()
        if _read(self.root, prefix + ".intent") != pin:
            raise ValueError("Changed publication intent")
        _put(self.root, prefix + ".pin", pin)

    @contextmanager
    def publishing(self, root: Path, raw: bytes, spec: bytes, rules: PathRules,
                   previous: Contract | None, limit: int) -> Iterator[None]:
        tip = _hash(raw)
        self._allow("publish", tip)
        _path(self.root, "publication.guard")
        with file_guard(self.root, "publication.guard"):
            if previous:
                prior, _ = self.resolve(self._name(previous.contract_version), previous.sha256,
                                        rules, max_cycles=limit)
                if prior != previous:
                    raise ValueError("Foreign predecessor")
            wire = json.loads(raw)
            spec_path = wire["spec_ref"]
            _path(root, spec_path)
            _path(root, self._name(wire["contract_version"]))
            cycle = self._cycle(raw, lambda p, _: spec if p == spec_path else _read(root, p),
                                rules, previous, limit, 2)
            self._stage(cycle)
            self._allow("publish", tip)
            yield
            self.checkpoint("before_commit")
            for name, data in cycle.files.items():
                if _read(root, name) != data:
                    raise ValueError(f"Changed publication {name}")
            self._allow("publish", tip)
            self._commit(cycle)

    def recover(self, roots: list[Path], name: str, tip: str, rules: PathRules, *,
                max_cycles: int = 3, max_added_units: int = 2) -> None:
        self._allow("import", tip)
        if not 1 <= len(roots) <= max_cycles <= 4 or self._name(len(roots)) != name:
            raise ValueError("Incomplete contract history")
        _path(self.root, "publication.guard")
        with file_guard(self.root, "publication.guard"):
            previous = None
            chain = []
            for i, root in enumerate(roots, 1):
                raw = _read(root, self._name(i))
                cycle = self._cycle(raw, lambda p, _: _read(root, p), rules, previous,
                                    max_cycles, max_added_units)
                previous = cycle.contract
                chain.append(cycle)
            if chain[-1].contract.sha256 != tip:
                raise ValueError("Wrong import tip")
            for cycle in chain:
                self._stage(cycle)
            self.checkpoint("before_commit")
            for root, cycle in zip(roots, chain, strict=True):
                for path, data in cycle.files.items():
                    if _read(root, path) != data:
                        raise ValueError(f"Changed import source {path}")
            self._allow("import", tip)
            for cycle in chain:
                self._commit(cycle)
