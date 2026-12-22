"""Disposable projection of a trusted, recipient-specific source manifest."""
from collections.abc import Callable, Iterable
from contextlib import closing
from dataclasses import asdict, dataclass, replace
from hashlib import sha256
import json
from pathlib import Path
import sqlite3


def fingerprint(value: object) -> str:
    return sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


@dataclass(frozen=True)
class Source:
    id: str
    kind: str
    scope: str
    owner: str
    text: str
    links: tuple[str, ...] = ()
    evidence: tuple[str, ...] = ()
    status: str = "approved"
    tier: str = "permanent"
    provenance: str = ""

    @property
    def revision(self) -> str:
        return fingerprint(asdict(self))


class Index:
    def __init__(self, path: Path, namespace: str, permitted: Callable[[Source], bool]):
        if not namespace:
            raise ValueError("Missing snapshot namespace")
        self.path, self.namespace, self.permitted = path, namespace, permitted

    def _check(self, db: sqlite3.Connection) -> str:
        if db.execute("PRAGMA user_version").fetchone() != (1,):
            raise ValueError("Rebuild unsupported index")
        row = db.execute("SELECT namespace,generation FROM snapshot").fetchone()
        if not row or row[0] != self.namespace:
            raise ValueError("Wrong snapshot")
        return row[1]

    def update(self, sources: Iterable[Source]) -> str:
        rows = {}
        for source in sources:
            if self.permitted(source) is not True:
                continue
            if (not source.id or source.id in rows or not source.owner or not source.scope
                    or source.tier not in {"permanent","operational","historical","disposable"}
                    or source.kind not in {"design","architecture","asset","decision","execution","experience"}
                    or source.status not in {"approved","proposal","superseded","invalidated","fact"}):
                raise ValueError("Invalid manifest")
            rows[source.id] = source
        rows = {k: replace(v, links=tuple(i for i in v.links if i in rows)) for k,v in rows.items()}
        hashes = {k:v.revision for k,v in rows.items()}
        generation = fingerprint([self.namespace, hashes])
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            if not db.execute("SELECT 1 FROM sqlite_master").fetchone():
                db.execute("CREATE TABLE snapshot(namespace TEXT, generation TEXT)")
                db.execute("INSERT INTO snapshot VALUES(?, '')", (self.namespace,))
                db.execute("CREATE TABLE records(id TEXT PRIMARY KEY, revision TEXT, data TEXT)")
                db.execute("CREATE TABLE edges(src TEXT, dst TEXT)")
                db.execute("CREATE VIRTUAL TABLE search USING fts5(id UNINDEXED, body)")
                db.execute("PRAGMA user_version=1")
            self._check(db)
            old = dict(db.execute("SELECT id,revision FROM records"))
            for key in sorted(old.keys() | rows.keys()):
                if old.get(key) == hashes.get(key):
                    continue
                db.execute("DELETE FROM edges WHERE src=?", (key,))
                db.execute("DELETE FROM records WHERE id=?", (key,))
                db.execute("DELETE FROM search WHERE id=?", (key,))
                if key in rows:
                    r = rows[key]
                    db.execute("INSERT INTO records VALUES(?,?,?)", (key,r.revision,json.dumps(asdict(r))))
                    db.executemany("INSERT INTO edges VALUES(?,?)", [(key,i) for i in r.links])
                    db.execute("INSERT INTO search VALUES(?,?)", (key,r.text))
            if any(self.permitted(row) is not True for row in rows.values()):
                raise ValueError("Manifest authority changed")
            db.execute("UPDATE snapshot SET generation=?", (generation,))
        return generation

    def query(self, generation: str, scope: str, text: str = "", *, history: bool = False) -> tuple[Source,...]:
        if type(history) is not bool:
            raise ValueError("Explicit history selection required")
        if not self.path.is_file():
            raise ValueError("Rebuild missing index")
        with closing(sqlite3.connect(self.path)) as db:
            db.execute("BEGIN")
            if self._check(db) != generation:
                raise ValueError("Stale manifest")
            visible = {}
            hashes = {}
            for key, revision, data in db.execute("SELECT id,revision,data FROM records ORDER BY id"):
                obj = json.loads(data)
                r = Source(**(obj | dict(links=tuple(obj["links"]), evidence=tuple(obj["evidence"]))))
                if r.id != key or r.revision != revision:
                    raise ValueError("Rebuild damaged projection")
                hashes[key] = revision
                if (r.scope in (scope, "general") and (history or r.status in ("approved","fact"))
                        and self.permitted(r) is True):
                    visible[key] = r
            if fingerprint([self.namespace, hashes]) != generation:
                raise ValueError("Incomplete projection")
            matches = visible.keys()
            if text:
                literal = '"' + text.replace('"','""') + '"'
                matches = {k for k, in db.execute("SELECT id FROM search WHERE search MATCH ?", (literal,))}
            return tuple(replace(r,links=tuple(i for i in r.links if i in visible))
                         for k,r in visible.items() if k in matches)
