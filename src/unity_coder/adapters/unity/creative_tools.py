"""Unity-specific operation selection and observation."""
from pathlib import Path
import subprocess
import time

from .cli import CLITransport
from ...core.creative_tools import Execution, Operation, Receipt, bound
from ...core.tool_sessions import Session


def route(cli: bool, extension: bool, interactive: bool) -> str:
    if cli:
        return "cli"
    if extension:
        return "extension"
    return "interactive" if interactive else "blocked"


def matches(expected: Session, actual: Session) -> bool:
    return actual.problem(expected.revision) is None and actual == expected


def observe(request: Operation, expected: Session, actual: Session, data: bytes,
            version: str, evidence: str, *, records: tuple[Execution, ...] = ()) -> Receipt:
    if (not matches(expected, actual) or request.session != expected.identity
            or request.project != expected.project or request.candidate != expected.revision
            or not records or len(records) != 1 or not isinstance(records[0], Execution)):
        raise ValueError("Wrong or unproven observation origin")
    fact = records[0]
    result = Receipt(fact.actual, version, fact.digest, fact.diagnostics, evidence, 1, actual.process)
    if not bound(request, result, data, records):
        raise ValueError("Unverified observation")
    return result


def invoke(project: Path, mode: str, log: Path) -> None:
    """Use project-local static methods for fixture-specific verification and scene edits."""
    transport = CLITransport(project, timeout=600)
    commands = {
        "batch": ["run", str(transport.root), "--no-tail", "--log-file", str(log),
                  "--timeout", "540", "--", "-executeMethod", "CreativeFixture.Check"],
        "live": ["open", str(transport.root), "--args",
                 "-executeMethod CreativeFixture.Edit -logFile " + str(log)],
        "build": ["build", str(transport.root), "--target", "StandaloneWindows64",
                  "--output", str(transport.root.parent / "build" / "Preview.exe"),
                  "--log-file", str(log), "--no-tail"],
    }
    subprocess.run([transport.executable, "--non-interactive", *commands[mode]],
                   check=True, timeout=transport.timeout)
    if mode == "live":
        deadline = time.monotonic() + transport.timeout
        while time.monotonic() < deadline:
            if ((project.parent / "live.txt").is_file()
                    and not (project / "Temp/UnityLockfile").exists()):
                return
            time.sleep(1)
        raise TimeoutError("Editor did not finish the isolated edit")
