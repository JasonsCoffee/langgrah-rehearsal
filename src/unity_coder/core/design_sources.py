"""Immutable evidence in one private Harness register per design scope."""
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path

from .ownership import PathRules, confined_path
from .production_snapshot import Snapshot


def label(value: object) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty design field")
    return value


def _unique(pairs: list[tuple[str, object]]) -> dict:
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate design field")
    return dict(pairs)


@dataclass(frozen=True)
class Record:
    key: str
    rev: str
    kind: str
    locator: str
    digest: str
    data: bytes

    def fields(self) -> dict:
        doc = json.loads(self.data, object_pairs_hook=_unique)
        if not isinstance(doc, dict):
            raise ValueError("Expected structured evidence")
        return doc


class Register:
    def __init__(self, root: Path, inputs: Path, rules: PathRules,
                 authorize: Callable[[str, str, str], bool]) -> None:
        self.inputs = inputs.resolve()
        self.rules = rules
        self.authorize = authorize
        self.store = Snapshot(root, "design", "sources-v1")

    def initialize(self) -> None:
        with self.store.guard():
            self.store.initialize({"entries": [], "blobs": {}})

    @staticmethod
    def _decode(state: dict) -> tuple[Record, ...]:
        try:
            blobs = {digest: bytes.fromhex(value) for digest, value in state["blobs"].items()}
            if any(sha256(data).hexdigest() != key for key, data in blobs.items()):
                raise ValueError("Corrupt design bytes")
            return tuple(Record(**row, data=blobs[row["digest"]]) for row in state["entries"])
        except (KeyError, TypeError, AttributeError) as error:
            raise ValueError("Invalid design history") from error

    def history(self) -> tuple[Record, ...]:
        with self.store.guard():
            return self._decode(self.store.read())

    def put(self, key: str, rev: str, kind: str, locator: str, digest: str,
            previous: str | None = None) -> Record:
        path = confined_path(self.inputs, locator)
        normalized = self.rules.normalise_path
        if normalized(path.relative_to(self.inputs).as_posix()) != normalized(locator):
            raise ValueError("Aliased input")
        if kind not in {"document", "image", "decision"}:
            raise ValueError("Invalid evidence kind")
        data = path.read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError("Wrong source digest")
        entry = dict(key=label(key), rev=label(rev), kind=kind, locator=locator, digest=digest)
        record = Record(**entry, data=data)
        with self.store.guard():
            state = self.store.read()
            records = self._decode(state)
            heads = {item.key: item for item in records}
            for item in records:
                if (item.key, item.rev) == (key, rev):
                    if item != record:
                        raise ValueError("Revision already bound")
                    return item
            head = heads.get(key)
            if (head.rev if head else None) != previous or (head and head.kind != kind):
                raise ValueError("Stale predecessor or changed kind")
            if kind == "decision":
                self._check_decision(record, previous, heads, records)
            elif kind == "document":
                from .design_intent import extract

                candidate = extract((*records, record), key)
                if head and candidate.scope != head.fields()["scope"]:
                    raise ValueError("Scope change requires a separate register")
            state["entries"].append(entry)
            state["blobs"][digest] = data.hex()
            self.store.write(state)
        return record

    def _check_decision(self, record: Record, previous: str | None,
                        heads: dict[str, Record], records: tuple[Record, ...]) -> None:
        from .design_decisions import reconcile
        doc = record.fields()
        if set(doc) != {"actor", "source", "scope", "revision", "actions", "supersedes"}:
            raise ValueError("Unsupported decision fields")
        source = heads.get(label(doc.get("source")))
        scope = label(doc.get("scope"))
        actions = doc.get("actions")
        if (not source or source.kind != "document" or doc.get("revision") != source.rev
                or source.fields().get("scope") != scope or doc.get("supersedes") != previous
                or not isinstance(actions, dict) or not actions):
            raise ValueError("Invalid decision target")
        current = reconcile(records, source.key)
        for item, action in actions.items():
            if item not in current.items:
                raise ValueError("Decision requires an unambiguous subject")
            if action == "confirm-exclusion" and (
                item not in current.conflicts or item not in current.excluded
            ):
                raise ValueError("No pending exclusion to confirm")
            label(item)
            if action not in ("approve", "exclude", "confirm-exclusion", "defer"):
                raise ValueError("Unsupported decision")
        for other in heads.values():
            if other.kind == "decision" and (
                other.key != record.key or other.fields()["source"] != source.key
            ):
                raise ValueError("Conflicting decision stream")
        if self.authorize(label(doc.get("actor")), scope, record.digest) is not True:
            raise ValueError("Unauthorized decision")
