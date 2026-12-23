"""Translate trusted import observations into opaque asset keys."""
from hashlib import sha256
from pathlib import Path
import re

from ...core.ownership import confined_path
from .presentation import imported_identity_matches


def observed_key(root: Path, path: str, content: str, raw: str, canonical: str,
                 *, serialized: str | None = None, subasset: str = "") -> str:
    """The trusted observer supplies the round-tripped identity for this pin."""
    if (not raw or not re.fullmatch("[0-9a-f]{32}", canonical)
            or not imported_identity_matches(raw, canonical, serialized)
            or (subasset and not re.fullmatch(r"-?[0-9]+", subasset))):
        raise ValueError("Unverified native identity")
    if sha256(confined_path(root, path).read_bytes()).hexdigest() != content:
        raise ValueError("Stale native observation")
    return f"{canonical}:{subasset}" if subasset else canonical
