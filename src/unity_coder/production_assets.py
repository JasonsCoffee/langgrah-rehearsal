"""Host-owned asset discovery. Results carry no publication or transport grant."""
from collections.abc import Callable
from dataclasses import dataclass
from hashlib import sha256
from typing import NoReturn

from .core.asset_index import Asset, AssetIndex, closure
from .core.asset_previews import Preview, Previews, Render, View
from .core.authority import Denied, Request
from .core.knowledge_index import fingerprint
from .core.production_artifacts import Pin, Registry
from .core.production_scheduling import Schedule


@dataclass(frozen=True)
class Selection:
    action: str
    id: str = ""
    revision: str = ""
    reasons: tuple[str, ...] = ()


@dataclass(frozen=True)
class Metadata:
    id: str
    revision: str
    kind: str
    target: str
    details: tuple[tuple[str, str], ...]


def published_current(registry: Registry, pins: dict[str, Pin], consumer: str) -> Callable[[Asset], bool]:
    """Bind exact asset revisions to their host-verified publication pins."""
    approved = pins.copy()

    def current(asset: Asset) -> bool:
        pin = approved.get(asset.revision)
        return (pin is not None and pin.sha256 == asset.content
                and registry.hold(pin, consumer) is None)

    return current


Revision = tuple[str, int]


class Library:
    """The host binds current grants, artifact eligibility and exact packet checks."""

    def __init__(self, index: AssetIndex, generation: str, permit: Callable[[Request], bool],
                 current: Callable[[Asset], bool], schedule: Schedule, render: Render,
                 disclose: Callable[[Request, bytes], bool], *,
                 authorization_revision: Callable[[], Revision] | None = None):
        self._revision_reader = authorization_revision
        self.index, self.generation = index, generation
        self.permit, self.current, self.disclose = permit, current, disclose
        self.previews = Previews(index.root, index.namespace, schedule, render)
        self.stats = self.previews.stats
        self.audit: list[str] = []

    def _revision(self) -> Revision:
        """Read one atomic host revision. Never propagate private policy diagnostics."""
        try:
            value = self._revision_reader() if self._revision_reader is not None else None
        except Exception:
            value = None
        if (type(value) is not tuple or len(value) != 2
                or type(value[0]) is not str or not value[0].strip()
                or type(value[1]) is not int or value[1] < 0):
            self._deny()
        return value

    def _check(self, revision: Revision) -> None:
        self.index.require_current(self.generation)
        if self._revision() != revision:
            self._deny()

    def _allowed(self, a: Asset, action: str, destination: str = "local", *, target: str = "") -> bool:
        resource = fingerprint([a.revision, target]) if target else a.revision
        return (a.approved is True and bool(a.rights)
                and (action == "metadata" or action in a.rights)
                and self.current(a) is True
                and self.permit(Request("architect", a.id, action, resource, destination)) is True)

    def search(self, text: str) -> dict[str, Metadata]:
        revision = self._revision()
        rows = self.index.read(self.generation, text)
        result = {a.id: Metadata(a.id, a.revision, a.kind, a.target, a.metadata)
                  for a in rows.values() if self._allowed(a, "metadata")}
        self._check(revision)
        return result

    def select(self, kind: str, target: str) -> Selection:
        revision = self._revision()
        rows = self.index.read(self.generation)
        if not kind or not target:
            self._deny()
        groups: dict[str, list[Asset]] = {"reuse": [], "adapt": []}
        reasons = []
        for a in rows.values():
            if a.kind != kind or not self._allowed(a, "metadata"):
                continue
            members, errors = closure(rows, a.id)
            if errors:
                reasons.extend(f"{a.id}: {e.partition(' ')[0]} dependency" for e in errors)
                continue
            if all(m.target == target and self._allowed(m, "reuse", target=target) for m in members.values()):
                groups["reuse"].append(a)
            elif all(self._allowed(m, "adapt", target=target) for m in members.values()):
                groups["adapt"].append(a)
            else:
                reasons.append(f"{a.id}: unavailable for this use")
        # All candidates and reasons must belong to the same policy and inventory.
        self._check(revision)
        for action, matches in groups.items():
            if len(matches) > 1:
                return Selection("decide", reasons=tuple(reasons + ["Multiple eligible revisions"]))
            if matches:
                chosen = matches[0]
                if action == "adapt":
                    reasons.append("Verify target compatibility, dependencies and approval before reuse")
                return Selection(action, chosen.id, chosen.revision, tuple(reasons))
        return Selection("missing", reasons=tuple(reasons or ["No eligible match"]))

    def _deny(self) -> NoReturn:
        self.stats.denials += 1
        self.audit.append("Selection, evidence or recipient unavailable")
        raise Denied(self.audit[-1])

    def _members(self, ids: tuple[str, ...], destination: str | None, revision: Revision) -> tuple[Asset, ...]:
        rows = self.index.read(self.generation)
        if not ids or len(set(ids)) != len(ids):
            self._deny()
        for uid in ids:
            members, issues = closure(rows, uid)
            if issues or any(not self._allowed(a, "preview") for a in members.values()):
                self._deny()
            if destination is not None and any(
                    not self._allowed(a, "review", destination) for a in members.values()):
                self._deny()
        self._check(revision)
        return tuple(rows[uid] for uid in ids)

    def _inspect(self, kind: str, ids: tuple[str, ...], view: View,
                 destination: str | None, revision: Revision) -> tuple[Preview, bool]:
        members = self._members(ids, destination, revision)

        def check() -> None:
            if self._members(ids, destination, revision) != members:
                self._deny()

        return self.previews.get(kind, members, view, check)

    def preview(self, kind: str, ids: tuple[str, ...], view: View = View()) -> Preview:
        revision = self._revision()
        preview, hit = self._inspect(kind, ids, view, None, revision)
        self._check(revision)
        self.stats.hits += int(hit)
        return preview

    def review(self, ids: tuple[str, ...], destination: str, view: View = View()) -> bytes:
        """Prepare only the selected packet. The external transport remains separate."""
        if not destination:
            self._deny()
        kind = "detail" if len(ids) == 1 else "sheet"
        revision = self._revision()
        preview, hit = self._inspect(kind, ids, view, destination, revision)
        self._members(ids, destination, revision)
        scope = fingerprint([self.index.namespace, preview.labels, preview.key])
        req = Request("architect", scope, "review", sha256(preview.data).hexdigest(), destination)
        if self.permit(req) is not True:
            self._deny()
        self._check(revision)
        if self.disclose(req, preview.data) is not True:
            self._deny()
        self._members(ids, destination, revision)
        self.stats.hits += int(hit)
        return preview.data
