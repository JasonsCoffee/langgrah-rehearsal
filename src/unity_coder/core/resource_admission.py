"""Workstation claims shared across runs. Provider charges stay in the ledger."""
from collections import Counter
from collections.abc import Callable, Mapping
from dataclasses import asdict, dataclass
import json
from pathlib import Path
from uuid import uuid4

from .ownership import confined_path
from .storage import atomic_write, file_guard


class Deferred(RuntimeError):
    """A prerequisite must be rechecked without spending a defect attempt."""

    def __init__(self, reason: str, actor: str = "host") -> None:
        super().__init__(reason)
        self.actor = actor


@dataclass(frozen=True)
class Claim:
    key: str
    nonce: str
    demand: dict[str, int]
    locks: tuple[str, ...]


def amounts(values: Mapping[str, int]) -> dict[str, int]:
    if any(not k or type(v) is not int or v < 0 for k, v in values.items()):
        raise Deferred("Invalid resource quantities")
    return dict(values)


class Pool:
    """One private root per workstation. Supply excludes external use only."""

    def __init__(self, root: Path, supply: Callable[[], Mapping[str, int]],
                 reserve: Mapping[str, int]) -> None:
        self.root = root.resolve()
        self.supply = supply
        self.reserve = amounts(reserve)
        self.path = "claims.json"
        self.guard = "claims.guard"

    def _read(self) -> dict[str, Claim]:
        path = confined_path(self.root, self.path)
        if not path.exists():
            return {}
        rows = json.loads(path.read_bytes())
        claims = {}
        for key, row in rows.items():
            if key != row["key"] or not row["nonce"]:
                raise Deferred("Reconcile invalid resource claim")
            claims[key] = Claim(key, row["nonce"], amounts(row["demand"]), tuple(row["locks"]))
        return claims

    def _save(self, claims: dict[str, Claim]) -> None:
        atomic_write(self.root, self.path, json.dumps(
            {k: asdict(v) for k, v in claims.items()}, sort_keys=True).encode())

    def used(self) -> dict[str, int]:
        # Atomic replacement makes this a read-only snapshot, never a grant.
        total: Counter[str] = Counter()
        for claim in self._read().values():
            total.update(claim.demand)
        return dict(total)

    def _check(self, claims: dict[str, Claim], demand: Mapping[str, int],
               locks: tuple[str, ...], supply: Mapping[str, int]) -> None:
        occupied = {item for claim in claims.values() for item in claim.locks}
        if len(locks) != len(set(locks)) or occupied.intersection(locks):
            raise Deferred(f"Exclusive resource busy: {locks}")
        total = Counter(self.reserve)
        for claim in claims.values():
            total.update(claim.demand)
        # A drop in one resource must not strand jobs that do not consume it.
        for name, quantity in amounts(demand).items():
            if quantity and (name not in supply or total[name] + quantity > supply[name]):
                raise Deferred(f"Insufficient {name} capacity")

    def preview(self, demand: Mapping[str, int], locks: tuple[str, ...]) -> None:
        self._check(self._read(), demand, locks, amounts(self.supply()))

    def acquire(self, key: str, demand: Mapping[str, int], locks: tuple[str, ...] = ()) -> Claim:
        supply = amounts(self.supply())
        with file_guard(self.root, self.guard):
            claims = self._read()
            if key in claims:
                raise Deferred(f"Reconcile existing claim {key}")
            self._check(claims, demand, locks, supply)
            claim = Claim(key, uuid4().hex, amounts(demand), locks)
            claims[key] = claim
            self._save(claims)
            return claim

    def check(self, claim: Claim) -> None:
        supply = amounts(self.supply())
        with file_guard(self.root, self.guard):
            claims = self._read()
            if claims.pop(claim.key, None) != claim:
                raise Deferred("Lost resource claim")
            self._check(claims, claim.demand, claim.locks, supply)

    def release(self, claim: Claim) -> None:
        with file_guard(self.root, self.guard):
            claims = self._read()
            if claims.pop(claim.key, None) != claim:
                raise Deferred("Stale claim release")
            self._save(claims)

    def reconcile(self, key: str, confirmed: Callable[[Claim], bool]) -> None:
        """Only the trusted host may confirm a stopped operation from its receipts."""
        claim = self._read().get(key)
        if not claim or confirmed(claim) is not True:
            raise Deferred("Confirm worker termination and reconcile original receipts")
        self.release(claim)
