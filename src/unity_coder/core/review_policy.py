"""Deterministic review selection, independent of provider and model prompts."""
from collections.abc import Iterable, Sequence
from dataclasses import dataclass

from .model_workers import _object


@dataclass(frozen=True)
class Question:
    key: str
    candidate: str
    gate: str
    access: str
    risk: str
    mandatory: bool = True
    deterministic: bool = False
    ready: bool = True
    second: bool = False
    reason: str = ""


def plan(questions: Sequence[Question]) -> list[tuple[str, ...]]:
    groups: dict[tuple, list[str]] = {}
    seen = set()
    for q in questions:
        if not all((q.key,q.candidate,q.gate,q.access,q.risk)) or q.key in seen:
            raise ValueError("Incomplete or repeated review identity")
        seen.add(q.key)
        if q.second and not q.reason.strip():
            raise ValueError("Independent adjudication needs justification")
        if not q.ready:
            if q.mandatory:
                raise ValueError("Mandatory review lacks evidence")
            continue
        if q.deterministic and not q.mandatory and not q.second:
            continue
        route = (q.candidate, q.gate, q.access, q.risk, q.key if q.second else None)
        groups.setdefault(route, []).append(q.key)
    return [tuple(keys) for keys in groups.values()]


def answers(text: str, keys: Sequence[str]) -> dict[str, object]:
    return _object(text, set(keys))


def escalation(topic: str) -> str:
    if topic not in ("technical", "creative", "scope"):
        raise ValueError("Unknown dispute")
    return "architect" if topic == "technical" else "human"


def followup(*groups: Iterable[str]) -> tuple[str, ...]:
    return tuple(dict.fromkeys(key for group in groups for key in group))


def triage(findings: list[dict], resolved: list[dict]) -> tuple[list, list, list]:
    blockers, notes, duplicates = [], [], []
    for finding in findings:
        if finding in resolved or finding in blockers or finding in notes:
            duplicates.append(finding)
        elif finding.get("disposition") == "advisory":
            notes.append(finding)
        else:
            blockers.append(finding)
    return blockers, notes, duplicates
