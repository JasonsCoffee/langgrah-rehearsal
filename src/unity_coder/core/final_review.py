"""Strict final Judge evidence shared by execution and planning verification."""
from collections.abc import Mapping
from hashlib import sha256
import json
from pathlib import Path

from .authority import Reviewer
from .ownership import confined_path
from .contracts import _text, _object


def validate_verdict(value: object, tasks: set[str], implementers: set[str]) -> None:
    verdict = _object(value)
    if set(verdict) != {"summary", "tasks", "findings"}:
        raise ValueError("Unexpected final review fields")
    _text(verdict["summary"])
    assessments = _object(verdict["tasks"])
    if set(assessments) != tasks:
        raise ValueError("Incomplete task assessments")
    for assessment in assessments.values():
        _text(assessment)
    findings = verdict["findings"]
    if not isinstance(findings, list):
        raise ValueError("Expected final review findings")
    for raw in findings:
        finding = _object(raw)
        optional = {"disposition", "severity", "evidence"}
        if set(finding) - optional != {"unit_id", "defect_class", "reason"}:
            raise ValueError("Unexpected review finding fields")
        unit = _text(finding["unit_id"])
        if unit not in implementers:
            raise ValueError("Unknown implementation unit")
        if finding.get("disposition","blocking") not in ("blocking","advisory"):
            raise ValueError("Unknown finding disposition")
        for key in optional & finding.keys():
            _text(finding[key])
        if finding["defect_class"] not in ("implementation", "contract"):
            raise ValueError("Invalid review defect class")
        _text(finding["reason"])


def validate_review(record: Mapping[str, object], tasks: set[str], implementers: set[str], *,
                    reviewer: Reviewer | None = None) -> None:
    if set(record) != {"judge", "coder", "verdict"}:
        raise ValueError("Missing reviewer identity")
    if _text(record["judge"]).strip().casefold() == _text(record["coder"]).strip().casefold():
        raise ValueError("Independent reviewer required")
    if reviewer and (record["judge"] != reviewer.model or record["coder"] not in reviewer.contributor_models):
        raise ValueError("Review receipt does not match the approved route")
    validate_verdict(record["verdict"], tasks, implementers)


def read_final(root: Path, refs: tuple[str, str], request: dict) -> dict:
    """The human offer and completion cite the hash of this exact report."""
    tests_ref, ref = refs
    raw = confined_path(root, ref).read_bytes()
    expected = "final-review-" + sha256(raw).hexdigest() + ".json"
    if ref != str(Path(tests_ref).with_name(expected).as_posix()):
        raise ValueError("Final review evidence changed")
    report = _object(json.loads(raw))
    identity = _object(report["identity"])
    tests = confined_path(root, tests_ref).read_bytes()
    if identity["request"] != request or identity["tests_sha256"] != sha256(tests).hexdigest():
        raise ValueError("Stale final review evidence")
    return report
