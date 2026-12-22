"""Host-reviewed lessons and reclamation within a private scratch root."""
from collections import Counter
from collections.abc import Callable, Iterable
from dataclasses import dataclass, replace
from hashlib import sha256
from pathlib import Path

from .knowledge_index import Source
from .ownership import confined_path
from .storage import file_guard


def promote(source: Source, identifiers: tuple[str,...], review: Callable[[Source],bool]) -> Source:
    if (source.kind != "experience" or source.status != "proposal" or not source.evidence
            or not all(source.evidence) or not source.text.strip() or not identifiers
            or any(key.casefold() in field.casefold() for key in identifiers
                   for field in (source.id,source.owner,source.text,source.provenance,*source.evidence))):
        raise ValueError("Lesson needs scoped evidence and redaction")
    candidate = replace(source, scope="general", status="approved", links=(), provenance=source.revision)
    if review(candidate) is not True:
        raise ValueError("Lesson needs explicit review")
    return candidate


@dataclass(frozen=True)
class Item:
    path: str
    tier: str
    kind: str
    owner: str
    sha256: str
    version: int = 1


def reclaim(root: Path, records: Iterable[Item], authorized: Callable[[Item],bool],
            referenced: Callable[[Item],bool]) -> tuple[str,...]:
    """All writers and reference publishers must share this private guard."""
    items = tuple(records)
    removed = []
    with file_guard(root, ".retention.guard"):
        paths = [confined_path(root, item.path) for item in items]
        counts = Counter(paths)
        for item, path in zip(items, paths, strict=True):
            if (type(item.version) is not int or item.version != 1 or item.owner != "engine"
                    or item.tier != "disposable" or item.kind != "scratch"
                    or counts[path] != 1 or path == root.resolve()/".retention.guard"
                    or path != root.resolve()/item.path or authorized(item) is not True
                    or referenced(item) is not False):
                continue
            if (path.is_file() and path.stat().st_nlink == 1
                    and path == confined_path(root, item.path) and not path.is_symlink()
                    and sha256(path.read_bytes()).hexdigest() == item.sha256):
                path.unlink()
                removed.append(item.path)
    return tuple(removed)
