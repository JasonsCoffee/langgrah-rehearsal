"""Keep nested test workspaces below legacy Windows path limits."""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest


@pytest.hookimpl(tryfirst=True)
def pytest_configure(config: pytest.Config) -> None:
    if os.name != "nt" or config.option.basetemp or os.environ.get("PYTEST_DEBUG_TEMPROOT"):
        return

    # Pytest clears an existing basetemp. Give it a new child of a private,
    # per-session directory so parallel runs never share a cleanup target.
    root = Path.home() / ".uc"
    root.mkdir(mode=0o700, exist_ok=True)
    session = TemporaryDirectory(dir=root, prefix="t-")
    config.add_cleanup(session.cleanup)
    config.option.basetemp = str(Path(session.name) / "p")
