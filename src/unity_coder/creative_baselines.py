"""Trusted host owns the store and authenticates each exact human decision."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
from pathlib import Path

from .core.authority import Denied
from .core.creative_baselines import affected_checks
from .core.knowledge_index import fingerprint
from .core.storage import atomic_write, file_guard


@dataclass(frozen=True)
class Review:
    scope: str
    preview: str
    candidate: str
    constraints: tuple[str, ...]
    variation: tuple[str, ...]
    source: str
    predecessor: str
    affected: tuple[str, ...]
    impact: str

    @property
    def pin(self) -> str:
        return fingerprint(["creative", asdict(self)])

    @property
    def promotion(self) -> str:
        return fingerprint(["promote", self.pin])


class History:
    path = "creative/history.json"

    def __init__(self, root: Path, authenticate: Callable[[str, str], str | None],
                 consumers: Callable[[], dict[str, list[str] | None]]):
        self.root, self.authenticate, self.consumers = root, authenticate, consumers

    def state(self) -> dict:
        from .core.ownership import confined_path
        path = confined_path(self.root, self.path)
        if not path.exists():
            return dict(schema=1, sources={}, approvals={}, renders={}, stale=[], refusals=[])
        data = json.loads(path.read_bytes())
        if (not isinstance(data, dict) or data.get("schema") != 1
                or data.pop("digest", None) != fingerprint(data)):
            raise ValueError("Unsupported or damaged creative history")
        return data

    def _save(self, data: dict) -> None:
        atomic_write(self.root, self.path, json.dumps(dict(data, digest=fingerprint(data))).encode())

    def source(self, scope: str, data: bytes) -> None:
        if not scope or not data:
            raise ValueError("Missing source")
        with file_guard(self.root, "creative/guard"):
            state = self.state()
            revisions = state["sources"].setdefault(scope, [])
            if not revisions or revisions[-1] != data.hex():
                revisions.append(data.hex())
                self._save(state)

    def plan(self, scope: str, data: bytes, candidate: str, constraints: tuple[str, ...],
             variation: tuple[str, ...]) -> Review:
        if not all((scope, data, candidate, constraints, variation, *constraints, *variation)):
            raise Denied("Incomplete review")
        state = self.state()
        graph = self.consumers()
        prior = state["renders"].get(scope, [])
        sources = state["sources"][scope]
        return Review(scope, data.hex(), candidate, constraints, variation, fingerprint(sources),
                      prior[-1]["promotion"] if prior else "", affected_checks(scope, graph),
                      fingerprint(graph))

    def _record(self, review: Review, token: str, promote: bool) -> None:
        with file_guard(self.root, "creative/guard"):
            key = review.promotion if promote else review.pin
            owner = self.authenticate(token, key)
            state = self.state()
            current = self.plan(review.scope, bytes.fromhex(review.preview), review.candidate,
                                review.constraints, review.variation)
            approvals = state["approvals"]
            if not owner or review != current or (promote and review.pin not in approvals):
                state["refusals"].append(key)
                self._save(state)
                raise Denied("Missing or stale human decision")
            if promote:
                records = state["renders"].setdefault(review.scope, [])
                records.append(dict(owner=owner, approval=review.pin, promotion=key,
                                    source=state["sources"][review.scope][-1]))
                state["stale"] = sorted(set(state["stale"]).union(review.affected))
            else:
                approvals.setdefault(key, dict(owner=owner, review=asdict(review)))
            self._save(state)

    def approve(self, review: Review, token: str) -> None:
        self._record(review, token, False)

    def promote(self, review: Review, token: str) -> tuple[str, ...]:
        self._record(review, token, True)
        return review.affected

    def comparison(self, scope: str, index: int) -> tuple[bytes, bytes]:
        state = self.state()
        record = state["renders"][scope][index]
        approval = state["approvals"][record["approval"]]
        return bytes.fromhex(record["source"]), bytes.fromhex(approval["review"]["preview"])
