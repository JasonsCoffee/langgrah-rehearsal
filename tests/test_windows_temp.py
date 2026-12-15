"""Exercise the actual two-digest paths used by isolated offline tests."""
from pathlib import Path

from unity_coder.core.storage import atomic_write


def test_deep_receipts_fit_in_default_pytest_workspace(tmp_path: Path) -> None:
    for folder, suffix in (("state/codex-claims", ".json"), ("context-packets", ".result.json")):
        name = f"{folder}/{'a' * 64}/{'b' * 64}{suffix}"
        atomic_write(tmp_path, name, b"{}")
        assert (tmp_path / name).read_bytes() == b"{}"
