"""Common evidence for a specific creative operation."""
from dataclasses import asdict, dataclass
from hashlib import sha256

from .knowledge_index import fingerprint


@dataclass(frozen=True)
class Operation:
    unit: str
    mode: str
    project: str
    candidate: str
    session: str
    environment: str
    inputs: str
    outputs: str
    baseline: str
    provider: str
    destination: str
    limit: int

    @property
    def pin(self) -> str:
        return fingerprint(asdict(self))

    def valid(self) -> bool:
        return (type(self.limit) is int and self.limit > 0
                and all(type(v) is str and v.strip() for k, v in asdict(self).items() if k != "limit")
                and self.mode in {"generate", "adapt", "offline", "batch", "live", "player", "script"})


@dataclass(frozen=True)
class Receipt:
    actual: Operation
    version: str
    digest: str
    diagnostics: str
    evidence: str
    usage: int
    process: str = ""  # Absent on historical receipts.


@dataclass(frozen=True)
class Execution:
    """A single output from the host's private current execution record."""
    actual: Operation
    process: str
    version: str
    digest: str
    diagnostics: str


def bound(expected: Operation, receipt: Receipt, data: bytes,
          records: tuple[Execution, ...]) -> bool:
    """Records must come from the host lookup for this launch and output."""
    if not records or len(records) != 1 or not isinstance(records[0], Execution):
        return False
    fact = records[0]
    return (expected.mode in {"offline", "batch", "live", "player"}
            and fact.actual == expected and fact.actual.valid()
            and fact.diagnostics == receipt.diagnostics == "ok"
            and all(type(s) is str and s.strip() for s in (fact.process, fact.version))
            and receipt.process == fact.process and receipt.version == fact.version
            and receipt.evidence == expected.outputs and receipt.digest == fact.digest
            and type(data) is bytes and verify(expected, receipt, data))


def verify(expected: Operation, receipt: Receipt, data: bytes) -> bool:
    """Internal consistency only. Use bound for current observation eligibility."""
    return (expected.valid() and receipt.actual == expected and receipt.actual.valid()
            and bool(receipt.version and receipt.evidence and receipt.diagnostics == "ok")
            and type(receipt.usage) is int and 0 <= receipt.usage <= expected.limit
            and bool(data) and receipt.digest == sha256(data).hexdigest())
