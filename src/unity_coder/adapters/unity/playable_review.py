"""Explicit Windows player launch under a host-owned immutable package root."""
from collections.abc import Callable
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from uuid import uuid4

from ...core.storage import atomic_write, file_guard


def identity(build: Path) -> str:
    digest = sha256()
    if build.is_symlink() or build.is_junction() or not (build/"Preview.exe").is_file():
        raise ValueError("Player unavailable")
    for path in sorted(build.rglob("*")):
        if path.is_symlink() or path.is_junction():
            raise ValueError("Unexpected link")
        if path.is_file():
            digest.update(path.relative_to(build).as_posix().encode()+b"\0"
                          +sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def player(exe: Path) -> int:
    return subprocess.Popen([exe, "-screen-fullscreen", "0", "-screen-width", "960",
                             "-screen-height", "600"], cwd=exe.parent).pid


def launch(root: Path, build: Path, pin: str, candidate: str, operation: str,
           authorized: Callable[[], bool], start: Callable[[Path], int] = player) -> dict:
    if (not candidate or not re.fullmatch("[a-zA-Z0-9_-]{1,96}", operation)
            or authorized() is not True):
        raise ValueError("Launch not granted")
    key = sha256(operation.encode()).hexdigest()
    relative = f"launch/{key}.json"
    path = root/relative
    with file_guard(root, "launch/session.guard"):
        if identity(build) != pin or authorized() is not True:
            raise ValueError("Refresh launch inputs")
        scope = dict(candidate=candidate, build=pin, operation=operation)
        if path.exists():
            receipt = json.loads(path.read_bytes())
            if (receipt.get("state") == "started" and receipt.get("session")
                    and type(receipt.get("pid")) is int and receipt["pid"] > 0
                    and all(receipt.get(k) == v for k,v in scope.items())):
                return receipt
            raise ValueError("Reconcile the original launch before retry")
        for other in (root/"launch").glob("*.json"):
            if json.loads(other.read_bytes()).get("state") != "started":
                raise ValueError("Reconcile outstanding launch")
        receipt = dict(scope, session=uuid4().hex, state="pending")
        atomic_write(root, relative, json.dumps(receipt).encode())
        if authorized() is not True:
            raise ValueError("Reconcile expired grant")
        pid = start(build/"Preview.exe")
        if type(pid) is not int or pid <= 0:
            raise ValueError("Unconfirmed launch")
        receipt.update(state="started", pid=pid)
        atomic_write(root, relative, json.dumps(receipt).encode())
        return receipt
