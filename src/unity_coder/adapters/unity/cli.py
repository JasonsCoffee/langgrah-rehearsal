"""Blocking Unity CLI transport for an already open, dedicated Pipeline host."""
import argparse
from collections.abc import Callable
from dataclasses import asdict
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import subprocess
import time
from typing import Literal

from ...core.contracts import _object
from ...core.ownership import confined_path
from ...core.storage import atomic_write, file_guard
from ...core.verification import VerificationRequest
from .transport import CallbackTransport


class CLIUnavailable(OSError):
    """A connection or process failure may be temporary during domain reload."""


class CLITransport(CallbackTransport):
    def __init__(self, root: Path, *, executable: str | None = None, timeout: float = 180,
                 clock: Callable[[], float] = time.monotonic,
                 pause: Callable[[float], None] = time.sleep) -> None:
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("Positive finite verification deadline required")
        self.root = root.resolve(strict=True)
        self.executable = executable or os.environ.get("UNITY_CLI") or "unity"
        self.clock, self.pause, self.timeout = clock, pause, timeout

    def _remaining(self, deadline: float) -> float:
        seconds = deadline - self.clock()
        if seconds <= 0:
            raise TimeoutError("Unity CLI deadline expired. Reconcile existing verification intent.")
        return seconds

    def _dialog(self, deadline: float) -> str | None:
        # A starting editor can be absent from Pipeline discovery. Status still
        # exposes its blocking dialog, even when the CLI exits nonzero.
        try:
            response = subprocess.run(
                [self.executable, "--non-interactive", "--no-banner", "status", "--json"],
                stdin=subprocess.DEVNULL, capture_output=True, check=False,
                timeout=min(5, self._remaining(deadline)))
            for instance in json.loads(response.stdout)["data"]["instances"]:
                path = Path(instance["projectPath"])
                if not path.is_absolute() or path.resolve() != self.root:
                    continue
                blocker = instance.get("blockedBy")
                if isinstance(blocker, dict) and blocker.get("reason") == "dialog":
                    title = blocker["dialogs"][0]["title"]
                    if isinstance(title, str) and title.isprintable():
                        return title[:120]
                    return "Editor dialog"
        except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, IndexError, TypeError):
            pass
        return None

    def _command(self, deadline: float, *command: str) -> dict[str, object]:
        seconds = min(30, self._remaining(deadline))
        args = [self.executable, "--non-interactive", "--no-banner", "--no-pager",
                "command", "--project-path", str(self.root), "--result-only",
                "--timeout", str(math.ceil(seconds)), *command]
        try:
            result = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True,
                                    timeout=seconds, check=False)
        except subprocess.TimeoutExpired:
            raise CLIUnavailable("Unity CLI command timed out") from None
        if result.returncode:
            code = "CLI_EXIT_" + str(result.returncode)
            try:
                label = json.loads(result.stdout)["errors"][0]["code"]
                if isinstance(label, str) and label.replace("_", "").isalnum():
                    code = label[:80]
            except (ValueError, KeyError, IndexError, TypeError):
                pass
            if code in {"EDITOR_NOT_RUNNING", "AWAITING_INPUT", "STATUS_BLOCKED_BY_DIALOG"}:
                dialog = self._dialog(deadline)
                if dialog:
                    raise CLIUnavailable(f"Unity startup blocked by {dialog}. Resolve it before retrying.")
            raise CLIUnavailable("Unity CLI failed: " + code)
        value = _object(json.loads(result.stdout))
        if value.get("success") is False:
            raise ValueError("Unity CLI rejected command")
        return value

    def _capabilities(self, deadline: float) -> dict[str, object]:
        info = self._command(deadline, "framework", "capabilities")
        project = Path(str(info.get("project", "")))
        version_file = confined_path(self.root, "ProjectSettings/ProjectVersion.txt")
        version = next((s.split(":", 1)[1].strip() for s in version_file.read_text(
            encoding="utf-8-sig").splitlines() if s.startswith("m_EditorVersion:")), None)
        if (not project.is_absolute() or project.resolve() != self.root
                or not version or info.get("version") != version):
            raise ValueError("Unity CLI project or editor version mismatch")
        if (type(info.get("protocol")) is not int or info["protocol"] != 1
                or info.get("modes") != ["compile", "tests"]):
            raise ValueError("Incompatible Unity CLI verifier")
        return info

    def preflight(self) -> dict[str, object]:
        info = self._capabilities(self.clock() + self.timeout)
        if info.get("ready") is not True or info.get("active_ticket") != "":
            raise ValueError("Unity verification host is busy")
        return info

    def refresh(self) -> None:
        with file_guard(self.root, ".agent/verification.guard"):
            self.preflight()
            deadline = self.clock() + self.timeout
            response = self._command(deadline, "asset", "refresh")
            if type(response.get("compiling")) is not bool:
                raise ValueError("Missing Unity asset refresh acknowledgement")
            idle = 0
            while idle < 2:
                self.pause(min(.5, self._remaining(deadline)))
                try:
                    info = self._capabilities(deadline)
                except CLIUnavailable:
                    idle = 0
                    continue
                idle = idle + 1 if info.get("ready") is True and info.get("active_ticket") == "" else 0

    def _execute(self, request: VerificationRequest, mode: Literal["compile", "tests"]) -> dict[str, object]:
        wire = json.loads(json.dumps(asdict(request)))
        raw = json.dumps({"request": wire, "mode": mode}, sort_keys=True).encode()
        ticket = sha256(raw).hexdigest()
        prefix = ".agent/verification/" + ticket
        with file_guard(self.root, ".agent/verification.guard"):
            deadline = self.clock() + self.timeout
            info = self._capabilities(deadline)
            intent = confined_path(self.root, prefix + "/request.json")
            result = confined_path(self.root, prefix + "/result.json")
            if intent.exists():
                if intent.read_bytes() != raw:
                    raise ValueError("Durable request identity mismatch")
            else:
                if result.exists() or info.get("ready") is not True or info.get("active_ticket") != "":
                    raise ValueError("Unexpected existing result or busy Unity host")
                atomic_write(self.root, prefix + "/request.json", raw)
                try:
                    ack = self._command(deadline, "framework", "verify", "--ticket", ticket)
                except CLIUnavailable:
                    # A domain reload can interrupt the acknowledgement after dispatch.
                    # Only a matching editor callback may complete this request.
                    pass
                else:
                    if ack.get("ticket") != ticket:
                        raise ValueError("Unity CLI acknowledged another ticket")
            while not result.exists():
                self.pause(min(.25, self._remaining(deadline)))
            proof = _object(json.loads(confined_path(self.root, prefix + "/result.json").read_bytes()))
            if proof.get("request") != wire or proof.get("mode") != mode:
                raise ValueError("Stale callback request/candidate provenance")
            if proof.get("status") != "completed":
                raise ValueError(str(proof.get("message", "Unity callback did not complete")))
            return proof


def main() -> None:
    parser = argparse.ArgumentParser(description="Check a running Unity CLI verifier without opening an editor")
    parser.add_argument("project", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(CLITransport(args.project).preflight(), indent=2))
    except (OSError, ValueError, TypeError) as exc:
        parser.exit(1, f"Unity CLI preflight failed: {exc}\n")


if __name__ == "__main__":
    main()
