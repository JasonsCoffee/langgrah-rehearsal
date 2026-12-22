"""Immutable verified artifacts for coordinator-controlled isolated integration."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
from hashlib import sha256
from pathlib import Path
from typing import TypeVar

from .authority import Denied, Request
from .knowledge_index import fingerprint
from .production_snapshot import Snapshot

T = TypeVar("T")


@dataclass(frozen=True)
class Pin:
    name: str
    revision: str
    sha256: str
    interface: str


@dataclass(frozen=True)
class Artifact:
    name: str
    producer: str
    sha256: str
    interface: str
    dependencies: tuple[Pin, ...]
    checks: tuple[str, ...]
    limitations: tuple[str, ...]
    evidence: str

    def validate(self) -> None:
        if (not isinstance(self.sha256, str)
                or not all(type(items) is tuple for items in
                    (self.dependencies, self.checks, self.limitations))
                or not self.checks or not all(isinstance(x, str) and x.strip() for x in
                    (self.name, self.producer, self.interface, self.evidence,
                     *self.checks, *self.limitations))
                or not all(isinstance(p, Pin) for p in self.dependencies)):
            raise ValueError("Incomplete publication")
        names = {pin.name for pin in self.dependencies}
        if self.name in names or len(names) != len(self.dependencies):
            raise ValueError("Ambiguous dependencies")


class Registry:
    """Only the trusted coordinator supplies access and evidence resolvers."""

    def __init__(self, root: Path, namespace: str, permit: Callable[[Request], bool],
                 verify: Callable[[Artifact], bool]) -> None:
        if not namespace.strip():
            raise ValueError("Missing publication namespace")
        self.store = Snapshot(root, "publications", namespace)
        self.permit, self.verify = permit, verify

    def _allow(self, actor: str, operation: str, pin: Pin | None = None) -> None:
        resource = fingerprint([self.store.key, asdict(pin) if pin else None])
        if not actor.strip() or self.permit(Request("engine", actor, operation, resource,
                                                   self.store.key)) is not True:
            raise Denied("Publication access denied")

    def initialize(self) -> None:
        with self.store.guard():
            self._allow("host", "initialize")
            self.store.initialize(dict(heads={}, records={}))

    def _pin(self, artifact: Artifact, previous: str | None) -> Pin:
        revision = fingerprint([self.store.key, asdict(artifact), previous])
        return Pin(artifact.name, revision, artifact.sha256, artifact.interface)

    def _lookup(self, state: dict, pin: Pin) -> tuple[Artifact, bytes]:
        try:
            record = state["records"][pin.revision]
            fields = record["artifact"]
            artifact = Artifact(**(fields | dict(
                dependencies=tuple(Pin(**p) for p in fields["dependencies"]),
                checks=tuple(fields["checks"]), limitations=tuple(fields["limitations"]))))
            artifact.validate()
            data = bytes.fromhex(record["content"])
            if (self._pin(artifact, record["previous"]) != pin
                    or sha256(data).hexdigest() != pin.sha256):
                raise ValueError
            return artifact, data
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("Missing or conflicting publication pin") from error

    def _reason(self, state: dict, pins: tuple[Pin, ...], actor: str, *,
                replacing: str = "") -> str | None:
        """Check shared inputs once per operation, even in a diamond graph."""
        pending = list(reversed(pins))
        visited = set()
        while pending:
            current = pending.pop()
            if current in visited:
                continue
            self._allow(actor, "bind", current)
            artifact, _ = self._lookup(state, current)
            if current.name == replacing:
                return "Replacement would depend on its own previous revision"
            if state["heads"].get(current.name) != current.revision:
                return f"Superseded revision of {current.name}"
            if self.verify(artifact) is not True:
                return f"Verification unavailable for {current.name}"
            visited.add(current)
            pending.extend(reversed(artifact.dependencies))
        return None

    def hold(self, pin: Pin, consumer: str) -> str | None:
        with self.store.guard():
            return self._reason(self.store.read(), (pin,), consumer)

    def history(self, pin: Pin, reader: str) -> Artifact:
        with self.store.guard():
            self._allow(reader, "history", pin)
            return self._lookup(self.store.read(), pin)[0]

    def publish(self, artifact: Artifact, data: bytes, *, previous: Pin | None = None) -> Pin:
        artifact.validate()
        if type(data) is not bytes or sha256(data).hexdigest() != artifact.sha256:
            raise ValueError("Publication hash mismatch")
        predecessor = previous.revision if previous else None
        pin = self._pin(artifact, predecessor)
        with self.store.guard():
            state = self.store.read()
            self._allow(artifact.producer, "publish", pin)
            if previous:
                self._lookup(state, previous)
            head = state["heads"].get(artifact.name)
            if head not in (predecessor, pin.revision):
                raise ValueError("Publication predecessor changed")
            if reason := self._reason(state, artifact.dependencies, artifact.producer,
                                      replacing=artifact.name):
                raise ValueError(reason)
            if self.verify(artifact) is not True:
                raise Denied("Unverified publication")
            self._allow(artifact.producer, "publish", pin)
            if head == pin.revision:
                self._lookup(state, pin)
                return pin
            state["records"][pin.revision] = dict(artifact=asdict(artifact), previous=predecessor,
                                                  content=data.hex())
            state["heads"][artifact.name] = pin.revision
            self.store.write(state)
            return pin

    def use(self, pin: Pin, consumer: str, integrate: Callable[[Artifact, bytes], T]) -> T:
        """Recheck a pin and run one trusted isolated effect under the same guard."""
        with self.store.guard():
            state = self.store.read()
            if reason := self._reason(state, (pin,), consumer):
                raise ValueError(reason)
            artifact, data = self._lookup(state, pin)
            self._allow(consumer, "consume", pin)
            return integrate(artifact, data)
