"""Narrow file tools for model clients; arbitrary process agents are unsupported."""

from collections.abc import Mapping
from pathlib import Path
from contextlib import nullcontext
from .successor_writes import Assignment

from .authority import Authority, Request, digest
from .contracts import Contract
from .ownership import PathRules, confined_path, portable_path, within, validate_owned_path
from .storage import atomic_write, file_guard
from .workspaces import Workspace


class ExecutionHost:
    def __init__(self, workspace: Workspace, contract: Contract, rules: PathRules, *,
                 mode: str = "mediated-tools", frozen_paths: tuple[str, ...] = (),
                 assignment: Assignment | None = None,
                 approved_reads: tuple[str, ...] = (), authority: Authority | None = None) -> None:
        if mode != "mediated-tools" or workspace.kind != "unit" or workspace.unit_id is None:
            raise ValueError("Unsupported isolation: model must use mediated file tools only")
        self.workspace, self.contract, self.rules = workspace, contract, rules
        if authority and authority.revision != contract.sha256:
            raise ValueError("Write authority belongs to a different contract")
        if assignment and (assignment.workspace != workspace or assignment.gate is not authority):
            raise ValueError("Wrong worker assignment")
        self.assignment = assignment
        self.authority = authority
        self.frozen_paths = frozen_paths
        self.read_scopes = (contract.module_root,) + contract.test_roots + approved_reads + (
            contract.spec.path, contract.presentation_ref.path, contract.coding_profile_ref.path, contract.environment_ref.path)

    def _path(self, path: str) -> Path:
        portable_path(path)
        target = confined_path(self.workspace.path, path)
        for spelling in (path, target.relative_to(self.workspace.path).as_posix()):
            if any(self.rules.normalise_path(part) in (self.rules.normalise_path(".git"), self.rules.normalise_path(".agent")) for part in spelling.split("/")):
                raise ValueError("Shared metadata and coordinator state are inaccessible")
        return target

    def _approve(self, path: str, content: bytes) -> None:
        self._path(path)
        unit = next(u for u in self.contract.units if u.id == self.workspace.unit_id)
        validate_owned_path(path, (self.contract.module_root,) if unit.role == "impl" else self.contract.test_roots,
                            self.workspace.path, self.rules, self.frozen_paths)
        if self.contract.owner_of(path) != self.workspace.unit_id or any(within(path, p, self.rules) for p in self.frozen_paths):
            raise ValueError("Tool write is outside unit ownership or changes frozen content")
        if self.authority and not self.assignment:
            base = self.workspace.base_revision
            self.authority.require(Request("coder", unit.id, "write", path, base),
                                   operation_id=digest(str((unit.id, base, path, content))),
                                   consume=True, durable=True)

    def write_file(self, path: str, content: bytes) -> None:
        if self.assignment:
            raw = self.assignment.services.effects.read("code-" + self.assignment.operation)
            old = raw["snapshots"][self.assignment.uid].get(path)
            self.write_batch({path: content}, {path: bytes.fromhex(old) if old is not None else None})
            return
        self._approve(path,content)
        atomic_write(self.workspace.path, path, content)

    def write_batch(self, changes: Mapping[str,bytes], originals: Mapping[str,bytes | None]) -> None:
        """Resume only exact already-staged bytes. Never publish a partial capture."""
        pending = dict(changes)
        base = dict(originals)
        root = self.workspace.path
        with file_guard(root.parent,root.name+".batch.guard"):
            keys = set()
            for path, content in pending.items():
                key = self.rules.normalise_path(path)
                if key in keys or path not in base or not isinstance(content,bytes):
                    raise ValueError("Ambiguous or unpinned write")
                keys.add(key)
                self._approve(path,content)
            for path, content in pending.items():
                target = self._path(path)
                if target.is_file() and target.stat().st_nlink != 1:
                    raise ValueError("Unexpected linked write target")
                current = target.read_bytes() if target.is_file() else None
                if (target.exists() and not target.is_file()) or current not in (base[path],content):
                    raise ValueError("Workspace changed before write")
            with self.assignment.writing(pending) if self.assignment else nullcontext():
                for path, content in pending.items():
                    target = self._path(path)
                    current = target.read_bytes() if target.is_file() else None
                    if current not in (base[path], content):
                        raise ValueError("Changed before publication")
                    if current != content:
                        atomic_write(root,path,content)
            if any(self._path(p).read_bytes() != data for p,data in pending.items()):
                raise ValueError("Incomplete batch")

    def read_file(self, path: str) -> bytes:
        target = self._path(path)
        if not any(within(path, p, self.rules) for p in self.read_scopes):
            raise ValueError("Read is outside approved context")
        return target.read_bytes()

    def run_command(self, command: list[str]) -> None:
        raise ValueError("Arbitrary commands, Git, network, and editor access are not coding tools")
