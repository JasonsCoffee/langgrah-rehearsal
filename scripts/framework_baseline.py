"""Preserve Git-visible source layers. Use trusted local repositories and private storage.

Call capture with a reviewed path-to-owner mapping per checkout. Keep its returned
digest separately. restore always creates a new checkout. check never writes.
Use classify for branch review, never to authorize automatic integration.
"""
import hashlib
import json
import os
import subprocess
from pathlib import Path, PureWindowsPath


def _hash(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _git(repo: Path, *args: str, data: bytes | None = None) -> bytes:
    if any(key in os.environ for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE",
                                         "GIT_OBJECT_DIRECTORY", "GIT_ALTERNATE_OBJECT_DIRECTORIES")):
        raise ValueError("Git environment redirects the checkout")
    return subprocess.check_output(
        ["git", "--no-optional-locks", "-C", repo, *args], input=data
    )


def safe_path(root: Path, name: str) -> Path:
    """Reject ambiguous, administrative and link-mediated paths before access."""
    parts = name.split("/")
    if ("\\" in name or ":" in name or PureWindowsPath(name).is_reserved()
            or any(part in ("", ".", "..") or part.rstrip(" .") != part
                   or part.casefold() == ".git" for part in parts)):
        raise ValueError("unsafe relative source path")
    path = root
    for part in parts:
        path /= part
        if path.is_symlink() or path.is_junction():
            raise ValueError("linked source path")
    return path


