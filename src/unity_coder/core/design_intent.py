"""Structured observations with semantic identity separate from source position."""
from dataclasses import dataclass

from .design_sources import Record, label
from .knowledge_index import fingerprint


@dataclass(frozen=True)
class Item:
    scope: str
    anchor: str
    source: Record
    type: str
    category: str
    text: str
    needs: tuple[str, ...]
    priority: int
    media: Record | None

    @property
    def meaning(self) -> str:
        return fingerprint([self.scope, self.anchor, self.type, self.category, self.text,
                            self.needs, self.priority,
                            (self.media.key, self.media.digest) if self.media else None])


@dataclass(frozen=True)
class Intent:
    items: dict[str, Item]
    ambiguous: frozenset[str]
    complete: bool
    source: Record
    scope: str


def extract(history: tuple[Record, ...], key: str) -> Intent:
    heads = {r.key: r for r in history}
    doc = heads.get(key)
    if not doc or doc.kind != "document":
        raise ValueError("Missing design document")
    fields = doc.fields()
    if set(fields) != {"scope", "complete", "items"}:
        raise ValueError("Unsupported design document fields")
    scope = label(fields.get("scope"))
    rows = fields.get("items")
    if not isinstance(rows, list) or type(fields.get("complete")) is not bool:
        raise ValueError("Malformed document")
    items = {}
    ambiguous = set()
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("Invalid observation")
        if row.keys() - {"id", "type", "text", "priority", "needs", "category", "media"}:
            raise ValueError("Unsupported observation fields")
        anchor = row.get("id")
        if not isinstance(anchor, str) or not anchor.strip():
            ambiguous.add("")
            continue
        if anchor in items or anchor in ambiguous:
            ambiguous.add(anchor)
            items.pop(anchor, None)
            continue
        category = row.get("category")
        needs = row.get("needs", [])
        priority = row.get("priority", 0)
        if (category not in ("explicit", "inferred", "proposal", "excluded", "deferred", "technical")
                or type(priority) is not int or not isinstance(needs, list)):
            raise ValueError("Invalid intent classification")
        media = None
        if "media" in row:
            media = heads.get(label(row["media"]))
            if not media or media.kind != "image":
                raise ValueError("Missing visual reference")
        items[anchor] = Item(scope, anchor, doc, label(row.get("type")), category,
                             label(row.get("text")), tuple(sorted({label(n) for n in needs})),
                             priority, media)
    return Intent(items, frozenset(ambiguous), fields["complete"], doc, scope)
