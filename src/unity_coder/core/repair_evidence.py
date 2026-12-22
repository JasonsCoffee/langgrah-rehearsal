"""Private, content-addressed evidence and replay-safe issue occurrences."""
from collections.abc import Mapping, Sequence
from hashlib import sha256
import json
from pathlib import Path

from .ownership import confined_path
from .storage import atomic_write, file_guard


def encode(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, allow_nan=False, separators=(",", ":")).encode()


def identity(value: object) -> str:
    return sha256(encode(value)).hexdigest()


class PreparationFeedback(str):
    """Retain the text callback contract while carrying evidence for serialization."""
    findings: list[dict]

    def __new__(cls, text: str, findings: list[dict]) -> "PreparationFeedback":
        instance = super().__new__(cls, text)
        instance.findings = findings
        return instance


class Archive:
    def __init__(self, root: Path, prefix: str) -> None:
        self.root, self.prefix = root, prefix

    def put(self, candidate: str, category: str, original: object, reproduce: str) -> dict:
        if not candidate or not category or not reproduce or original is None:
            raise ValueError("Incomplete evidence")
        raw = encode(dict(version=1, candidate=candidate, category=category,
                          original=original, reproduce=reproduce))
        digest = sha256(raw).hexdigest()
        path = f"{self.prefix}/{digest}.json"
        target = confined_path(self.root, path)
        with file_guard(self.root, path + ".guard"):
            if target.exists():
                if target.read_bytes() != raw:
                    raise ValueError("Damaged prior evidence")
            else:
                atomic_write(self.root, path, raw)
        return dict(path=path, digest=digest, category=category, reproduce=reproduce)

    def resolve(self, candidate: str, refs: Sequence[dict], *,
                allowed: set[str] | None = None, optional: Sequence[str] = ()) -> list:
        """Local resolution. The authority gate separately checks exact outbound bytes."""
        values = []
        for ref in refs:
            category = ref["category"]
            permitted = allowed is None or category in allowed
            if not permitted:
                self._audit(ref, "withheld")
                if category in optional:
                    continue
                raise ValueError("Required evidence withheld")
            try:
                path = f"{self.prefix}/{ref['digest']}.json"
                if path != ref["path"]:
                    raise ValueError
                raw = confined_path(self.root, path).read_bytes()
                data = json.loads(raw)
                if (sha256(raw).hexdigest() != ref["digest"] or data["version"] != 1
                        or data["candidate"] != candidate or data["category"] != category
                        or data["reproduce"] != ref["reproduce"]):
                    raise ValueError
                values.append(data["original"])
            except (KeyError, ValueError, TypeError, OSError):
                self._audit(ref, "invalid")
                raise ValueError("Stale or invalid evidence") from None
        return values

    def _audit(self, ref: dict, reason: str) -> None:
        path = self.prefix + "/access.json"
        with file_guard(self.root, path + ".guard"):
            target = confined_path(self.root, path)
            history = json.loads(target.read_bytes()) if target.exists() else {}
            history[identity(ref)] = reason
            atomic_write(self.root, path, encode(history))


def record(history: list[dict], *, run: str, contract: str, candidate: str,
           operation: str, gate: str, requirement: str, classes: Mapping[str, str],
           observed: object, expected: str, scope: Mapping[str, Sequence[str]],
           evidence: Sequence[object], reproduce: str, recheck: str,
           excerpt: str = "", disposition: str = "blocking", severity: str = "error") -> dict:
    if (not all((run, contract, candidate, operation, gate, requirement, classes, expected,
                 evidence, reproduce, recheck, severity)) or set(classes) != set(scope)
            or set(classes.values()) - {"contract", "implementation"}
            or disposition not in {"blocking", "advisory", "duplicate"}):
        raise ValueError("Incomplete repair finding")
    issue = identity([run, contract, requirement, gate, sorted(classes), observed])
    occurrence = identity([issue, candidate, operation, evidence])
    item = dict(version=1, id=issue, occurrence=occurrence, run=run, contract=contract,
                candidate=candidate, operation=operation, gate=gate, requirement=requirement,
                classes=dict(classes), scope={k:list(v) for k,v in scope.items()},
                observed=observed, expected=expected, evidence=list(evidence), reproduce=reproduce,
                recheck=recheck, excerpt=excerpt, disposition=disposition, severity=severity)
    for prior in history:
        if prior["occurrence"] == occurrence:
            if encode(prior) != encode(item):
                raise ValueError("Conflicting finding replay")
            return prior
    history.append(item)
    return item


def project(archive: Archive, refs: Sequence[dict], uid: str, contract: str,
            allowed: set[str] | None = None) -> list[dict]:
    result = []
    for ref in refs:
        item, = archive.resolve(ref["candidate"], [ref])
        if (item["contract"] != contract or uid not in item["classes"]
                or item["candidate"] != ref["candidate"] or item["occurrence"] != ref["occurrence"]
                or item["disposition"] != "blocking" or item["version"] != 1):
            raise ValueError("Incompatible repair recipient")
        originals = archive.resolve(item["candidate"], item["evidence"][:1])
        if not originals or originals[0] != item["observed"]:
            raise ValueError("Original finding changed")
        # Keep private paths and repeated reproduction data out of prompts.
        public_refs = [{"digest": entry["digest"], "category": entry["category"]}
                       for entry in item["evidence"][:1]]
        for entry in item["evidence"][1:]:
            category = entry["category"]
            values = archive.resolve(item["candidate"], [entry], allowed=allowed or set(),
                                     optional=(category,) if entry.get("optional") is True else ())
            if values:
                public_refs.append(dict(category=category, digest=entry["digest"],
                                        reproduce=entry["reproduce"], original=values[0]))
        result.append(dict(item, scope=item["scope"][uid], evidence=public_refs,
                           defect_class=item["classes"][uid]))
    return result


def repair_target(kind: str, owner: str | None, *, frozen: bool) -> str:
    if kind == "ambiguous":
        return "judge"
    if kind == "infrastructure":
        return "operations"
    if owner and (kind in ("implementation", "asset") or (kind == "test" and not frozen)):
        return owner
    return "architect"


def repair_scope(uid: str, owners: Sequence[str], primary: Sequence[str],
                 expanded: Sequence[str], reason: str) -> tuple[str, ...]:
    """Inputs must already be filtered by archive access and ownership policy."""
    if not uid or uid not in owners or (expanded and not reason.strip()):
        raise ValueError("Missing repair assignment or reason for expansion")
    return tuple(dict.fromkeys((*primary, *expanded)))
