"""Private assignment store independent of transcripts and disposable indexes."""
from collections.abc import Callable
from dataclasses import asdict, dataclass
import json
from pathlib import Path

from .authority import Denied, Request
from .knowledge_index import fingerprint
from .ownership import confined_path
from .storage import atomic_write, file_guard


@dataclass(frozen=True)
class Assignment:
    project: str
    run: str
    contract_version: int
    contract: str
    unit: str
    role: str
    candidate: str
    destination: str
    pins: tuple[str,...]
    constraints: tuple[str,...]
    checks: tuple[str,...]
    decisions: tuple[str,...]

    def key(self) -> tuple:
        return (self.project,self.run,self.unit,self.role,self.destination,self.candidate,
                self.contract_version,self.contract)


@dataclass(frozen=True)
class Exchange:
    id: str
    kind: str
    sender: str
    recipient: str
    pin: str
    text: str
    authority: str
    reply_to: str = ""
    status: str = "open"


def _path(key: tuple) -> str:
    return "handoff/" + fingerprint(key) + ".json"


class Handoff:
    def __init__(self, root: Path, permit: Callable[[Request],bool]):
        self.root, self.permit = root, permit

    def _check(self, a: Assignment, action: str, event: Exchange | None = None) -> None:
        if (not all(a.key()) or type(a.contract_version) is not int or a.contract_version < 1
                or not a.checks or not a.constraints or a.role not in {"coder","test","architect","judge"}):
            raise Denied("Incomplete assignment")
        resource = fingerprint([asdict(a), asdict(event) if event else None])
        role = event.sender if event and action == "record" else a.role
        if self.permit(Request(role,a.unit,action,resource,a.destination)) is not True:
            raise Denied("Expired assignment or exchange")

    @staticmethod
    def _validate(a: Assignment, e: Exchange, prior: list[Exchange]) -> None:
        participants = {e.sender,e.recipient}
        if (a.role not in participants or len(participants) != 2
                or not participants <= {"coder","test","architect","judge"}
                or ("judge" in participants and (participants != {"judge","architect"}
                    or e.kind not in {"finding","publication"}))
                or e.kind not in {"question","response","proposal","publication","blocker","finding","resolution"}
                or e.pin not in a.pins or not e.text.strip() or not e.authority or not e.id
                or any(p.id == e.id for p in prior)):
            raise Denied("Invalid exchange")
        if e.kind in {"response","resolution"}:
            if (e.status != "resolved" or any(p.reply_to == e.reply_to for p in prior)
                    or not any(p.id == e.reply_to and p.pin == e.pin and p.sender == e.recipient
                               and p.recipient == e.sender and p.status == "open" for p in prior)):
                raise Denied("Unbound or duplicate response")
        elif e.reply_to or e.status != "open":
            raise Denied("Invalid status")

    def _save(self, a: Assignment, events: list[Exchange]) -> None:
        data = dict(version=1,assignment=asdict(a),events=[asdict(e) for e in events])
        data["checksum"] = fingerprint(data)
        atomic_write(self.root,_path(a.key()),json.dumps(data,sort_keys=True).encode())

    def start(self, a: Assignment) -> None:
        path = _path(a.key())
        with file_guard(self.root,path+".guard"):
            self._check(a,"start")
            if confined_path(self.root,path).exists():
                if self._read(a.key())[0] != a:
                    raise Denied("Assignment changed")
            else:
                self._save(a,[])

    def _read(self, key: tuple) -> tuple[Assignment,list[Exchange]]:
        path = confined_path(self.root,_path(key))
        if not path.is_file():
            raise Denied("Unavailable assignment")
        doc = json.loads(path.read_bytes())
        if (doc.pop("checksum",None) != fingerprint(doc) or type(doc.get("version")) is not int
                or doc["version"] != 1 or set(doc) != {"version","assignment","events"}):
            raise Denied("Unknown handoff")
        raw = doc["assignment"]
        for field in ("pins","constraints","checks","decisions"):
            raw[field] = tuple(raw[field])
        a = Assignment(**raw)
        if a.key() != key:
            raise Denied("Assignment changed")
        self._check(a,"restore")
        events = []
        for item in doc["events"]:
            event = Exchange(**item)
            self._validate(a,event,events)
            self._check(a,"restore",event)
            events.append(event)
        return a,events

    def restore(self, project: str, run: str, unit: str, role: str, destination: str,
                candidate: str, contract_version: int, contract: str) -> tuple[Assignment,list[Exchange]]:
        key = (project,run,unit,role,destination,candidate,contract_version,contract)
        with file_guard(self.root,_path(key)+".guard"):
            return self._read(key)

    def record(self, a: Assignment, event: Exchange) -> None:
        with file_guard(self.root,_path(a.key())+".guard"):
            saved, events = self._read(a.key())
            if a != saved:
                raise Denied("Assignment changed")
            self._check(a,"record",event)
            if event not in events:
                self._validate(a,event,events)
                self._save(a,events+[event])
