"""Private, disposable asset projection of a host-pinned inventory."""
from collections import defaultdict, deque
from collections.abc import Iterable, Mapping
from contextlib import closing
from dataclasses import asdict, dataclass
import json
from pathlib import Path
import re
import sqlite3

from .knowledge_index import Index, Source, fingerprint
from .ownership import PathRules, confined_path, portable_path


@dataclass(frozen=True)
class Asset:
    id: str
    native: str
    path: str
    content: str
    imported: str
    kind: str
    target: str
    provenance: str
    rights: tuple[str, ...]
    approved: bool
    metadata: tuple[tuple[str, str], ...]
    lineage: tuple[str, ...] = ()
    needs: tuple[tuple[str, str], ...] = ()
    uncertain: tuple[str, ...] = ()

    @property
    def revision(self) -> str:
        fields = asdict(self)
        del fields["path"]  # A locator move changes the inventory, not the asset pin.
        return fingerprint(fields)

    def validate(self) -> None:
        portable_path(self.path)
        if (any(type(seq) is not tuple for seq in (self.metadata, self.needs, self.uncertain,
                                                   self.lineage, self.rights))
                or any(type(pair) is not tuple or len(pair) != 2
                       or not all(isinstance(v, str) and v.strip() for v in pair)
                       for pair in (*self.metadata, *self.needs))):
            raise ValueError("Expected immutable metadata and dependency pins")
        names = (self.id, self.native, self.kind, self.target, self.provenance,
                 *self.rights, *self.lineage, *self.uncertain)
        if (not all(isinstance(v, str) and v.strip() for v in names)
                or not self.metadata or type(self.approved) is not bool
                or any(not k or not v for k, v in self.metadata)
                or len(dict(self.metadata)) != len(self.metadata)
                or len(dict(self.needs)) != len(self.needs)
                or any(not key for key, _ in self.needs)):
            raise ValueError("Incomplete asset observation")
        for pin in (self.content, self.imported, *(rev for _, rev in self.needs)):
            if not re.fullmatch("[0-9a-f]{64}", pin):
                raise ValueError("Invalid asset pin")


class AssetIndex:
    """Trusted host only. Expose filtered views through Library instead."""

    def __init__(self, root: Path, scope: tuple[str, str, str], rules: PathRules):
        if len(scope) != 3 or not all(scope):
            raise ValueError("Expected project, worktree and access scope")
        self.namespace = fingerprint(["assets-v1", *scope])
        self.root = confined_path(root, "assets/" + self.namespace)
        self.root.mkdir(parents=True, exist_ok=True)
        self.rules = rules
        self._db = Index(confined_path(self.root, "inventory.db"), self.namespace, lambda _: True)

    def update(self, observations: Iterable[Asset]) -> str:
        sources = []
        native = set()
        locations = set()
        for a in observations:
            a.validate()
            location = (self.rules.normalise_path(a.path), dict(a.metadata).get("subasset", ""))
            if a.native in native or location in locations:
                raise ValueError("Conflicting asset observations")
            native.add(a.native)
            locations.add(location)
            # Source.links drops unavailable edges. Keep the full declared pins privately.
            sources.append(Source(a.id, "asset", self.namespace, "host",
                                  " ".join((a.id, a.kind, a.path, a.target)),
                                  links=tuple(k for k, _ in a.needs),
                                  evidence=(json.dumps(asdict(a), sort_keys=True),),
                                  status="fact", provenance=a.provenance))
        return self._db.update(sources)

    def require_current(self, generation: str) -> None:
        """Fence a previously validated read after host callbacks without another full scan."""
        with closing(sqlite3.connect(self._db.path.as_uri() + "?mode=ro", uri=True)) as db:
            if db.execute("SELECT namespace,generation FROM snapshot").fetchall() != [
                    (self.namespace, generation)]:
                raise ValueError("Stale manifest")

    def read(self, generation: str, text: str = "") -> dict[str, Asset]:
        result = {}
        for src in self._db.query(generation, self.namespace, text):
            raw = json.loads(src.evidence[0])
            for key in ("metadata", "needs"):
                raw[key] = tuple(map(tuple, raw[key]))
            for key in ("lineage", "rights", "uncertain"):
                raw[key] = tuple(raw[key])
            asset = Asset(**raw)
            asset.validate()
            if src.id != asset.id:
                raise ValueError("Rebuild inconsistent inventory")
            result[src.id] = asset
        return result


def impact(old: Mapping[str, Asset], new: Mapping[str, Asset]) -> dict[str, str]:
    """Attribute each affected consumer to every changed upstream revision."""
    reverse: dict[str, set[str]] = defaultdict(set)
    for snapshot in (old, new):
        for asset in snapshot.values():
            for key, _ in asset.needs:
                reverse[key].add(asset.id)
    affected: dict[str, list[str]] = defaultdict(list)
    for key in sorted(old.keys() | new.keys()):
        before = old[key].revision if key in old else "absent"
        after = new[key].revision if key in new else "absent"
        if before == after:
            continue
        todo = deque([(key, key)])
        seen = set()
        while todo:
            item, chain = todo.popleft()
            if item in seen:
                continue
            seen.add(item)
            affected[item].append(f"{chain} ({before} -> {after})")
            todo.extend((uid, chain + " -> " + uid) for uid in sorted(reverse[item]))
    return {uid: "\n".join(reasons) for uid, reasons in affected.items()}


def closure(rows: Mapping[str, Asset], key: str) -> tuple[dict[str, Asset], tuple[str, ...]]:
    """Follow exact required edges. Keep unknown references distinct from missing ones."""
    found: dict[str, Asset] = {}
    issues: list[str] = []
    todo = [(key, "")]
    while todo:
        uid, pin = todo.pop()
        a = rows.get(uid)
        if a is None:
            issues.append("missing " + uid)
            continue
        if pin and pin != a.revision:
            issues.append("stale " + uid)
        if uid in found:
            continue
        found[uid] = a
        issues.extend("uncertain " + item for item in a.uncertain)
        todo.extend(a.needs)
    return found, tuple(issues)


def problems(rows: Mapping[str, Asset], key: str) -> tuple[str, ...]:
    return closure(rows, key)[1]