def classify(repo: Path, reference: str, tip: str) -> dict[str, str]:
    """Conservatively defer right-only changes, including unproven merges."""
    base, end = [
        _git(repo, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()
        for ref in (reference, tip)
    ]
    records = _git(repo, "rev-list", "--right-only", "--cherry-mark", base + "..." + end)
    return {line[1:]: "already included" if line.startswith("=") else "deferred"
            for line in records.decode().splitlines()}


def _outside_checkout(path: Path) -> None:
    if any((parent / ".git").exists() for parent in path.resolve().parents):
        raise ValueError("private output must be outside existing checkouts")


def _records(data: bytes) -> list[bytes]:
    return data.rstrip(b"\0").split(b"\0") if data else []


def _head(repo: Path) -> str:
    if _git(repo, "rev-parse", "--show-prefix").strip():
        raise ValueError("expected worktree root")
    return _git(repo, "rev-parse", "HEAD").decode().strip()


def _layers(repo: Path) -> tuple[str, str, dict[str, dict]]:
    head = _head(repo)
    index = _git(repo, "ls-files", "-s", "-z")
    entries = {}
    for row in _records(index):
        info, name = row.split(b"\t", 1)
        mode, oid, stage = info.decode().split()
        if stage != "0" or mode not in ("100644", "100755"):
            raise ValueError("unsupported index mode or unresolved conflict")
        entries[os.fsdecode(name)] = [mode, oid]
    if any(not item.startswith(b"H ") for item in _records(_git(repo, "ls-files", "-v", "-z"))):
        raise ValueError("hidden index entries")
    paths = {}
    status = _git(repo, "status", "--porcelain=v1", "-uall", "-z", "--no-renames")
    for row in _records(status):
        name = os.fsdecode(row[3:])
        state = row[:2].decode()
        if state == " A" or name in paths:
            raise ValueError("intent-to-add or overlapping pending layers")
        path = safe_path(repo, name)
        if path.exists() and not path.is_file():
            raise ValueError("unsupported source type")
        paths[name] = {
            "status": state, "index": entries.get(name),
            "work": _hash(path.read_bytes()) if path.exists() else None,
            "mode": path.stat().st_mode & 0o777 if path.exists() else None,
        }
    return head, _hash(index), paths


def _base_index(repo: Path, head: str) -> str:
    raw = bytearray()
    for row in _records(_git(repo, "ls-tree", "-rz", head)):
        info, name = row.split(b"\t", 1)
        mode, kind, oid = info.split()
        if mode not in (b"100644", b"100755") or kind != b"blob":
            raise ValueError("unsupported base tree")
        raw.extend(mode + b" " + oid + b" 0\t" + name + b"\0")
    return _hash(raw)


def _save(store: Path, raw: bytes) -> str:
    digest = _hash(raw)
    path = store / digest
    if not path.exists():
        path.write_bytes(raw)
    if path.read_bytes() != raw:
        raise ValueError("failed payload verification")
    return digest


def capture(repo: Path, store: Path, owners: dict[str, str]) -> str:
    """Preserve HEAD, index and working layers outside all linked worktrees."""
    _outside_checkout(store)
    repo = repo.resolve()
    for line in _records(_git(repo, "worktree", "list", "--porcelain", "-z")):
        if line.startswith(b"worktree ") and store.resolve().is_relative_to(
                Path(os.fsdecode(line[9:])).resolve()):
            raise ValueError("store inside source checkout")
    head, index, paths = _layers(repo)
    if set(owners) != set(paths) or any(not owner.strip() for owner in owners.values()):
        raise ValueError("missing or stale source ownership")
    store.mkdir(mode=0o700)
    bundle = store / "source.bundle"
    _git(repo, "bundle", "create", str(bundle.resolve()), "HEAD")
    staged = {}
    for name, layer in paths.items():
        if layer["index"]:
            oid = layer["index"][1]
            staged[name] = _save(store, _git(repo, "cat-file", "blob", oid))
        if layer["work"] is not None:
            raw = safe_path(repo, name).read_bytes()
            if _save(store, raw) != layer["work"]:
                raise ValueError("working bytes changed during capture")
    manifest = {
        "head": head, "index": index, "base": _base_index(repo, head),
        "bundle": _hash(bundle.read_bytes()), "paths": paths, "staged": staged,
        "mapping": {name: [owner, "retained separately", "excluded from clean reference"]
                    for name, owner in owners.items()},
    }
    raw = json.dumps(manifest, sort_keys=True, indent=2).encode()
    (store / "manifest.json").write_bytes(raw)
    digest = _hash(raw)
    check(repo, store, digest)
    return digest


def _read(store: Path, name: str, digest: str) -> bytes:
    raw = safe_path(store, name).read_bytes()
    if _hash(raw) != digest:
        raise ValueError("recovery material changed")
    return raw


def check(repo: Path, store: Path, digest: str, *, clean: bool = False) -> None:
    """Require exact source identity, index and pending contents."""
    manifest = json.loads(_read(store, "manifest.json", digest))
    expected = (manifest["head"], manifest["base"] if clean else manifest["index"],
                {} if clean else manifest["paths"])
    if clean and _git(repo, "ls-files", "--others", "-z"):
        raise ValueError("extra content in clean checkout")
    if _layers(repo) != expected:
        raise ValueError("unexpected checkout drift or contamination")


def restore(store: Path, dest: Path, digest: str, *, clean: bool = False) -> None:
    """Create a new independent checkout. Never overlay an existing destination."""
    _outside_checkout(dest)
    if dest.exists() or dest.is_symlink() or dest.resolve().is_relative_to(store.resolve()):
        raise ValueError("expected fresh separate destination")
    manifest = json.loads(_read(store, "manifest.json", digest))
    _read(store, "source.bundle", manifest["bundle"])
    if not clean:
        for name, layer in manifest["paths"].items():
            safe_path(dest, name)
            for key in (layer["work"], manifest["staged"].get(name)):
                if key is not None:
                    _read(store, key, key)
    dest.mkdir(mode=0o700)
    _git(dest, "clone", "-q", "--no-checkout", str((store / "source.bundle").resolve()), ".")
    _git(dest, "checkout", "-q", "--detach", manifest["head"])
    check(dest, store, digest, clean=True)
    if clean:
        return
    for name, layer in manifest["paths"].items():
        path = safe_path(dest, name)
        if layer["index"]:
            mode, oid = layer["index"]
            key = manifest["staged"][name]
            actual = _git(dest, "hash-object", "-w", "--stdin", data=_read(store, key, key))
            if actual.decode().strip() != oid:
                raise ValueError("staged object mismatch")
            _git(dest, "update-index", "--add", "--cacheinfo", mode, oid, name)
        elif layer["status"] != "??":
            _git(dest, "update-index", "--force-remove", "--", name)
        key = layer["work"]
        if key is None:
            path.unlink(missing_ok=True)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(_read(store, key, key))
            path.chmod(layer["mode"])
    check(dest, store, digest)
