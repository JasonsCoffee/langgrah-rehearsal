"""Private, explicitly initialized snapshots shared by publication and discussion."""
from contextlib import AbstractContextManager
from pathlib import Path
import json

from .knowledge_index import fingerprint
from .ownership import confined_path
from .storage import atomic_write, file_guard


class Snapshot:
    """Trusted local state. Callers hold the guard across each transition."""

    def __init__(self, root: Path, category: str, key: str) -> None:
        self.root = root
        self.key = fingerprint([category, key])
        self.path = f"{category}/{self.key}.json"

    def guard(self) -> AbstractContextManager[None]:
        return file_guard(self.root, self.path + ".guard")

    def initialize(self, state: dict) -> None:
        if confined_path(self.root, self.path).exists():
            raise ValueError("Snapshot already exists")
        self.write(state)

    def write(self, state: dict) -> None:
        doc = dict(version=1, key=self.key, state=state)
        doc["checksum"] = fingerprint(doc)
        atomic_write(self.root, self.path, json.dumps(doc, sort_keys=True).encode())

    def read(self) -> dict:
        try:
            doc = json.loads(confined_path(self.root, self.path).read_bytes())
            if (set(doc) != {"version", "key", "state", "checksum"}
                    or type(doc["version"]) is not int or doc["version"] != 1
                    or doc["key"] != self.key or not isinstance(doc["state"], dict)
                    or doc.pop("checksum") != fingerprint(doc)):
                raise ValueError
            return doc["state"]
        except (KeyError, TypeError, OSError, ValueError) as error:
            raise ValueError("Missing, damaged or unsupported snapshot") from error
