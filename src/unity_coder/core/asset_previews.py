"""Demand-driven preview caching for host-approved, pinned selections."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
from hashlib import sha256
from pathlib import Path

from .asset_index import Asset
from .authority import Denied
from .knowledge_index import fingerprint
from .ownership import confined_path
from .production_scheduling import Schedule
from .storage import atomic_write, file_guard


@dataclass(frozen=True)
class View:
    camera: str = "front"
    renderer: str = "default-v1"
    lighting: str = "neutral"
    dimensions: tuple[int, int] = (256, 256)
    environment: str = "offline"
    layout: str = "grid-v1"


@dataclass(frozen=True)
class Preview:
    key: str
    labels: tuple[tuple[str, str], ...]
    data: bytes


@dataclass
class Stats:
    renders: int = 0
    hits: int = 0
    denials: int = 0
    transfers: int = 0


Members = tuple[Asset, ...]
Render = Callable[[str, Members, View], bytes]


class Previews:
    def __init__(self, root: Path, namespace: str, schedule: Schedule, render: Render):
        self.root, self.namespace = root, namespace
        self.schedule, self.render = schedule, render
        self.stats = Stats()

    def get(self, kind: str, members: Members, view: View, check: Callable[[], None]) -> tuple[Preview, bool]:
        if (kind not in ("sheet", "detail", "native") or not members
                or (kind != "sheet" and len(members) != 1)
                or not all((view.camera, view.renderer, view.lighting, view.environment, view.layout))
                or len(view.dimensions) != 2 or any(type(i) is not int or i <= 0 for i in view.dimensions)):
            raise ValueError("Invalid preview request")
        labels = tuple((asset.id, asset.revision) for asset in members)
        # Revisions include content, imports and exact dependency pins.
        key = fingerprint([self.namespace, kind, labels, asdict(view)])
        name = "previews/" + key
        with file_guard(self.root, name + ".lock"):
            check()
            blob = confined_path(self.root, name + ".bin")
            receipt = confined_path(self.root, name + ".sha256")
            if blob.is_file() and receipt.is_file():
                data = blob.read_bytes()
                if data and receipt.read_bytes() == self._receipt(key, data):
                    check()
                    return Preview(key, labels, data), True
            check()
            refusal = None
            with self.schedule.reserve(("preview",), kind, key, key) as admitted:
                admitted()
                try:
                    check()
                except Denied as exc:
                    # No dispatch. Leave the reservation normally to release capacity.
                    refusal = exc
                else:
                    self.stats.renders += 1
                    data = self.render(kind, members, view)
                    if not isinstance(data, bytes) or not data:
                        raise ValueError("Invalid renderer output")
                    admitted()
            if refusal is not None:
                raise refusal
            # The renderer completed. A later denial must not strand its claim.
            check()
            atomic_write(self.root, name + ".bin", data)
            atomic_write(self.root, name + ".sha256", self._receipt(key, data))
            check()
            return Preview(key, labels, data), False

    @staticmethod
    def _receipt(key: str, data: bytes) -> bytes:
        return sha256(key.encode() + data).hexdigest().encode()
